"""ISO 14040/44-structured attributional LCA (climate change only, GWP100) of 1 MJ (LHV) of
transport fuel: fossil diesel, HVO from waste cooking oil, and e-methanol made in Finland.
Inventory values are the author's assumptions from the cited literature; grid data from
Energy-Charts (Fraunhofer ISE), Finland, 2025, 15-minute resolution."""
import json, glob, os, numpy as np, sys
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else HERE
LHV = 19.9                       # MJ/kg methanol
H2_STOICH = 6.048 / 32.04        # kg H2 per kg MeOH
YIELD = 0.97                     # H2 and carbon utilisation in synthesis loop
CO2_STOICH = 44.01 / 32.04       # kg CO2 per kg MeOH
INV = {  # central value, low, high
 "sec_h2":   (52.0, 48.0, 58.0),     # kWh per kg H2, PEM/alkaline system incl. balance of plant
 "synth":    (1.1, 0.8, 1.6),        # kWh per kg MeOH, synthesis, compression, distillation
 "capture":  (0.15, 0.08, 0.30),     # kWh per kg CO2, point-source capture and compression (heat from synthesis)
 "other":    (3.0, 2.0, 6.0),        # g CO2e/MJ, plant construction, water, catalysts, distribution
}
def kwh_per_mj(sec=None, syn=None, cap=None):
    sec = sec or INV["sec_h2"][0]; syn = syn or INV["synth"][0]; cap = cap or INV["capture"][0]
    kg = H2_STOICH / YIELD * sec + syn + CO2_STOICH / YIELD * cap
    return kg / LHV, kg
def emeoh(grid, **kw):
    e, _ = kwh_per_mj(kw.get("sec"), kw.get("syn"), kw.get("cap"))
    return e * grid + kw.get("other", INV["other"][0])
E, EKG = kwh_per_mj()
# hourly grid
ts, v = [], []
for f in sorted(glob.glob(os.path.join(HERE, "data", "fi_*.json"))):
    d = json.load(open(f)); ts += d["unix_seconds"]; v += d["co2eq"]
ts = np.array(ts); v = np.array([np.nan if x is None else x for x in v], float)
_, i = np.unique(ts, return_index=True); ts, v = ts[i], v[i]
keep = (ts >= 1735682400) & (ts < 1767218400)    # 2025-01-01 00:00 to 2026-01-01 00:00 Helsinki time
ts, v = ts[keep], v[keep]; v = v[~np.isnan(v)]
grid_mean = float(v.mean())
flex = {}
for cf in (1.0, 0.8, 0.6, 0.4, 0.2):
    n = int(round(cf * len(v))); g = float(np.sort(v)[:n].mean()); flex[cf] = g
WIND = 11.0   # g CO2e/kWh, IPCC AR5 median for onshore wind
cases = {
 "Fossil diesel (RED II comparator)": 94.0,
 "HVO, waste cooking oil (RED II default)": 16.0,
 "HVO, waste cooking oil (RED II typical)": 11.0,
 "e-methanol, onshore wind PPA (11 g/kWh)": emeoh(WIND),
 "e-methanol, Finnish grid, flexible (40% of hours)": emeoh(flex[0.4]),
 "e-methanol, Finnish grid, baseload": emeoh(grid_mean),
 "e-methanol, wind PPA, fossil CO2 source": emeoh(WIND) + CO2_STOICH / LHV * 1000 * 1.0,
}
# contribution analysis, wind case
cont = {"Electrolysis": H2_STOICH / YIELD * INV["sec_h2"][0] / LHV * WIND,
        "Synthesis, compression, distillation": INV["synth"][0] / LHV * WIND,
        "CO2 capture": CO2_STOICH / YIELD * INV["capture"][0] / LHV * WIND,
        "Plant, water, catalysts, distribution": INV["other"][0], "Combustion (biogenic CO2)": 0.0}
