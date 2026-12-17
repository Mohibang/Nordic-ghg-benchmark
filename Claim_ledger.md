# Claim ledger

This ledger records a line-by-line check of every factual statement in the study: the report, the slides, the README and the Excel notes. It was done on 17 December 2026 against the 2025 company reports and the other sources listed in the References. Page numbers are PDF pages.

## Method

1. I extracted every sentence of the final report PDF (668 sentences, tables and references included) and every text line of the slides and the README.
2. Every number was traced automatically to one of: the provenance log, the company source text, the data table, a calculation from the data table, or the model outputs. Of 2238 numbers, 1124 are small counts or labels, 556 match the provenance log, 451 were found in the company source text, 68 come from the data table or a calculation on it, and 5 are model outputs. The 34 left over were checked by hand: they are ISO and regulation numbers, DOIs, URLs and one model total (EUR 3,930 m, the sum of capex in results.json).
3. Every sentence that names a company (about 190) and all nine company profiles in Appendix A were read against the source page, because a number can match while the wording around it is wrong. That is where the errors below were found.
4. As a second pass I re-checked a random 20% sample of the remaining sentences (111 sentences, seed 20261217) against the sources, the model files and the regulations. I did this second pass myself; it was not done by a separate reviewer. It found no further errors.
5. Numbers in the slides and the README were checked against the report, the provenance log and the model. All match; the few not in the provenance log are changes calculated from the data table (for example Fortum Scope 1 and 2, -35.4%) or the 2040 need of 0.70 Mt (20% of 3.52 Mt).

The full sentence-by-sentence trace is in Claim_ledger_full.csv. Every number also has a row in Provenance_log.md.

## Corrections made in this check

