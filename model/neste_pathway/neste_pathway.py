"""Screening MILP for Neste's Scope 1+2 (market-based) decarbonisation pathway, 2026-2040.
Illustrative: abatement options, costs and potentials are the author's assumptions based on public
cost ranges and Neste disclosures (see ASSUMPTIONS). Solver: HiGHS via Pyomo.
Version 2: capex of large projects is spread over their construction years, the objective uses
annualised capex (so assets built late are not penalised by the 2040 horizon), and options that
act on the same emission sources share a common abatement pool."""
import json, sys, copy
import pyomo.environ as pe

YEARS = list(range(2026, 2041))
BASE_2019 = 3.52          # Mt CO2e, Neste AR2025 base (S1+S2 market)
E2025 = 3.08              # Mt CO2e, Neste AR2025
GROWTH = {y: (0.25 if y >= 2027 else 0.0) for y in YEARS}   # Rotterdam expansion, assumption
ETS = {y: 80 + (130 - 80) * (min(y, 2035) - 2026) / 9 + (160 - 130) * max(0, y - 2035) / 5 for y in YEARS}  # EUR/t
ETS_SHARE = 0.94          # share of Scope 1 under EU ETS (Neste AR2025)
R, LIFE = 0.08, 20
CRF = R / (1 - (1 + R) ** -LIFE)
# name: (kind, max abatement Mt/yr, capex EUR m per Mt/yr (cont) or EUR m (bin), opex EUR/t, earliest online year,
#        ramp Mt/yr (cont) or construction years (bin), scope, pools)
ASSUMPTIONS = {
 "Renewable electricity (PPAs, GOs)":      ("cont", 0.41, 0,    8,   2026, 0.20, "S2", []),
 "Energy efficiency programme":            ("cont", 0.20, 300, -10,  2026, 0.03, "S1", []),
 "Electrolytic H2, 120 MW":                ("bin",  0.15, 250,  150, 2028, 2,    "S1", ["smr", "porvoo"]),
 "Electrolytic H2, 300 MW":                ("bin",  0.35, 550,  140, 2030, 3,    "S1", ["smr", "porvoo"]),
 "Electrified process heat":               ("cont", 0.40, 900,  60,  2028, 0.10, "S1", ["porvoo"]),
 "CCS on hydrogen units":                  ("bin",  0.36, 300,  70,  2031, 3,    "S1", ["smr", "porvoo"]),   # 0.36 Mt/yr = capture size of Neste SHARC plan
 "Porvoo crude-to-renewables conversion":  ("bin",  1.20, 2500, 0,   2033, 4,    "S1", ["porvoo"]),
}
# shared pools (Mt/yr): fossil hydrogen production (SMR) emissions, and all Porvoo site Scope 1 emissions
POOLS = {"smr": 0.75, "porvoo": 2.0}
TARGETS = {
 "current":  {2030: 0.76, 2035: 0.50, 2040: 0.20},   # -24%, -50%, -80% vs 2019
 "original": {2030: 0.50, 2035: 0.50, 2040: 0.20},   # pre-2025 interim target: -50% by 2030
}

def solve(target_key, capex_cap=None, A=None):
    A = A or ASSUMPTIONS
    m = pe.ConcreteModel()
    O = list(A); m.O = pe.Set(initialize=O); m.Y = pe.Set(initialize=YEARS, ordered=True)
    m.a = pe.Var(m.O, m.Y, bounds=(0, None)); m.cap = pe.Var(m.O, m.Y, bounds=(0, None))
    m.build = pe.Var(m.O, m.Y, domain=pe.Binary); m.on = pe.Var(m.O, m.Y, domain=pe.Binary)
    m.short = pe.Var(m.Y, bounds=(0, None))
    yp = {y: YEARS[i - 1] for i, y in enumerate(YEARS) if i > 0}
    def emis(m, y): return E2025 + GROWTH[y] - sum(m.a[o, y] for o in O)
    m.c = pe.ConstraintList()
    for o in O:
        kind, pot, capex, opex, y0, ramp, sc, pools = A[o]
        for y in YEARS:
            if kind == "cont":
                m.c.add(m.a[o, y] <= m.cap[o, y]); m.c.add(m.cap[o, y] <= pot)
                if y < y0: m.c.add(m.cap[o, y] == 0)
                if y in yp:
                    m.c.add(m.cap[o, y] >= m.cap[o, yp[y]]); m.c.add(m.cap[o, y] - m.cap[o, yp[y]] <= ramp)
                else: m.c.add(m.cap[o, y] <= ramp)
                m.c.add(m.build[o, y] == 0); m.c.add(m.on[o, y] == 0)
            else:
                m.c.add(m.a[o, y] <= pot * m.on[o, y]); m.c.add(m.cap[o, y] == 0)
                if y < y0: m.c.add(m.on[o, y] == 0)
                m.c.add(m.on[o, y] == (m.on[o, yp[y]] if y in yp else 0) + m.build[o, y])
    for p, lim in POOLS.items():
        for y in YEARS: m.c.add(sum(m.a[o, y] for o in O if p in A[o][7]) <= lim)
    for y in YEARS: m.c.add(emis(m, y) >= 0)
    for ty, frac in TARGETS[target_key].items():
        m.c.add(emis(m, ty) <= frac * BASE_2019 + m.short[ty])
    for y in YEARS:
        if y > 2030 and y in yp: m.c.add(emis(m, y) <= emis(m, yp[y]) + 1e-6)
    def spend(m, y):
        """Cash capex in year y. Continuous options pay when capacity is added. Binary projects pay
        capex/L in each of the L years before going online; spending before 2026 is booked in 2026."""
        t = 0
        for o in O:
            kind, pot, capex, *_ , ramp, sc, pools = A[o]
            if kind == "cont": t += capex * (m.cap[o, y] - (m.cap[o, yp[y]] if y in yp else 0))
            else:
                L = ramp
                for yo in YEARS:
                    yrs = [max(2026, yo - k) for k in range(1, L + 1)]
                    n = yrs.count(y)
                    if n: t += capex / L * n * m.build[o, yo]
        return t
    if capex_cap is not None:   # cumulative budget: EUR capex_cap m per year on average, unspent budget can be carried forward
        for i, y in enumerate(YEARS): m.c.add(sum(spend(m, z) for z in YEARS[:i + 1]) <= capex_cap * (i + 1))
    def annuity(m, y):   # annualised capex of everything online in year y
        t = 0
        for o in O:
            kind, pot, capex, *_ = A[o]
            t += CRF * capex * (m.cap[o, y] if kind == "cont" else m.on[o, y])
        return t
    def obj(m):
        tot = 0
        for y in YEARS:
            df = 1 / (1 + R) ** (y - 2026)
            op = sum(A[o][3] * m.a[o, y] for o in O)
            ets = sum(ETS[y] * ETS_SHARE * m.a[o, y] for o in O if A[o][6] == "S1")
            tot += df * (annuity(m, y) + op - ets)
        return tot + 1e5 * sum(m.short[y] for y in YEARS)
    m.obj = pe.Objective(rule=obj, sense=pe.minimize)
    pe.SolverFactory("appsi_highs").solve(m)
    return {"target": target_key, "capex_cap": capex_cap,
           "emissions": {y: round(pe.value(emis(m, y)), 3) for y in YEARS},
           "abatement": {o: {y: round(pe.value(m.a[o, y]), 3) for y in YEARS} for o in O},
           "capex": {y: round(pe.value(spend(m, y)), 1) for y in YEARS},
           "shortfall": {y: round(pe.value(m.short[y]), 3) for y in TARGETS[target_key]},
           "npv_cost_eur_m": round(pe.value(m.obj) - 1e5 * sum(pe.value(m.short[y]) for y in YEARS), 1),
           "online": {o: next((y for y in YEARS if pe.value(m.on[o, y]) > 0.5 or pe.value(m.cap[o, y]) > 1e-4), None) for o in O}}

