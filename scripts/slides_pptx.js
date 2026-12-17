const pptxgen = require("pptxgenjs");
const fs = require("fs");
const D = JSON.parse(fs.readFileSync("data.json")).companies;
const RES = JSON.parse(fs.readFileSync("../model/neste_pathway/results.json"));
const L = JSON.parse(fs.readFileSync("../lca/lca_results.json"));
const DUR = JSON.parse(fs.readFileSync("../lca/dur.json"));
const OUT = process.argv[2] || "deck.pptx";

const HEX = { navy: "1B365D", steel: "5B7FA6", light: "9FB3C8", brick: "8C8C8C", grey: "7F7F7F", rule: "D9D9D9", tint: "F2F4F7" };
const THEME = { name: "Nordic GHG", headFontFace: "Times New Roman", bodyFontFace: "Times New Roman",
  colors: { dk1: "000000", lt1: "FFFFFF", dk2: HEX.navy, lt2: HEX.tint, accent1: HEX.navy, accent2: HEX.steel, accent3: HEX.light,
    accent4: HEX.brick, accent5: HEX.grey, accent6: HEX.rule, hlink: HEX.steel, folHlink: HEX.grey } };

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.33 x 7.5
pres.author = "Mohib Abbasi"; pres.title = "Decarbonisation in Nordic Energy and Heavy Industry";
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
const T = THEME.colors;
const C = { text1: T.dk1, text2: T.dk2, background1: T.lt1, background2: T.lt2, accent1: T.accent1, accent2: T.accent2, accent3: T.accent3, accent4: T.accent4, accent5: T.accent5, accent6: T.accent6 };
const NM = n => n === "Orsted" ? "Ørsted" : n;
const tot = y => y.s1 + y.s2m + y.s3;
const pct = (a, b) => (b - a) / a * 100;

// ---------- layouts
pres.defineSlideMaster({ title: "TITLE_DARK", background: { color: HEX.navy },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.8, y: 2.0, w: 11.7, h: 1.8, fontSize: 40, bold: true, color: C.background1, valign: "bottom", align: "left", margin: 0 }, text: "" } },
    { placeholder: { options: { name: "body", type: "body", x: 0.8, y: 4.0, w: 11.7, h: 1.6, fontSize: 18, color: C.background1, valign: "top", margin: 0 }, text: "" } },
  ] });
pres.defineSlideMaster({ title: "CONTENT", background: { color: "FFFFFF" },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.35, w: 12.1, h: 0.95, fontSize: 30, bold: true, color: C.text2, valign: "top", align: "left", margin: 0 }, text: "" } },
    { text: { text: "Mohib Abbasi  |  Nordic GHG benchmark, 2024 to 2025", options: { x: 0.6, y: 7.0, w: 8, h: 0.3, fontSize: 10, color: C.accent5, margin: 0 } } },
  ],
  slideNumber: { x: 12.2, y: 7.0, w: 0.5, h: 0.3, fontSize: 10, color: HEX.grey, align: "right" } });

const chartText = { catAxisLabelFontFace: "+mn-lt", valAxisLabelFontFace: "+mn-lt", dataLabelFontFace: "+mn-lt", legendFontFace: "+mn-lt", titleFontFace: "+mn-lt",
  catAxisLabelColor: "333333", valAxisLabelColor: "333333", dataLabelColor: "000000", catAxisLabelFontSize: 12, valAxisLabelFontSize: 11, dataLabelFontSize: 11 };
const grid = () => ({ valGridLine: { color: HEX.rule, size: 0.5 }, catGridLine: { style: "none" } });
function txt(slide, t, o) { slide.addText(t, { isTextBox: true, margin: 0, fontSize: 15, color: C.text1, valign: "top", ...o }); }
function stat(slide, x, y, w, big, small, name, col) {
  slide.addShape(pres.shapes.RECTANGLE, { x, y, w, h: 1.45, fill: { color: C.background2 }, line: { color: C.background2 }, objectName: name + " card" });
  txt(slide, big, { x: x + 0.25, y: y + 0.15, w: w - 0.5, h: 0.65, fontSize: 32, bold: true, color: col || C.text2, objectName: name + " value" });
  txt(slide, small, { x: x + 0.25, y: y + 0.8, w: w - 0.5, h: 0.6, fontSize: 13, color: C.text1, objectName: name + " label" });
}
function source(slide, t) { txt(slide, t, { x: 0.6, y: 6.6, w: 12.1, h: 0.3, fontSize: 10, color: C.accent5, objectName: "Source" }); }

