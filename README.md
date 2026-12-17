# Decarbonisation in Nordic energy and heavy industry

**An independent GHG benchmarking study of nine Nordic companies, 2024 vs 2025: Neste, Fortum, Vattenfall, Ørsted, Statkraft, Equinor, UPM, Stora Enso and SSAB**

*By Mohib Abbasi, MSc Sustainability Science and Energy System Modelling · December 2026*

**[Read the full study (PDF, 38 pages)](report/Nordic_GHG_Benchmark_Study_2025.pdf)** · **[Excel model](model/Nordic_GHG_Benchmark_2024-2025.xlsx)** · **[Word version](report/Nordic_GHG_Benchmark_Study_2025.docx)** · **[Slides (10)](report/Nordic_GHG_Benchmark_Slides.pptx)**

---

## What this is

I read the 2025 annual and sustainability reports (CSRD / ESRS E1) of nine Nordic companies in energy, forest products and steel, and put their numbers side by side. The study covers:

- Scope 1, 2 and 3 emissions for 2024 and 2025, scope mix and Scope 3 hotspots
- Climate targets: net zero, near-term targets, base years, SBTi status and progress
- Decarbonisation levers, and where disclosure falls short
- An ESRS E1 disclosure and target-quality scorecard
- Carbon flows outside the inventory: biogenic CO₂, forest sinks, avoided emissions and carbon credits
- **A Pyomo optimisation model of Neste's Scope 1 and 2 pathway**, with a sensitivity analysis
- **A life cycle assessment structured to ISO 14040/44** of e-methanol and waste-based renewable diesel (HVO), using 15-minute Finnish grid data for 2025, with sensitivity and Monte Carlo analysis (not critically reviewed)

## Main findings

| Company | Sector | Total 2025 (Mt CO₂e) | Change vs 2024 | Scope 1+2 change | Scope 3 share | Scorecard |
|---|---|---:|---:|---:|---:|---:|
| Neste | Energy | 54.7 | -7.6% | +14.8% | 94% | 67% (SBTi n/a) |
| Fortum | Energy | 12.1 | -6.0% | -35.4% | 93% | 93% |
| Vattenfall | Energy | 23.2 | -5.7% | +3.1% | 85% | 93% |
| Ørsted | Energy | 9.0 | +10.5% | -74.7% | 98% | 100% |
| Statkraft | Energy | 6.0 | +7.5% | +1.6% | 80% | 64% |
| Equinor | Energy | 296.7 | +2.7% | -8.2% | 97% | 58% (validation n/a) |
| UPM | Forest | 10.6 | -8.7% | -15.1% | 73% | 71% |
| Stora Enso | Forest | 5.7 | -2.1% | -14.4% | 79% | 71% |
| SSAB | Steel | 21.6 | +3.4% | 0.0% | 50% | 86% |

1. **Scope 3 is 50 to 98% of every footprint.** For most energy companies one category, the use of sold products, dominates.
2. **Coal exit is the biggest operational lever.** Ørsted cut Scope 1 by 75% and Fortum by 44%. Neste, Vattenfall and Statkraft saw their own emissions rise.
3. **Steel works differently.** Half of SSAB's footprint is its own blast furnaces. Its SBTi-validated target is -47.9% by 2033, but it has reduced only 4.8% from 2018 so far, because the cuts come in steps as electric arc furnaces replace blast furnaces.
4. **Targets are diverging.** Fortum, Vattenfall, Ørsted and SSAB have SBTi-validated near-term and net-zero targets. Neste cut its 2030 target from -50% to -24%, and Equinor lowered its intensity ambition twice (in February 2025 and in its 2025 annual report). The SBTi has paused validation for the fossil fuel sector; as I read the policy this covers Equinor and Neste (a crude oil refiner), so both are scored as not applicable on that criterion.
5. **Intensity targets can hide absolute growth.** Ørsted's Scope 1-3 intensity fell 24% while its Scope 3 rose 19%.
6. **Large flows sit outside the totals.** UPM's biogenic CO₂ (12.1 Mt) is about six times its fossil Scope 1.
7. **Certificates and physics can disagree.** In the Neste model about 63% of the cheapest 2030 cut comes from energy contracts and certificates, and grid-based e-methanol can be certified as an RFNBO while physically emitting more than HVO.

Together the nine reported 32.6 Mt of Scope 1 and 2 emissions in 2025. Scope 3 is not summed across companies, because fuel that one company sells and another burns would be counted twice.

## Modelling extension: an illustrative model of Neste's targets

