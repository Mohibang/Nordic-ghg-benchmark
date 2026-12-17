"""Current targets under different average investment budgets (EUR m per year)."""
import json, sys
sys.path.insert(0, '.')
import neste_pathway as N
out = []
for b in (150, 250, 350):
    r = N.solve("current", b)
    out.append({"budget": b, "e2030": r["emissions"][2030], "e2035": r["emissions"][2035], "e2040": r["emissions"][2040],
                "capex": round(sum(r["capex"].values())), "met": all(v < 1e-3 for v in r["shortfall"].values()),
                "porvoo": {"Porvoo crude-to-renewables conversion": r["online"]["Porvoo crude-to-renewables conversion"]}})
    print(out[-1])
json.dump(out, open("budget_sweep.json", "w"), indent=1)