// ---------- 1 title
pres.addSection({ title: "Introduction" });
let s = pres.addSlide({ masterName: "TITLE_DARK", sectionTitle: "Introduction" });
s.addText("Decarbonisation in Nordic Energy and Heavy Industry", { placeholder: "title" });
s.addText([
  { text: "A GHG benchmarking study of nine companies from their 2025 CSRD reports", options: { breakLine: true } },
  { text: "Neste, Fortum, Vattenfall, Ørsted, Statkraft, Equinor, UPM, Stora Enso and SSAB", options: { italic: true, breakLine: true } },
  { text: " ", options: { breakLine: true } },
  { text: "Mohib Abbasi, December 2026", options: { bold: true } }], { placeholder: "body" });
s.addNotes("Nine Nordic companies, 2024 and 2025 emissions from the ESRS E1 tables, plus two case studies on Neste.");

// ---------- 2 scope and method
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Introduction" });
s.addText("What the study covers and how", { placeholder: "title" });
const cards = [
  ["1", "Emissions data", "Gross Scope 1, 2 (market-based) and 3 from the ESRS E1-6 tables of the 2025 reports; 2024 values are the restated comparatives."],
  ["2", "Comparison", "Change, scope mix, Scope 3 hotspots, targets and progress. Biogenic CO₂, removals and avoided emissions stay outside the totals."],
  ["3", "Scorecard", "Seven criteria on disclosure and target quality, scored as a share of the points that apply to each company."],
  ["4", "Neste case studies", "A Pyomo MILP model of the Scope 1 and 2 pathway, and a life cycle assessment of e-methanol and HVO (ISO 14040/44 structure)."]];
cards.forEach(([n, h, b], i) => {
  const x = 0.6 + i * 3.1;
  s.addShape(pres.shapes.RECTANGLE, { x, y: 1.6, w: 2.85, h: 3.9, fill: { color: C.background2 }, line: { color: C.background2 }, objectName: `Card ${n}` });
  s.addShape(pres.shapes.OVAL, { x: x + 0.25, y: 1.85, w: 0.7, h: 0.7, fill: { color: C.text2 }, line: { color: C.text2 }, objectName: `Card ${n} circle` });
  txt(s, n, { x: x + 0.25, y: 1.85, w: 0.7, h: 0.7, fontSize: 22, bold: true, color: C.background1, align: "center", valign: "middle", objectName: `Card ${n} number` });
  txt(s, h, { x: x + 0.25, y: 2.8, w: 2.4, h: 0.5, fontSize: 19, bold: true, color: C.text2, objectName: `Card ${n} heading` });
  txt(s, b, { x: x + 0.25, y: 3.35, w: 2.4, h: 2.7, fontSize: 14, objectName: `Card ${n} text` });
});
source(s, "Sources: company annual reports 2025; GHG Protocol; ESRS E1; SBTi.");

// ---------- 3 results table
pres.addSection({ title: "Benchmark" });
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Benchmark" });
s.addText("Five of nine companies cut total emissions in 2025", { placeholder: "title" });
const SC = { Neste: "67%", Fortum: "93%", Vattenfall: "93%", Orsted: "100%", Statkraft: "64%", Equinor: "58%", UPM: "71%", "Stora Enso": "71%", SSAB: "86%" };
const hd = ["Company", "Total 2025 (Mt CO₂e)", "Change vs 2024", "Scope 1+2 change", "Scope 3 share", "Scorecard"].map(t => ({ text: t, options: { bold: true, fill: { color: HEX.rule }, color: "000000" } }));
const rows = [hd];
D.forEach(c => { const a = c.years["2024"], b = c.years["2025"]; const sg = v => { const t = v.toFixed(1); return (t === "-0.0" || t === "0.0") ? "0.0%" : (v > 0 ? "+" : "") + t + "%"; };
  rows.push([NM(c.name), (c.name === "Equinor" ? "296.7" : tot(b).toFixed(1)), sg(pct(tot(a), tot(b))), sg(pct(a.s1 + a.s2m, b.s1 + b.s2m)), Math.round(b.s3 / tot(b) * 100) + "%", SC[c.name]]); });