I built a small mixed-integer model (Pyomo + HiGHS) that picks the cheapest mix and timing of seven abatement options, from renewable power contracts to carbon capture and the conversion of the Porvoo refinery. Capital spending is spread over construction years, capex is annualised so late projects are not penalised by the model horizon, and options that act on the same emissions share a limit. It is an illustration: apart from the inputs that Table 6 of the report marks as sourced (for example the 0.36 Mt/yr carbon capture size from Neste's SHARC plan), the costs, potentials and lead times are my own estimates, so the results describe this model and are not a forecast of Neste's options.

- In the model the -24% by 2030 and -50% by 2035 targets are reachable. The -80% by 2040 target needs the Porvoo conversion and is just missed (-80% is 0.70 Mt; the model reaches 0.72 Mt). That floor is set by the 2.0 Mt of emissions the Porvoo conversion can remove.
- Under the lead times I assumed, the model misses the original -50% by 2030 by 0.21 Mt (-44%). The gap is small: carbon capture one year earlier closes it, and so does leaving out the 0.25 Mt I assumed for the Rotterdam expansion. Neste's own Scope 1 and 2 moved by 0.40 Mt between 2024 and 2025.
- With an average budget of EUR 150 million a year, Porvoo is never built and 2040 emissions stay at 1.57 Mt (about -55%): fifteen years at EUR 150 million is EUR 2.25 billion, less than Porvoo's EUR 2.5 billion. At EUR 250 million a year Porvoo is built for 2040 but 2035 is missed by 0.05 Mt; at EUR 350 million a year the result is the same as with no limit.

The life cycle assessment shows that e-methanol beats waste-based HVO (RED II default value) only with electricity below about 23 g CO₂e/kWh. Made with onshore wind it reaches about 9 g CO₂e/MJ. On the 2025 Finnish grid it reaches about 39 g CO₂e/MJ, physically above the RFNBO threshold of 28.2, and no 15-minute interval of 2025 was below 23 g CO₂e/kWh. The regulation can still certify such a plant: Finland passes the 18 g CO₂e/MJ grid test in Delegated Regulation (EU) 2023/1184, so electricity backed by renewable PPAs counts as zero and the fuel reports about 3 g CO₂e/MJ on paper. With CO₂ from a fossil source it is close to diesel.

Code: [`model/neste_pathway/`](model/neste_pathway/) and [`lca/`](lca/) (grid data in `lca/data/`: Energy-Charts, Fraunhofer ISE, CC BY 4.0). Table 6 of the report lists every model input and says which are sourced and which are my estimates.

![Neste pathway](charts/neste_wedges.png)
![e-methanol vs HVO](charts/lca_emethanol.png)
![Hourly grid analysis](charts/lca_hourly.png)
![Scope mix](charts/mix.png)
![Target progress](charts/progress.png)

## Method

GHG Protocol Corporate and Scope 3 Standards as applied by each company. Gross emissions come from the ESRS E1-6 tables, and Scope 2 is market-based in the totals. Biogenic CO₂, removals and avoided emissions are excluded from the totals. All numbers and sources are in the Excel model, and [`Provenance_log.md`](Provenance_log.md) gives the source document and page for every figure in the report, model, slides and summary charts, or marks it as my own calculation or assumption. [`Claim_ledger.md`](Claim_ledger.md) records a sentence-by-sentence check of the report against the sources, with the corrections it led to and the judgement calls that remain. The `scripts/` folder holds the code (Python with openpyxl and matplotlib, docx-js for the Word report and pptxgenjs for the slides) that builds the model, the charts and the report from one dataset (`scripts/data.py`).

Install: `pip install -r requirements.txt` and `npm install` (from the repo root). `recalc_xlsx.py` also needs LibreOffice, which fills in the formula results so the Excel charts show data.

To rebuild: `cd lca && python lca.py . ../charts/ && cd ../scripts && python charts.py && python build_xlsx.py && python recalc_xlsx.py ../model/Nordic_GHG_Benchmark_2024-2025.xlsx ../model/Nordic_GHG_Benchmark_2024-2025.xlsx && node report_docx.js ../report/out.docx && python docx_to_pdf.py ../report/out.docx ../report/out.pdf && node slides_pptx.js ../report/slides.pptx && python fix_themes.py ../report/slides.pptx ../model/Nordic_GHG_Benchmark_2024-2025.xlsx`; for the model, `cd model/neste_pathway && python neste_pathway.py results.json && python budget_sweep.py && python go_sensitivity.py && python model_charts.py results.json`.

**Limitations:** the data is self-reported and mostly carries limited assurance, target boundaries and GWP versions differ between companies (see Appendix B of the report), and Scope 3 figures are estimates of very different quality. The scorecard is my own judgement, using the criteria stated in the report; I do not rank the companies overall.

## Skills demonstrated

GHG accounting (Scope 1-3) · CSRD / ESRS E1 · SBTi target assessment · ESG disclosure analysis · carbon accounting for bio-based industries · MILP optimisation (Pyomo, HiGHS) · life cycle assessment (ISO 14040/44 structure, hourly grid data, Monte Carlo) · Excel modelling · Python data visualisation

---
**Disclaimer:** I did this study on my own. It is not affiliated with or endorsed by any of the companies named in it. All figures come from public reports and web pages available in December 2026, and the provenance log shows where each one comes from. The scorecard and the Neste model are my own assessment, and the model rests largely on my own estimates, so neither should be read as a company's view or as investment advice. If you find an error, or a company has newer figures, please open an issue or tell me and I will correct it.

## Licence

Code: MIT. Report, slides, Excel model, charts and text: CC BY 4.0 (credit: Mohib Abbasi, Nordic GHG Benchmark Study 2025). Grid data: Energy-Charts, Fraunhofer ISE, CC BY 4.0. See [LICENSE](LICENSE).