def variant(field, factor=None, shift=None):
    if field == "heat_dea":
        A = {k: list(v) for k, v in ASSUMPTIONS.items()}; A["Electrified process heat"][2] = 75  # DEA 2025 electric boiler, 10 kV steam, 0.13 MEUR/MW x ~560 MW per Mt/yr
        return {k: tuple(v) for k, v in A.items()}
    if field == "ccs_earlier":
        A = {k: list(v) for k, v in ASSUMPTIONS.items()}; A["CCS on hydrogen units"][4] += shift
        return {k: tuple(v) for k, v in A.items()}
    A = copy.deepcopy(ASSUMPTIONS); A = {k: list(v) for k, v in A.items()}
    for k, v in A.items():
        if field == "earliest" and v[0] == "bin": v[4] += shift
        if field == "ramp" and v[0] == "cont": v[5] *= factor
        if field == "capex": v[2] *= factor
        if field == "opex": v[3] *= factor
    return {k: tuple(v) for k, v in A.items()}

if __name__ == "__main__":
    runs = [("current", None), ("current", 150), ("original", None), ("original", 150)]
    res = [solve(t, c) for t, c in runs]
    for r in res:
        print(r["target"], r["capex_cap"], "NPV", r["npv_cost_eur_m"], {y: r["emissions"][y] for y in (2030, 2035, 2040)}, "short", r["shortfall"])
        print("   online", r["online"], "max spend/yr", max(r["capex"].values()), "total", round(sum(r["capex"].values())))
    sens = []
    cases = [("Base case", None, None, None), ("Large projects online 2 years earlier", "earliest", None, -2),
             ("Large projects online 2 years later", "earliest", None, 2), ("Ramp rates -50%", "ramp", 0.5, None),
             ("Ramp rates +50%", "ramp", 1.5, None), ("Capex -30%", "capex", 0.7, None), ("Capex +30%", "capex", 1.3, None),
             ("Carbon capture online 1 year earlier (2030)", "ccs_earlier", None, -1), ("No added Rotterdam emissions", "no_growth", None, None),
             ("Electrified heat at DEA electric boiler cost", "heat_dea", None, None)]
    for lab, f, fac, sh in cases:
        g0 = dict(GROWTH)
        if f == "no_growth": GROWTH.update({y: 0.0 for y in YEARS})
        A = ASSUMPTIONS if f in (None, "no_growth") else variant(f, fac, sh)
        o = solve("original", None, A); cu = solve("current", None, A); cc = solve("current", 150, A)
        GROWTH.update(g0)
        sens.append({"case": lab, "min_2030": o["emissions"][2030], "orig_met": o["shortfall"][2030] < 1e-3,
                     "cur_npv": cu["npv_cost_eur_m"], "cur_capex": round(sum(cu["capex"].values())),
                     "cap_2040": cc["emissions"][2040], "cap_met": all(v < 1e-3 for v in cc["shortfall"].values())})
        print(sens[-1])
    out = sys.argv[1] if len(sys.argv) > 1 else "results.json"
    json.dump(res, open(out, "w"), indent=1, default=str)
    json.dump(sens, open(out.replace("results", "sensitivity"), "w"), indent=1)