s.addTable(rows, { x: 0.6, y: 1.5, w: 12.1, colW: [2.6, 2.1, 1.9, 2.0, 1.8, 1.7], fontSize: 14, color: "000000", border: { type: "solid", pt: 0.5, color: HEX.grey },
  rowH: 0.43, align: "left", valign: "middle", objectName: "Results table" });
source(s, "Note: totals are S1 + S2 (market) + S3; peer totals double count fuel one company sells and another burns. Equinor and Neste scored without the SBTi criterion (SBTi has paused fossil fuel validation; my reading for Neste as a crude refiner). Source: 2025 annual reports.");

// ---------- 4 operational emissions
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Benchmark" });
s.addText("Operational emissions fall fast once coal is closed", { placeholder: "title" });
const op = D.map(c => ({ n: NM(c.name), v: pct(c.years["2024"].s1 + c.years["2024"].s2m, c.years["2025"].s1 + c.years["2025"].s2m) })).sort((a, b) => a.v - b.v);
s.addChart(pres.charts.BAR, [
  { name: "Decrease", labels: op.map(o => o.n), values: op.map(o => o.v <= 0.05 ? +o.v.toFixed(1) : 0) },
  { name: "Increase", labels: op.map(o => o.n), values: op.map(o => o.v > 0.05 ? +o.v.toFixed(1) : 0) }],
  { x: 0.6, y: 1.5, w: 7.6, h: 5.0, barDir: "bar", barGrouping: "stacked", chartColors: [HEX.navy, HEX.brick],
    showLegend: false, showTitle: true, title: "Change in Scope 1 and 2 emissions, 2024 to 2025 (%)", titleFontSize: 13, titleColor: "000000",
    valAxisMinVal: -80, valAxisMaxVal: 20, catAxisOrientation: "maxMin", catAxisLabelPos: "low", ...chartText, ...grid(), objectName: "Scope 1+2 change chart" });
stat(s, 8.7, 1.6, 4.0, "-75%", "Ørsted ended coal-fired generation", "Orsted");
stat(s, 8.7, 3.25, 4.0, "-15%", "UPM, mainly fossil-free purchased power", "UPM");
stat(s, 8.7, 4.9, 4.0, "+15%", "Neste Scope 1 and 2; cause not broken down", "Neste");
source(s, "Increases in grey. Source: 2025 annual reports, ESRS E1-6.");

// ---------- 5 scope mix
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Benchmark" });
s.addText("Scope 3 is half or more of every footprint", { placeholder: "title" });
const mx = D.map(c => { const b = c.years["2025"], t = tot(b); return { n: NM(c.name), s1: b.s1 / t * 100, s2: b.s2m / t * 100, s3: b.s3 / t * 100 }; });
s.addChart(pres.charts.BAR, [
  { name: "Scope 1", labels: mx.map(m => m.n), values: mx.map(m => +m.s1.toFixed(1)) },
  { name: "Scope 2", labels: mx.map(m => m.n), values: mx.map(m => +m.s2.toFixed(1)) },
  { name: "Scope 3", labels: mx.map(m => m.n), values: mx.map(m => +m.s3.toFixed(1)) }],
  { x: 0.6, y: 1.5, w: 8.0, h: 5.0, barDir: "bar", barGrouping: "percentStacked", chartColors: [HEX.navy, HEX.light, HEX.steel], catAxisOrientation: "maxMin",
    showLegend: true, legendPos: "b", legendFontSize: 12, showTitle: true, title: "Scope mix in 2025 (% of total)", valAxisLabelFormatCode: "0%", titleFontSize: 13, titleColor: "000000", ...chartText, ...grid(), objectName: "Scope mix chart" });