# one-at-a-time sensitivity for wind and baseload grid cases
sens = {}
for case, g in (("wind", WIND), ("grid", grid_mean)):
    base = emeoh(g); rows = []
    for k, lab in (("sec_h2", "Electrolyser energy use (48 to 58 kWh/kg H2)"), ("synth", "Synthesis electricity (0.8 to 1.6 kWh/kg)"),
                   ("capture", "Capture electricity (0.08 to 0.30 kWh/kg CO2)"), ("other", "Other inputs (2 to 6 g/MJ)")):
        kmap = {"sec_h2": "sec", "synth": "syn", "capture": "cap", "other": "other"}[k]
        lo = emeoh(g, **{kmap: INV[k][1]}); hi = emeoh(g, **{kmap: INV[k][2]}); rows.append((lab, lo, hi))
    lab = "Electricity intensity (wind 7 to 15 g/kWh)" if case == "wind" else "Electricity intensity (5th to 95th percentile hour)"
    glo, ghi = (7, 15) if case == "wind" else tuple(np.percentile(v, [5, 95]))
    rows.append((lab, emeoh(glo), emeoh(ghi))); sens[case] = {"base": base, "rows": rows}
# Monte Carlo (uniform within ranges)
rng = np.random.default_rng(1); N = 20000
mc = {}
for case in ("wind", "grid"):   # wind: intensity uniform 7 to 15 g/kWh; grid: annual mean intensity, process inputs varied
    sec = rng.uniform(*INV["sec_h2"][1:], N); syn = rng.uniform(*INV["synth"][1:], N); cap = rng.uniform(*INV["capture"][1:], N); oth = rng.uniform(*INV["other"][1:], N)
    e = (H2_STOICH / YIELD * sec + syn + CO2_STOICH / YIELD * cap) / LHV
    r = e * (rng.uniform(7, 15, N) if case == "wind" else grid_mean) + oth
    mc[case] = [float(x) for x in np.percentile(r, [5, 50, 95])]
    mc[case + "_p_below_hvo"] = float((r < 16).mean()); mc[case + "_p_below_rfnbo"] = float((r < 28.2).mean()); mc[case + "_p_below_hvo_typ"] = float((r < 11).mean())
be = {"vs_hvo_default": (16 - INV["other"][0]) / E, "vs_hvo_typical": (11 - INV["other"][0]) / E,
      "rfnbo": (28.2 - INV["other"][0]) / E, "vs_diesel": (94 - INV["other"][0]) / E}
share_below = {k: float((v < g).mean()) for k, g in (("hvo_default", be["vs_hvo_default"]), ("rfnbo", be["rfnbo"]))}
res = dict(kwh_per_mj=E, kwh_per_kg=EKG, grid_mean=grid_mean, grid_pct=[float(x) for x in np.percentile(v, [5, 25, 50, 75, 95])],
           n_intervals=int(len(v)), flex=flex, cases=cases, contribution=cont, sens=sens, mc=mc, breakeven=be, share_below=share_below)