| # | Claim as it stood | Where | Source | Page | What the source says | Status |
|---|---|---|---|---|---|---|
| 1 | Fortum 'well ahead of its Scope 1 and 2 path'; chart used 31 to 16 g/kWh (-48%) as a proxy | 3.4, 3.5, Figure 4, A.2 | Fortum Financials 2025 | p56, p62 | Scope 1 and 2 per MWh: base 2023 0.024, 2025 0.019, change to base year -18%; target -85% by 2030 | Corrected: chart and text now use Fortum's own metric (-18% of -85%); score unchanged (1) |
| 2 | Exec summary: Neste, Vattenfall, Statkraft rose 'where refineries and gas plants ran more' | Executive summary | Neste AR2025 | p111 | Neste gives no breakdown of the Scope 1 rise (report 3.3 already said so) | Removed the cause |
| 3 | Exec summary: Ørsted and Statkraft 'own operations stayed close to zero' | Executive summary | Statkraft AR2025 | p79 | Statkraft Scope 1 1.18 Mt, 20% of its total | Reworded to Ørsted only, then cut for space |
| 4 | Stora Enso Scope 1 and 2 fell because mills 'buy fossil-free power' | Executive summary | Stora Enso AR2025 | p95 | "reduction ... is primarily a result of reduction measures, such as fuel switches" | Corrected to fuel switching |
| 5 | SBTi 'does not validate oil and gas companies, refiners included', Neste 'cannot be validated' | Abstract, 3.4, Table 5 note, A.1, deck, README | SBTi oil and gas page | web | "paused all commitments and validations of targets from the fossil fuel sector"; category 1 = any direct involvement in oil production, names "refining and marketing pure players", "irrespective of percentage revenue" | Reworded: Neste is covered 'as I read the policy'; cite [8] |
| 6 | Neste 'does not publish emissions by site' | 4.1 | Neste AR2025 and data package | whole documents | No site-level emissions found | Reworded to 'I found no site-level emissions' |
| 7 | Neste 'no further major investment is possible for now' | 4.1 | Neste press release 15 Dec 2025 | web | "current financial position does not allow further major capital expenditure beyond the ongoing 2.5 billion euros investment" | Added 'beyond the Rotterdam expansion' |
| 8 | Neste 'on track for 2030 only because it lowered the target' | 3.5 | Neste AR2025 | p107 | 3.08 Mt, 12% below the 2019 baseline of 3.52 Mt; 2.68 Mt (-24%) in 2024 | Reworded: cut slipped from 24% to 12%, just behind a straight line |
| 9 | 'five of the nine' have absolute SBTi targets covering Scope 3 | 6. Discussion | UPM AR2025 | p83 | Scope 3 materials and logistics -30% by 2030 vs 2018, SBTi-approved | Corrected to six (UPM added) |
| 10 | Vattenfall 'gas plants in the Netherlands to move to biogas or hydrogen' | A.3 | Vattenfall A&S Report 2025 | p89 | "Replacing fossil gas with biogas and/or hydrogen" (no country named) | Netherlands removed |
| 11 | Ørsted '8.9 GW of renewable capacity under construction' | A.4 | Ørsted AR2025 | p32, p7 | "8.9 GW Decided (FID'ed) renewable capacity"; 8.1 GW offshore under construction | Reworded to decided (FID'ed) |
| 12 | Equinor net zero 2050 'in step with society' (quoted) | A.6 | Equinor AR2025 | p12 | "become a net-zero energy company by 2050" | Quote removed |
| 13 | UPM counts fossil CO2 only, 'CH4/N2O excluded' | 3.5, A.7 | UPM AR2025 | p84 | "UPM only reports CO2 for Scope 1. Other Greenhouse Gas (GHG) emissions such as CH4 and N2O are not material." | Added UPM's reason; score unchanged |
| 14 | Stora Enso two Scope 1 and 2 figures: 'the boundary is not explained' | 3.5, A.8 | Stora Enso AR2025 | p99 | "science-based targets follow a different consolidation principle (GHG protocol)" | Corrected: reason given, figures still not reconciled |
| 15 | Stora Enso 'no intensity metric per tonne' | A.8 | Stora Enso AR2025 | E1 section | Intensity given per net revenue | Reworded to 'I found no per-tonne intensity in the E1 section' |
| 16 | Revised ESRS 'clarifies the guidance on GHG emissions' | 1. Introduction | Delegated Regulation (EU) 2026/1563 | OJ | Act confirmed (CSSF, EFTA, Linklaters); E1 detail not checked | Softened to 'a shorter set with fewer data points' |
| 17 | Scope 3 categories left blank 'without giving a reason' (Neste, Vattenfall, Ørsted, Equinor, SSAB) | 3.2, App. B, scorecard | Company E1 sections | Neste p113, VF p128, Ørsted p80, Equinor p114, SSAB p83 | e.g. SSAB: "The following Scope 3 categories are not considered as being material for SSAB and so are not reported: 9 and 11-15" | Corrected earlier today (commit e2ab0c2) |
| 18 | Equinor rise from 'larger volumes of oil and gas sold' | 3.1 | Equinor AR2025 | p114 | "This increase is mainly driven by higher gas production in the US portfolio" | Corrected earlier today |
| 19 | Stora Enso primary data share 'not quantified' | App. B | Stora Enso AR2025 | p98 | "The share of primary data used ... is approximately 12%" | Corrected earlier today |
| 20 | Vattenfall Scope 1 up because gas plants 'ran more hours' | 3.3, A.3 | Vattenfall A&S Report 2025 | p91 | "increased number of running hours in existing gas fired assets, and increased electricity consumption" | Completed |
| 21 | Deck: Neste '+15%, higher refinery emissions' | Deck slide 4 | Neste AR2025 | p111 | Cause not broken down | Reworded |
| 22 | Deck: Equinor 296.6 Mt | Deck slide 3 | Equinor AR2025 | p113 | Total 296.7 | Corrected earlier today |

## Company statements verified without change

| # | Claim | Where | Source | Page | Source text or value | Status |
|---|---|---|---|---|---|---|
| 1 | Ørsted Scope 1 -75%, Fortum -44% | Exec, 3.3, README | Ørsted AR2025 / Fortum Fin. 2025 | p78 / p62 | 0.733 to 0.185 Mt; 1.351 to 0.758 Mt | Verified |
| 2 | Statkraft cat 11 more than tripled, linked to district heating sale and gas for peaking plants | Exec, A.5 | Statkraft AR2025 | p74, p79 | 456,053 to 1,605,048 t (+251.9%); "mainly linked to the sale of district heating business and gas deliveries to gas-fired peaking power plants" | Verified |
| 3 | Statkraft has not set absolute 2030 targets; transition plan not fully aligned with ESRS | Exec, 3.5, A.5 | Statkraft AR2025 | p74 | "has not yet set absolute GHG emissions reduction targets for 2030 ... we have not established a transition plan fully aligned with ESRS requirements" | Verified |
| 4 | Statkraft ceiling 20 g set above current level; 14.8 g in 2025 | 3.4, 6, A.5 | Statkraft AR2025 | p5, p74 | "maximum intensity target is set above current levels"; 14.8 g CO2eq/kWh | Verified |
| 5 | Statkraft sustainability strategy revised in 2026 | A.5 | Statkraft AR2025 | strategy section | "In 2026, we will revise our sustainability strategy" | Verified |
| 6 | Statkraft gives a reason for every excluded Scope 3 category | 3.2, A.5 | Statkraft AR2025 | p79 | e.g. cat 5 "low magnitude ... <0.1%"; cat 10 "does not have any category 10 emissions" | Verified |
| 7 | Equinor ambition for operated emissions not fully aligned with ESRS boundary | 2.4 | Equinor AR2025 | p107 | "The ambition for operated GHG emissions is not fully aligned with the ESRS boundaries" | Verified |
| 8 | Equinor Scope 3 is 'significant' categories | 2.4, A.6 | Equinor AR2025 | p113 | "Significant scope 3 GHG emissions 287.6" | Verified |
| 9 | Equinor operated S1+2 -34% vs 2015; NCI 64.9 vs 67.4 (2019); upstream 6.2 to 6.3 kg/boe | 3.4, A.6, Figure 4 | Equinor AR2025 | p105, p107 | "10.1 million tonnes ... 34% reduction from our 2015 baseline"; "from 67.4 g CO2e/MJ in 2019 to 64.9"; "6.3 kg CO2/boe in 2025 from 6.2" | Verified |
| 10 | Equinor operational-control Scope 1 10.0 Mt | A.6 | Equinor AR2025 | p113 | GHG emissions operational control, Scope 1 10.0 (2025), 10.9 (2024) | Verified |
| 11 | SSAB rise: higher production plus new Scope 3 emission factors | 3.1, 3.3 | SSAB AR2025 | p84, review of the year | "year-to-year variations largely reflect changes in production levels"; crude steel production 3% higher; Scope 3 "mainly explained by changes in emission factors" | Verified |
| 12 | SSAB route intensities 1.85 to 1.86 and 0.59 to 0.48 t/t | A.9 | SSAB AR2025 | E1 metrics | market-based 1.85 (2024), 1.86 (2025); US 0.59 to 0.48 | Verified |
| 13 | SSAB supplier-specific data about 3% | 3.2, App. B | SSAB AR2025 | p84 | "about 3% of the reported Scope 3 emissions" | Verified |
| 14 | Vattenfall primary data 96% | 3.2, App. B | Vattenfall A&S Report 2025 | p93 | "96 percent of Scope 3 emissions are calculated based on primary data" | Verified |
| 15 | Neste primary data 74.7%; GoO 90.7% of electricity | 3.2, 4.1, A.1 | Neste AR2025 | p112 | "74.7% (2024: 61.3%; recalculated)"; "90.7% (2024: 86.2%) ... covered by GoOs" | Verified |
| 16 | Equinor primary data 2%; cat 9 pending data | 3.2, App. B | Equinor AR2025 | p114 | "The remaining categories (2% of total scope 3 emissions) are based on primary data"; cat 9 "not currently reported" | Verified |
| 17 | Neste targets -24/-50/-80% vs 2019; 12% cut in 2025; baseline 3.52 Mt | 3.4, A.1, 4 | Neste AR2025; press release | p107; web | "Scope 1 & 2: Reduce ... by 24% by 2030, 50% by 2035, and 80% by 2040 compared to 2019 baseline"; "0.4 MtCO2e (12%) reduction ... 2019 baseline of 3.52" | Verified |
| 18 | Neste use-phase intensity 54 g/MJ; purchased goods 7.39 to 5.07 Mt; avoided 14.2 vs 12.1 | A.1, 3.6 | Neste AR2025 | p106, p111 | 54 gCO2e/MJ, 7% reduction; 5,070,000 / 7,390,000; 14.2 / 12.1 MtCO2e | Verified |
| 19 | Fortum sold fossil fuels 1.40 Mt, +47% vs 2023, target -55% by 2033; +10% in 2025 from Polish gas customers | 3.5, A.2, 7.1 | Fortum Financials 2025 | p56, p62 | 949,800 to 1,395,800 t (+47%); "gas sales increased ... 10% rise"; "larger customer base in the enterprise customers business in Poland" | Verified |
| 20 | Fortum absolute targets on sold fossil fuels and on fuel and energy related activities | 3.5, A.2 | Fortum targets page; Fin. 2025 | web; p56 | "Reduce absolute Scope 3 GHG emissions from fuel- and energy-related activities by 90% (2040)" | Verified |
| 21 | Fortum Scope 1 fell after recycling and waste divestment and Suomenoja closure | A.2 | Fortum Financials 2025 | E1-6 notes | "decreased by 0.59 ... divestment of the recycling and waste business ... closure of the Suomenoja coal-fired CHP plant" | Verified |
| 22 | Fortum coal exit by end 2027; 99% renewables and nuclear both years; 26 to 16 and 11 to 8 g/kWh | A.2 | Fortum Financials 2025 | p11, p56 | "exit coal by the end of 2027"; "99% (2024: 99%)" | Verified |
| 23 | Vattenfall sold fossil fuels +7.8%; 48% of total; credits 0.6 Mt; biogenic Scope 1 1.1 Mt | A.3, 3.6, 7.1 | Vattenfall A&S Report 2025 | p88, p93 | 10.2 to 11.0 Mt, +7.8%; "Sold fossil fuels (Scope 3 cat. 11), 48%"; credits 0.5 (2024), 0.6 (2025); biogenic Scope 1 1.1 | Verified |
| 24 | Vattenfall intensity 110.4 to 33.0 g (target 25.4); Scope 1 plus sold electricity 66.6 to 48.3 | 3.4, A.3, Figure 4 | Vattenfall A&S Report 2025 | p88 | 110.4 / 33.7 / 33.0 / 25.4; 199.1 / 66.6 / 48.3 | Verified |
| 25 | Vattenfall Nordlicht I and II ~1.6 GW FID; 100% renewable and recycled fuel for district heating in Sweden | A.3 | Vattenfall A&S Report 2025 | p9, p13 | "Final investment decisions have been made for ... Nordlicht I and II"; "Achieved 100 percent renewable and recycled fuel for district heating in Sweden" | Verified |
| 26 | Ørsted intensity 4 g (target 6 g by 2030, base 136); S1-3 excl. cat 11 91 to 69 g; Scope 3 9 vs 29 Mt base; cat 11 6 vs 24 | 3.4, 6, A.4 | Ørsted AR2025 | p76 | target table: 4 / 136 (97%); 69 / 322; 9 / 29 (69%); 6 / 24 (75%) | Verified |
| 27 | Ørsted biogenic 4.3 Mt; capital goods restated 3.05 to 1.41 Mt; RECs 100% | 3.6, A.4 | Ørsted AR2025 | p78-p80 | 4,347,346 t; "C2: capital goods: 3,050,022"; "100 % of our own electricity consumption with unbundled renewable energy certificates" | Verified |
| 28 | UPM S1-2 -58% vs 2015; S3 materials and logistics -22% vs 2018; cat 4 +8% and above 2018; reasonable assurance | 3.4, A.7 | UPM AR2025 | p83, p66 | 6.80 to 2.87 Mt (-58%); -22% (target -30%); 1.18 / 1.25 / 1.34 Mt; "Scope 1 and 2 emissions have been subject to reasonable assurance" | Verified |
| 29 | UPM long-term target waits for FLAG guidance; coal and peat use | 3.4, 3.2, A.7 | UPM AR2025 | p52, p56 | "SBTi has temporarily suspended the use of the timber and wood fibre pathway"; "The use of coal and peat decreased by 5%" | Verified |
| 30 | Stora Enso S1-2 -61% and S3 -38% vs 2019; 1.03 Mt in target tracking; Climate Pledge 2040; coal and gas use | 3.4, A.8 | Stora Enso AR2025 | p6, p95, p96 | "61% reduction in Scope 1 and 2 ... 38% reduction in Scope 3"; "totalled 1.03 million tonnes"; coal 1.0 TWh, natural gas 0.8 TWh | Verified |
| 31 | Stora Enso warns biogenic accounting could change | 3.6 | Stora Enso AR2025 | p100 | "A change in the accounting standards for these emissions could affect the Group's pathway" | Verified |
| 32 | Stora Enso sink -3.8, storage -1.9, substitution -14.6 Mt | 3.6, A.8 | Stora Enso ESG presentation Q4 2025 | web | "-3.8 -1.9 -14.6 ... million tonnes of CO2" | Verified |
| 33 | Biogenic CO2: UPM 12.14, Statkraft 0.549 Mt | 3.6 | UPM AR2025 / Statkraft AR2025 | p84 / p79 | 12,140,000 t; 548,923 t | Verified |
| 34 | Equinor GWP glossary AR5 methane 28; Ørsted coal stopped H2 2024 | 2.2, 3.3 | Equinor AR2025 / Ørsted AR2025 | p319 / p78 | as quoted | Verified (earlier today) |
| 35 | Revised ESRS (EU) 2026/1563 of 3 July 2026, applies from FY2027 | 1, refs | CSSF; EFTA EEA-Lex; Linklaters | web | Commission Delegated Regulation (EU) 2026/1563 of 3 July 2026 | Verified |

## Judgement calls

These rest on my reading, and the report says so where they appear.

- Scope 3 completeness in the scorecard: a category excluded while data is still pending gets partial credit (1 of 2); a category excluded as not relevant or immaterial gets full credit. This follows the GHG Protocol Scope 3 Standard, which accepts the second kind of reason and not the first. Giving full credit for any stated reason would raise Equinor to 67% and UPM and Stora Enso to 79%.
- Neste on-track score 1: its Scope 3 cut slipped from 24% to 12% in 2025, just behind a straight line, but it reached its 2030 level in 2024. A score of 0 would also be defensible and would lower Neste to 58%.
- UPM gets 1 and SSAB 2 for an absolute Scope 3 target, because UPM's target covers only materials and logistics.
- The SBTi pause on the fossil fuel sector applies to Equinor by name. That it also covers Neste is my reading of the policy text, which includes refining and marketing companies whatever their share of revenue.

## Limits

- All company figures are self-reported and may be restated in later reports.
- The Neste pathway model is an illustration. Its costs, ramp rates, ETS path and budget are my estimates, each marked as such in Table 6 and the provenance log.
- I did not check the results against the TPI benchmark, and I did not check the detailed E1 data points of the revised ESRS (Delegated Regulation (EU) 2026/1563).