txt(s, [
  { text: "One category dominates for energy sellers", options: { bold: true, color: C.text2, fontSize: 18, breakLine: true } },
  { text: "Use of sold products is the largest Scope 3 category at most energy companies.", options: { breakLine: true } },
  { text: " ", options: { breakLine: true } },
  { text: "Own operations can be near zero while the total rises", options: { bold: true, color: C.text2, fontSize: 18, breakLine: true } },
  { text: "Ørsted's total rose 10.5% from higher gas sales. Statkraft's rose 7.5%, which it links to selling its district heating business.", options: { breakLine: true } },
  { text: " ", options: { breakLine: true } },
  { text: "Steel is the exception", options: { bold: true, color: C.text2, fontSize: 18, breakLine: true } },
  { text: "Half of SSAB's footprint is its own blast furnaces." }], { x: 9.0, y: 1.7, w: 3.7, h: 4.8, paraSpaceAfter: 4, objectName: "Scope 3 commentary" });
source(s, "Source: 2025 annual reports, ESRS E1-6.");

// ---------- 6 targets
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Benchmark" });
s.addText("Four hold validated net-zero targets; two weakened theirs", { placeholder: "title" });
const tg = [["Company", "SBTi near-term", "SBTi net zero", "Note"],
  ["Fortum", "Validated", "Validated, 2040", "Absolute target on sold gas"],
  ["Vattenfall", "Validated", "Validated, 2040", "Includes an absolute total"],
  ["Ørsted", "Validated", "Validated, 2040", "Absolute Scope 3 -50% by 2030"],
  ["SSAB", "Validated", "Validated, 2045", "-47.9% by 2033; -4.8% so far"],
  ["UPM", "Validated", "None yet", "FLAG-aligned target pending"],
  ["Stora Enso", "Validated", "None (pledge 2040)", "Absolute Scope 1 to 3 targets"],
  ["Statkraft", "None", "None", "No absolute 2030 target yet"],
  ["Equinor", "Not eligible", "Not eligible", "SBTi paused fossil fuel validation"],
  ["Neste", "Not eligible (my reading)", "Not eligible", "2030 target cut to -24%"]].map((r, i) => i === 0 ? r.map(t => ({ text: t, options: { bold: true, fill: { color: HEX.rule } } })) : r);
s.addTable(tg, { x: 0.6, y: 1.5, w: 8.2, colW: [1.6, 1.7, 2.0, 2.9], fontSize: 13, color: "000000", border: { type: "solid", pt: 0.5, color: HEX.grey }, rowH: 0.47, valign: "middle", objectName: "Targets table" });
stat(s, 9.2, 1.6, 3.5, "-50% → -24%", "Neste's 2030 Scope 1 and 2 target, revised December 2025", "Neste target");
stat(s, 9.2, 3.25, 3.5, "Twice", "Equinor lowered its net carbon intensity ambition: Feb 2025, then in its 2025 annual report", "Equinor");
stat(s, 9.2, 4.9, 3.5, "4.8%", "SSAB's cut since 2018; the big steps come with electric arc furnaces", "SSAB");
source(s, "Sources: company reports and target pages; SBTi target dashboard.");

// ---------- 7 Neste model
pres.addSection({ title: "Neste case studies" });
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Neste case studies" });
s.addText("In my model, Neste's original 2030 target misses by 0.21 Mt", { placeholder: "title" });
const yrs = Object.keys(RES[0].emissions);
const ser = (r, n) => ({ name: n, labels: yrs, values: yrs.map(y => r.emissions[y]) });
s.addChart(pres.charts.LINE, [ser(RES[0], "Current targets, no budget limit"), ser(RES[1], "Current targets, EUR 150 m/yr budget"), ser(RES[2], "Original -50% by 2030, no budget limit")],
  { x: 0.6, y: 1.5, w: 7.8, h: 5.0, chartColors: [HEX.navy, HEX.brick, HEX.steel], lineSize: 2, lineDataSymbol: "none", showLegend: true, legendPos: "b", legendFontSize: 12,
    showTitle: true, title: "Neste Scope 1 and 2 emissions by scenario (Mt CO₂e)", titleFontSize: 13, titleColor: "000000", valAxisMinVal: 0, ...chartText, ...grid(), objectName: "Neste pathway chart" });