json.dump(res, open(f"{OUT}/lca_results.json", "w"), indent=1)
# ---------- charts
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "Liberation Serif", "font.size": 9, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": "#7F7F7F", "xtick.color": "#333333", "ytick.color": "#333333"})
NAVY, STEEL, LIGHT, BRICK, GREY = "#1B365D", "#5B7FA6", "#9FB3C8", "#000000", "#7F7F7F"
C = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "..", "charts", "")
def save(f, n): f.tight_layout(); f.savefig(C + n, dpi=200); plt.close(f)
# 1 results by case
f, ax = plt.subplots(figsize=(6.6, 3.0)); labs = list(cases); vals = [cases[k] for k in labs]
cols = [GREY, STEEL, STEEL, NAVY, NAVY, NAVY, LIGHT]
labs_u = [l.replace("CO2", "CO₂") for l in labs]; ax.barh(labs_u, vals, color=cols); ax.invert_yaxis(); ax.axvline(28.2, color=BRICK, ls="--", lw=1)
ax.text(28.2 + 1, -0.75, "RFNBO threshold (28.2)", color=BRICK, fontsize=7, va="bottom"); ax.set_ylim(len(labs) - 0.5, -1.0)
for i, x in enumerate(vals): ax.text(x + 1.5, i, f"{x:.0f}", va="center", fontsize=7.5)
ax.set_xlabel("g CO₂e per MJ fuel (GWP100)"); ax.tick_params(axis="y", labelsize=7.5); ax.set_xlim(0, 105)
save(f, "lca_emethanol.png")
# 2 hourly duration curve
f, (a1, a2) = plt.subplots(1, 2, figsize=(7.0, 2.8), gridspec_kw={"width_ratios": [1.3, 1]})
srt = np.sort(v); x = np.arange(len(srt)) / len(srt) * 100
a1.plot(x, srt, color=NAVY, lw=1.2); a1.axhline(be["vs_hvo_default"], color=STEEL, ls="--", lw=1); a1.axhline(be["rfnbo"], color=BRICK, ls="--", lw=1)
a1.text(55, be["vs_hvo_default"] - 9, f"Break-even with HVO ({be['vs_hvo_default']:.0f} g/kWh)", fontsize=7, color=STEEL)
a1.text(2, be["rfnbo"] + 22, f"RFNBO threshold ({be['rfnbo']:.0f} g/kWh)", fontsize=7, color=BRICK)
a1.set_xlabel("Share of 15-minute intervals in 2025 (%)"); a1.set_ylabel("g CO₂e/kWh"); a1.set_ylim(0, max(srt) * 1.05)
cfs = [1.0, 0.8, 0.6, 0.4, 0.2]; ys = [emeoh(flex[c]) for c in cfs]
a2.bar([f"{int(c*100)}%" for c in cfs], ys, color=NAVY, width=.6); a2.axhline(16, color=STEEL, ls="--", lw=1); a2.axhline(28.2, color=BRICK, ls="--", lw=1)
for i, y in enumerate(ys): a2.text(i, y + 0.8, f"{y:.0f}", ha="center", fontsize=7.5)
from matplotlib.lines import Line2D
a2.legend(handles=[Line2D([], [], color=BRICK, ls="--", lw=1, label="RFNBO threshold (28.2)"), Line2D([], [], color=STEEL, ls="--", lw=1, label="HVO default (16)")], loc="upper right", fontsize=7, frameon=False); a2.set_ylim(0, 48)
a2.set_xlabel("Operating hours (cleanest share of the year)"); a2.set_ylabel("e-methanol, g CO₂e/MJ")
save(f, "lca_hourly.png")
# 3 tornado, grid baseload and wind
f, axs = plt.subplots(1, 2, figsize=(7.0, 2.6))
for ax, case, ttl in zip(axs, ("wind", "grid"), ("Wind PPA case", "Finnish grid, baseload")):
    b = sens[case]["base"]; rows = sorted(sens[case]["rows"], key=lambda r: abs(r[2] - r[1]))
    for i, (lab, lo, hi) in enumerate(rows):
        ax.barh(i, hi - b, left=b, color=NAVY); ax.barh(i, lo - b, left=b, color=LIGHT)
    ax.set_yticks(range(len(rows)), [r[0].replace("H2", "H₂").replace("CO2", "CO₂") for r in rows], fontsize=6.5); ax.axvline(b, color="black", lw=.8)
    ax.set_title(ttl, fontsize=8.5, loc="left", fontweight="bold"); ax.set_xlabel("g CO₂e/MJ", fontsize=8)
from matplotlib.patches import Patch
f.legend(handles=[Patch(color=LIGHT, label="Low end of range"), Patch(color=NAVY, label="High end of range")], loc="lower center", ncol=2, frameon=False, fontsize=7.5)
f.tight_layout(rect=(0, 0.07, 1, 1)); f.savefig(C + "lca_tornado.png", dpi=200); plt.close(f)
print(json.dumps({k: res[k] for k in ("kwh_per_mj", "kwh_per_kg", "grid_mean", "grid_pct", "n_intervals", "flex", "cases", "mc", "breakeven", "share_below")}, indent=1))
