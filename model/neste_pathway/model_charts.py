import json, sys, numpy as np
sys.path.insert(0, '.')
from neste_pathway import ASSUMPTIONS, BASE_2019, E2025, GROWTH, YEARS, ETS
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
O = sys.argv[2] if len(sys.argv) > 2 else "../../charts/"
res = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "results.json"))
plt.rcParams.update({"font.family": "Liberation Serif", "font.size": 9, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": "#7F7F7F", "xtick.color": "#333333", "ytick.color": "#333333"})
NAVY, STEEL, LIGHT, BRICK, GREY = "#1B365D", "#5B7FA6", "#9FB3C8", "#000000", "#7F7F7F"
PAL = [NAVY, "#2E5A88", STEEL, "#7E9CBF", LIGHT, "#C9D6E3", "#4D4D4D"]
def save(f, n): f.tight_layout(); f.savefig(O + n, dpi=200); plt.close(f)
# 1 wedge chart, current targets uncapped
r = res[0]; y = [int(k) for k in r["emissions"]]; base = np.array([E2025 + GROWTH[k] for k in y])
f, ax = plt.subplots(figsize=(6.4, 3.2)); bottom = np.array([r["emissions"][str(k)] for k in y])
ax.fill_between(y, 0, bottom, color="#E7EBF0", label="Remaining Scope 1+2")
for i, o in enumerate(ASSUMPTIONS):
    a = np.array([r["abatement"][o][str(k)] for k in y])
    if a.max() < 1e-3: continue
    ax.fill_between(y, bottom, bottom + a, color=PAL[i % len(PAL)], label=o.replace("H2", "H₂"), lw=0); bottom = bottom + a
ax.plot(y, base, color="black", lw=1, ls="--", label="No-action baseline")
for ty, fr in {2030: .76, 2035: .5, 2040: .2}.items(): ax.plot(ty, fr * BASE_2019, "D", color=BRICK, ms=5)
ax.plot([], [], "D", color=BRICK, label="Neste target (current)")
ax.set_ylabel("Mt CO₂e"); ax.set_xlim(2026, 2040); ax.set_ylim(0, 3.6)
ax.legend(fontsize=6.5, frameon=False, loc="center left", bbox_to_anchor=(1.0, .5)); save(f, "neste_wedges.png")
# 2 scenarios
f, ax = plt.subplots(figsize=(6.4, 3.0)); styles = [(NAVY, "-"), (NAVY, "--"), (STEEL, "-"), (STEEL, "--")]
labels = ["Current targets, no capex limit", "Current targets, EUR 150 m/yr average budget", "Original target (-50% by 2030), no capex limit", "Original target, EUR 150 m/yr average budget"]
for (c, ls), lab, rr in zip(styles, labels, res): ax.plot(y, [rr["emissions"][str(k)] for k in y], color=c, ls=ls, lw=1.6, label=lab)
ax.plot(y, base, color=GREY, lw=1, ls=":", label="No-action baseline")
for ty, fr in {2030: .76, 2035: .5, 2040: .2}.items(): ax.plot(ty, fr * BASE_2019, "D", color=BRICK, ms=5)
ax.plot(2030, .5 * BASE_2019, "s", color=BRICK, ms=5, mfc="white"); ax.set_ylabel("Mt CO₂e"); ax.set_ylim(0, 3.6)
ax.legend(fontsize=6.5, frameon=False, loc="lower left"); save(f, "neste_scenarios.png")
# 3 MAC curve (levelised, 2030 ETS shown)
CRF = 0.08 / (1 - 1.08 ** -20)
mac = []
for o, (k, pot, capex, opex, *_ ) in ASSUMPTIONS.items():
    lc = (capex * CRF if k == "cont" else capex * CRF / pot) + opex; mac.append((lc, pot, o))
mac.sort(); f, ax = plt.subplots(figsize=(6.4, 3.0)); x = 0
for i, (lc, pot, o) in enumerate(mac):
    ax.bar(x, lc, width=pot, align="edge", color=PAL[i % len(PAL)], edgecolor="white"); ax.text(x + pot / 2, lc + 6, f"{lc:.0f}", ha="center", fontsize=7)
    x += pot
ax.axhline(ETS[2030], color=BRICK, lw=1, ls="--"); ax.text(x, ETS[2030] + 5, f"EU ETS 2030 (assumed): EUR {ETS[2030]:.0f}/t", ha="right", fontsize=7, color=BRICK)
ax.set_xlabel("Cumulative abatement potential (Mt CO₂e per year)"); ax.set_ylabel("EUR per t CO₂e")
ax.legend(handles=[plt.Rectangle((0, 0), 1, 1, color=PAL[i % len(PAL)]) for i in range(len(mac))], labels=[m[2].replace("H2", "H₂") for m in mac], fontsize=6.5, frameon=False, loc="upper left")
save(f, "neste_mac.png")
json.dump([{"option": o, "levelised_eur_t": round(lc), "potential_mt": pot} for lc, pot, o in mac], open("mac.json", "w"), indent=1)
# The e-methanol LCA and its charts are produced by lca/lca.py
print("charts ok")