stat(s, 8.9, 1.6, 3.8, "0.21 Mt", "Gap to -50% by 2030 in the model; carbon capture one year earlier closes it", "Gap 2030");
stat(s, 8.9, 3.25, 3.8, "0.72 Mt", "2040 floor, set by the 2.0 Mt Porvoo pool; the target needs 0.70 Mt", "2040");
stat(s, 8.9, 4.9, 3.8, "1.57 Mt", "2040 at EUR 150 m a year: 15 years gives EUR 2.25 bn, below Porvoo's EUR 2.5 bn", "Budget");
source(s, "Source: author's Pyomo MILP model solved with HiGHS. Costs, potentials and most lead times are my estimates; carbon capture size from Neste's SHARC plan. Not a forecast of Neste's options.");

// ---------- 8 LCA results
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Neste case studies" });
s.addText("E-methanol beats HVO only with dedicated clean power", { placeholder: "title" });
const lab = { "Fossil diesel (RED II comparator)": "Fossil diesel", "HVO, waste cooking oil (RED II default)": "HVO, RED II default", "HVO, waste cooking oil (RED II typical)": "HVO, RED II typical",
  "e-methanol, onshore wind PPA (11 g/kWh)": "e-methanol, wind PPA", "e-methanol, Finnish grid, flexible (40% of hours)": "e-methanol, grid, cleanest 40%", "e-methanol, Finnish grid, baseload": "e-methanol, grid, baseload", "e-methanol, wind PPA, fossil CO2 source": "e-methanol, wind, fossil CO₂" };
const ks = Object.keys(L.cases);
s.addChart(pres.charts.BAR, [{ name: "g CO₂e/MJ", labels: ks.map(k => lab[k]), values: ks.map(k => +L.cases[k].toFixed(1)) }],
  { x: 0.6, y: 1.5, w: 7.8, h: 5.0, barDir: "bar", chartColors: [HEX.grey, HEX.steel, HEX.steel, HEX.navy, HEX.navy, HEX.navy, HEX.light], catAxisOrientation: "maxMin",
    showValue: true, dataLabelPosition: "outEnd", dataLabelFormatCode: "0.0", showLegend: false, valAxisMaxVal: 100, valAxisMinVal: 0,
    showTitle: true, title: "Life cycle GHG intensity, well to wheel (g CO₂e/MJ, GWP100)", titleFontSize: 13, titleColor: "000000", ...chartText, ...grid(), objectName: "LCA results chart" });
stat(s, 8.9, 1.6, 3.8, "9.3", "g CO₂e/MJ with onshore wind, below HVO (16)", "Wind");
stat(s, 8.9, 3.25, 3.8, "39.4", "g CO₂e/MJ on the 2025 grid (RFNBO limit 28.2); about 3 on paper with PPAs", "Grid");
stat(s, 8.9, 4.9, 3.8, "78", "g CO₂e/MJ if the CO₂ comes from a fossil source", "Fossil CO2");
source(s, "ISO 14040/44 structure, not critically reviewed; no ecoinvent. Diesel and HVO: RED II Annex V. RFNBO threshold: RED III (70% saving). Regulatory case: DA (EU) 2023/1184 Art. 4(2).");

// ---------- 9 hourly grid
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Neste case studies" });
s.addText("No 15-minute interval in 2025 was clean enough", { placeholder: "title" });
const flat = v => DUR.x.map(() => v);
s.addChart(pres.charts.LINE, [
  { name: "Finnish grid 2025, sorted", labels: DUR.x.map(x => x % 20 === 0 ? String(x) : ""), values: DUR.y },
  { name: "RFNBO break-even (43.9)", labels: DUR.x.map(x => x % 20 === 0 ? String(x) : ""), values: flat(+L.breakeven.rfnbo.toFixed(1)) },
  { name: "Break-even with HVO (22.6)", labels: DUR.x.map(x => x % 20 === 0 ? String(x) : ""), values: flat(+L.breakeven.vs_hvo_default.toFixed(1)) }],
  { x: 0.6, y: 1.5, w: 7.8, h: 5.0, chartColors: [HEX.navy, HEX.brick, HEX.steel], lineSize: 3.5, lineDataSymbol: "none", showLegend: true, legendPos: "b", legendFontSize: 12,
    valAxisMinVal: 0, valAxisMaxVal: 200, catAxisLabelFrequency: 10, showCatAxisTitle: true, catAxisTitle: "Share of 15-minute intervals in 2025 (%)", catAxisTitleFontSize: 12, catAxisTitleColor: "333333",
    showTitle: true, title: "Grid intensity duration curve (g CO₂e/kWh)", titleFontSize: 13, titleColor: "000000", ...chartText, ...grid(), objectName: "Duration curve chart" });
stat(s, 8.9, 1.6, 3.8, "0%", "of intervals below 22.6 g/kWh, the break-even with HVO", "Below HVO");
stat(s, 8.9, 3.25, 3.8, (L.share_below.rfnbo * 100).toFixed(1) + "%", "of intervals below 43.9 g/kWh, the RFNBO break-even", "Below RFNBO");
stat(s, 8.9, 4.9, 3.8, "63 g/kWh", "2025 mean, from 35,040 values; cleanest interval 34", "Mean");
source(s, "Source: Energy-Charts (Fraunhofer ISE), Finland, 15-minute CO₂e intensity, used as published; author's model.");

// ---------- 10 scorecard
pres.addSection({ title: "Conclusions" });
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Conclusions" });
s.addText("Scorecard and what to ask next", { placeholder: "title" });
txt(s, "Disclosure and target quality", { x: 0.6, y: 1.5, w: 3.9, h: 0.4, fontSize: 15, bold: true, color: C.text2, objectName: "Scorecard heading" });
const sc = [["Ørsted", "100%"], ["Fortum", "93%"], ["Vattenfall", "93%"], ["SSAB", "86%"], ["UPM", "71%"], ["Stora Enso", "71%"], ["Neste", "67%"], ["Statkraft", "64%"], ["Equinor", "58%"]];
sc.forEach(([n, v], i) => {
  const y = 2.0 + i * 0.47;
  txt(s, n, { x: 0.6, y, w: 2.6, h: 0.4, fontSize: 16, valign: "middle", objectName: `Score ${i + 1} name` });
  txt(s, v, { x: 3.2, y, w: 1.2, h: 0.4, fontSize: 16, bold: true, align: "right", valign: "middle", objectName: `Score ${i + 1} value` });
});
s.addShape(pres.shapes.RECTANGLE, { x: 4.8, y: 1.55, w: 7.9, h: 4.75, fill: { color: C.background2 }, line: { color: C.background2 }, objectName: "Questions card" });
txt(s, [
  { text: "Questions for the companies", options: { bold: true, color: C.text2, fontSize: 19, breakLine: true } },
  { text: "What will bring down gas sales at Ørsted and Vattenfall?", options: { bullet: true, breakLine: true } },
  { text: "How will Neste fund the post-2030 projects its own targets rely on?", options: { bullet: true, breakLine: true } },
  { text: "When will Statkraft set absolute targets, and what happens to its gas plants?", options: { bullet: true, breakLine: true } },
  { text: "How do Stora Enso's two Scope 1 and 2 figures reconcile?", options: { bullet: true, breakLine: true } },
  { text: "How do Vattenfall's four 2025 totals (23.2 to 25.9 Mt) and two 2030 targets reconcile?", options: { bullet: true, breakLine: true } },
  { text: "Can e-fuels at Neste secure dedicated wind power and biogenic CO₂?", options: { bullet: true } }],
  { x: 5.1, y: 1.8, w: 7.3, h: 4.3, fontSize: 16, paraSpaceAfter: 10, objectName: "Questions list" });
source(s, "Scorecard: seven criteria, 0 to 2 points each; Neste and Equinor scored without SBTi validation, which the SBTi has paused for the fossil fuel sector (author's reading for Neste). Not an overall ranking. Independent analysis of public reports, not investment advice.");

pres.writeFile({ fileName: OUT }).then(() => console.log("written", OUT));
