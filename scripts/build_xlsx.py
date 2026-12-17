import sys; sys.path.insert(0,".")
from data import COMPANIES, SOURCES
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, Reference
from openpyxl.utils import get_column_letter
OUT=sys.argv[1] if len(sys.argv)>1 else '../model/Nordic_GHG_Benchmark_2024-2025.xlsx'
wb=Workbook()
from openpyxl.styles import NamedStyle
wb._named_styles["Normal"].font=Font(name="Times New Roman",size=11)
H=Font(name="Times New Roman",bold=True,color="000000"); HF=PatternFill("solid",fgColor="D9D9D9")
T=Font(name="Times New Roman",bold=True,size=14,color="000000"); IN=Font(name="Times New Roman",color="000000")
thin=Side(style="thin",color="808080"); B=Border(top=thin,bottom=thin,left=thin,right=thin)
wrap=Alignment(wrap_text=True,vertical="top")
def header(ws,row,cols):
    for i,c in enumerate(cols,1):
        x=ws.cell(row=row,column=i,value=c); x.font=H; x.fill=HF; x.alignment=Alignment(wrap_text=True,vertical="center"); x.border=B
def widths(ws,w):
    for i,v in enumerate(w,1): ws.column_dimensions[get_column_letter(i)].width=v

# 1 Overview
ws=wb.active; ws.title="Overview"
rows=[("Nordic Energy and Industry GHG Benchmark, 2024 vs 2025",),
("Prepared by: Mohib Abbasi, December 2026. Independent analysis based only on public company reports.",),
("",),
("Purpose","Compare Scope 1, 2 and 3 emissions, climate targets and decarbonisation levers of nine Nordic companies in energy, forest products and steel."),
("Companies","Energy: Neste, Fortum, Vattenfall, Ørsted, Statkraft, Equinor. Industry: UPM, Stora Enso, SSAB"),
("Years","2024 and 2025 (2023 where comparable). Latest reports: Annual / Sustainability Statements 2025 (CSRD/ESRS E1)."),
("Units","Million tonnes CO2e (Mt). Scope 2 = market-based unless stated. Total = S1 + S2 (market) + S3."),
("Method","GHG Protocol Corporate Standard and Scope 3 Standard as applied by each company; ESRS E1-6 gross emissions tables used where available."),
("Inputs","Hard-coded values are taken from the reports listed on the Sources sheet; all derived values are formulas."),
("Caveats","Group boundaries and target boundaries differ (see Reporting_Basis), and UPM reports fossil CO2 only for S1-2. Scope 3 completeness differs. Biogenic CO2, removals and avoided emissions are excluded from totals. Peer totals are not additive: one company's Scope 3 can be another's Scope 1 (for example gas sold by Equinor and burned by a utility)."),
("Sheets","Emissions_Data, Comparison, Scope_Mix_2025, Intensity, Scope3_Hotspots, Targets, Scorecard, Levers_Gaps, Neste_Model, LCA_eMethanol, Sources, Reporting_Basis, Provenance"),]
for r in rows: ws.append(r)
ws["A1"].font=T
for r in range(4,12): ws.cell(row=r,column=1).font=Font(name="Times New Roman",bold=True); ws.cell(row=r,column=2).alignment=wrap
widths(ws,[16,110])

# 2 Emissions data
d=wb.create_sheet("Emissions_Data")
cols=["Company","Country","Sector","Year","Scope 1","Scope 2 (market)","Scope 2 (location)","Scope 3","Total S1+S2m+S3","S1 share","S2 share","S3 share","Boundary / notes"]
header(d,1,cols); r=2; rowmap={}
for c in COMPANIES:
    for y in sorted(c["years"]):
        v=c["years"][y]
        d.append([c["name"],c["country"],c["sector"],y,v["s1"],v["s2m"],v["s2l"],v["s3"]])
        for col in (5,6,7,8): d.cell(row=r,column=col).font=IN; d.cell(row=r,column=col).number_format='0.000'
        d.cell(row=r,column=9,value=f'=IF(H{r}="","n/a",E{r}+F{r}+H{r})').number_format='0.00'
        for k,col in ((10,'E'),(11,'F'),(12,'H')):
            d.cell(row=r,column=k,value=f'=IF(ISNUMBER(I{r}),{col}{r}/I{r},"n/a")').number_format='0.0%'
        d.cell(row=r,column=13,value=c["boundary"]).alignment=wrap
        rowmap[(c["name"],y)]=r; r+=1
widths(d,[12,13,30,7,10,11,11,10,13,9,9,9,70]); d.freeze_panes="A2"

# 3 Comparison
cmp=wb.create_sheet("Comparison")
cols=["Company","Total 2024","Total 2025","Change (Mt)","Change %","Direction","S1+S2 2024","S1+S2 2025","S1+S2 change %","S3 2024","S3 2025","S3 change %","Largest scope 2025","S3 share 2025"]
header(cmp,1,cols)
for i,c in enumerate(COMPANIES,2):
    a=rowmap[(c["name"],2024)]; b=rowmap[(c["name"],2025)]; D="Emissions_Data!"
    cmp.append([c["name"],f"={D}I{a}",f"={D}I{b}",f"=C{i}-B{i}",f"=C{i}/B{i}-1",f'=IF(D{i}<0,"Decrease","Increase")',
                f"={D}E{a}+{D}F{a}",f"={D}E{b}+{D}F{b}",f"=H{i}/G{i}-1",f"={D}H{a}",f"={D}H{b}",f"=K{i}/J{i}-1",
                f'=IF({D}H{b}>=MAX({D}E{b},{D}F{b}),"Scope 3",IF({D}E{b}>={D}F{b},"Scope 1","Scope 2"))',
                f"={D}L{b}"])
    for col in (2,3,4,7,8,10,11): cmp.cell(row=i,column=col).number_format='0.00'
    for col in (5,9,12,14): cmp.cell(row=i,column=col).number_format='0.0%'
n=len(COMPANIES)+1
cmp.cell(row=n+2,column=1,value="Peer median").font=Font(name="Times New Roman",bold=True)
for col,L in ((5,'E'),(9,'I'),(12,'L'),(14,'N')):
    cmp.cell(row=n+2,column=col,value=f"=MEDIAN({L}2:{L}{n})").number_format='0.0%'
widths(cmp,[12,10,10,10,9,10,10,10,11,9,9,10,14,11])
# chart: S1+S2 2024 vs 2025 (operational emissions, comparable scale)
ch=BarChart(); ch.type="col"; ch.title="Scope 1+2 emissions, 2024 vs 2025 (Mt CO2e)"; ch.y_axis.title="Mt CO₂e"
ch.add_data(Reference(cmp,min_col=7,max_col=8,min_row=1,max_row=n),titles_from_data=True)
ch.set_categories(Reference(cmp,min_col=1,min_row=2,max_row=n)); ch.height=8; ch.width=18
cmp.add_chart(ch,"B14")
ch2=BarChart(); ch2.type="col"; ch2.title="Change in total emissions 2024-2025 (%)"
ch2.add_data(Reference(cmp,min_col=5,min_row=1,max_row=n),titles_from_data=True)
ch2.set_categories(Reference(cmp,min_col=1,min_row=2,max_row=n)); ch2.height=8; ch2.width=18; ch2.legend=None
cmp.add_chart(ch2,"B31")
# scope mix 100% stacked
mix=wb.create_sheet("Scope_Mix_2025")
header(mix,1,["Company","Scope 1","Scope 2","Scope 3"])
for i,c in enumerate(COMPANIES,2):
    b=rowmap[(c["name"],2025)]
    mix.append([c["name"],f"=Emissions_Data!J{b}",f"=Emissions_Data!K{b}",f"=Emissions_Data!L{b}"])
    for col in (2,3,4): mix.cell(row=i,column=col).number_format='0.0%'
ch3=BarChart(); ch3.type="bar"; ch3.grouping="percentStacked"; ch3.overlap=100; ch3.title="Scope mix 2025 (share of total)"
ch3.add_data(Reference(mix,min_col=2,max_col=4,min_row=1,max_row=n),titles_from_data=True)
ch3.set_categories(Reference(mix,min_col=1,min_row=2,max_row=n)); ch3.height=8; ch3.width=18
mix.add_chart(ch3,"F2"); widths(mix,[12,10,10,10])

# 4 Intensity
it=wb.create_sheet("Intensity")
header(it,1,["Company","Metric (company-reported)","Unit","2023","2024","2025","Change 24-25 %","Absolute or intensity target?"])
r=2
for c in COMPANIES:
    for m,u,v23,v24,v25 in c["intensity"]:
        it.append([c["name"],m,u]+[float(v) if isinstance(v,str) else v for v in (v23,v24,v25)]); 
        for col in (4,5,6): it.cell(row=r,column=col).font=IN
        it.cell(row=r,column=7,value=f'=IF(AND(ISNUMBER(E{r}),ISNUMBER(F{r}),E{r}<>0),F{r}/E{r}-1,"n/a")').number_format='0.0%'; r+=1
kinds={"Neste":"S1-2 absolute; S3 intensity","Fortum":"S1-2 intensity; S3 absolute (gas)","UPM":"Absolute","Stora Enso":"Absolute","Orsted":"Intensity (g/kWh)","Equinor":"S1-2 absolute; S3 via net carbon intensity","Vattenfall":"S1-2 intensity; S3 absolute (sold fossil fuels) and total absolute","Statkraft":"Intensity ceiling only","SSAB":"Absolute (S1-3)"}
for rr in range(2,r): it.cell(row=rr,column=8,value=kinds[it.cell(row=rr,column=1).value])
widths(it,[12,46,14,9,9,9,13,36])

# 5 Scope 3 hotspots
s3=wb.create_sheet("Scope3_Hotspots")
header(s3,1,["Company","Largest Scope 3 category","2024 (Mt)","2025 (Mt)","Share of 2025 Scope 3"])
for i,c in enumerate(COMPANIES,2):
    nm,v25,v24=c["top_s3"]; b=rowmap[(c["name"],2025)]
    s3.append([c["name"],nm,v24,v25,f'=IF(ISNUMBER(D{i}),D{i}/Emissions_Data!H{b},"n/a")'])
    s3.cell(row=i,column=5).number_format='0.0%'
widths(s3,[12,48,10,10,18])

# 6 Targets
tg=wb.create_sheet("Targets")
header(tg,1,["Company","Net-zero commitment","Near-term Scope 1-2 target","Scope 3 target","Base year(s)","SBTi status","Renewable electricity / energy","Progress (latest)"])
for c in COMPANIES:
    t=c["targets"]; tg.append([c["name"],t["netzero"],t["near"],t["s3"],t["base"],t["sbti"],t["re"],t["progress"]])
for row in tg.iter_rows(min_row=2):
    for x in row: x.alignment=wrap
widths(tg,[12,34,40,38,14,22,32,40])

# 6b Scorecard
SC={"Neste":[2,2,2,None,0,1,1],"Fortum":[2,2,2,2,2,1,2],"Vattenfall":[2,2,1,2,2,2,2],"Orsted":[2,2,2,2,2,2,2],"Statkraft":[2,2,2,0,0,1,2],
    "Equinor":[2,1,1,None,0,1,2],"UPM":[1,1,2,1,1,2,2],"Stora Enso":[2,1,1,1,2,2,1],"SSAB":[2,2,2,2,2,0,2]}
CR=["Full CO2e reported","Scope 3 completeness","Boundary clarity","Externally validated targets","Absolute Scope 3 target","On track (all near-term targets, linear path)","Restatements explained"]
sc=wb.create_sheet("Scorecard")
header(sc,1,["Criterion"]+[c["name"] for c in COMPANIES])
for j,k in enumerate(CR):
    sc.append([k]+[("n/a" if SC[c["name"]][j] is None else SC[c["name"]][j]) for c in COMPANIES])
L=get_column_letter
sc.append(["Points"]+[f"=SUM({L(i)}2:{L(i)}8)" for i in range(2,len(COMPANIES)+2)])
sc.append(["Maximum applicable"]+[f'=2*COUNT({L(i)}2:{L(i)}8)' for i in range(2,len(COMPANIES)+2)])
sc.append(["Score (% of applicable)"]+[f"={L(i)}9/{L(i)}10" for i in range(2,len(COMPANIES)+2)])
for i in range(2,len(COMPANIES)+2): sc.cell(row=11,column=i).number_format='0%'
sc.append([]); sc.append(["Notes: 0 = not met or not found, 1 = partly, 2 = met. Equinor and Neste are n/a on validation because the SBTi does not currently validate oil and gas companies, refiners included. Author's assessment."])
widths(sc,[30]+[11]*len(COMPANIES))
# 6c Neste model summary
import json
nm_=wb.create_sheet("Neste_Model")
R_=json.load(open('../model/neste_pathway/results.json')); S_=json.load(open('../model/neste_pathway/sensitivity.json'))
header(nm_,1,["Scenario","2030 (Mt)","2035 (Mt)","2040 (Mt)","Total capex (EUR m)","Targets met?"])
labs=["Current targets, no budget limit","Current targets, EUR 150 m/yr average budget","Original target (-50% by 2030), no budget limit","Original target, EUR 150 m/yr average budget"]
for lab,r in zip(labs,R_):
    nm_.append([lab,r["emissions"]["2030"],r["emissions"]["2035"],r["emissions"]["2040"],round(sum(r["capex"].values())),"Yes" if all(v<1e-3 for v in r["shortfall"].values()) else "No"])
nm_.append([]); header(nm_,7,["Sensitivity case","Lowest 2030 (Mt)","Original 2030 target met?","Current targets: NPV (EUR m)","Current targets: capex (EUR m)",""])
for x in S_: nm_.append([x["case"],x["min_2030"],"Yes" if x["orig_met"] else "No",x["cur_npv"],x["cur_capex"]])
nm_.append([]); header(nm_,nm_.max_row+1,["Option","Max cut (Mt/yr)","Capex","Opex (EUR/t)","Online from","Basis for size and timing"])
for row in [["Renewable electricity (PPAs, GOs)",0.41,"none",8,2026,"Size: Neste's remaining market-based Scope 2 in 2025 (AR2025)"],
 ["Energy efficiency programme",0.20,"EUR 300 m per Mt/yr",-10,2026,"Author's estimate"],
 ["Electrolytic H2, 120 MW",0.15,"EUR 250 m",150,2028,"120 MW = project Neste withdrew from in Oct 2024; capex ~EUR 2,100/kW vs IEA GHR 2024 ~USD 2,000-2,450/kW (via Argus); 8.3 kg CO2/kg H2 derived from Roussanaly et al. 2020"],
 ["Electrolytic H2, 300 MW",0.35,"EUR 550 m",140,2030,"Capex ~EUR 1,830/kW, same IEA benchmark; size and timing author's estimate"],
 ["Electrified process heat",0.40,"EUR 900 m per Mt/yr",60,2028,"Author's estimate; DEA electric steam boiler 0.11 MEUR/MW (~EUR 75 m per Mt/yr) excludes high-temperature heaters and grid connection; tested as a sensitivity"],
 ["CCS on hydrogen units",0.36,"EUR 300 m",70,2031,"0.36 Mt/yr = capture size of Neste's SHARC plan; 2031 = 2026 decision + about 5 years (IEA 2024); EUR 155/t levelised vs ~EUR 130-150/t full chain from Roussanaly et al. 2020 and SINTEF CO2LOS IV"],
 ["Porvoo crude-to-renewables conversion",1.20,"EUR 2,500 m",0,2033,"EUR 2.5 bn = Neste's own estimate (20 Dec 2023); abatement and timing author's estimate"]]: nm_.append(row)
nm_.append(["Operating costs, efficiency and renewable electricity costs, the ETS price path (below BNEF's up to EUR 185/t in 2035), the EUR 150 m/yr budget and Rotterdam +0.25 Mt/yr are the author's estimates."])
nm_.append([]); nm_.append(["Illustrative screening model by the author, not a forecast of Neste's options; see report chapter 4 and model/neste_pathway code."])
widths(nm_,[48,14,22,22,22,14])

# 6d e-methanol LCA (inputs and live formulas)
L_=json.load(open('../lca/lca_results.json'))
la=wb.create_sheet("LCA_eMethanol")
header(la,1,["Input","Value","Unit","Source"])
inp=[("Lower heating value of methanol",19.9,"MJ/kg","Standard value"),
("Hydrogen per kg methanol (stoichiometric)",round(6.048/32.04,4),"kg H2/kg","Reaction balance"),
("CO2 per kg methanol (stoichiometric)",round(44.01/32.04,4),"kg CO2/kg","Reaction balance"),
("Utilisation in synthesis loop",0.97,"fraction","Author's assumption"),
("Electrolyser system energy use",52,"kWh/kg H2","IEA (2024); Danish Energy Agency (2024)"),
("Synthesis, compression, distillation",1.1,"kWh/kg MeOH","Dahiru et al. (2025)"),
("CO2 capture and compression",0.15,"kWh/kg CO2","Danish Energy Agency (2024)"),
("Plant, water, catalysts, distribution",3,"g CO2e/MJ","Author's assumption"),
("Onshore wind electricity",11,"g CO2e/kWh","IPCC AR5 WGIII Annex III (2014), median"),
("Finnish grid 2025, annual mean",round(L_["grid_mean"],1),"g CO2e/kWh","Energy-Charts, 35,040 values of 15 minutes"),
("Finnish grid 2025, cleanest 40% of intervals",round(L_["flex"]["0.4"],1),"g CO2e/kWh","Energy-Charts, author's calculation"),
("Fossil diesel comparator",94,"g CO2e/MJ","RED II Annex V"),
("HVO, waste cooking oil, default value",16,"g CO2e/MJ","RED II Annex V"),
("RFNBO threshold (70% saving)","=0.3*B13","g CO2e/MJ","RED III; Delegated Regulation (EU) 2023/1185")]
for r in inp: la.append(list(r))
la.append([]); header(la,17,["Result","Value","Unit","Formula"])
res=[("Electricity per kg methanol","=B3/B5*B6+B7+B4/B5*B8","kWh/kg","H2/util x SEC + synthesis + CO2/util x capture"),
("Electricity per MJ methanol","=B18/B2","kWh/MJ","per kg / LHV"),
("e-methanol, wind PPA","=B19*B10+B9","g CO2e/MJ","kWh/MJ x intensity + other"),
("e-methanol, Finnish grid, baseload","=B19*B11+B9","g CO2e/MJ",""),
("e-methanol, Finnish grid, flexible (40%)","=B19*B12+B9","g CO2e/MJ",""),
("e-methanol, wind PPA, fossil CO2 source","=B20+B4/B2*1000","g CO2e/MJ","adds fossil CO2 released at combustion"),
("Break-even with HVO default","=(B14-B9)/B19","g CO2e/kWh",""),
("Break-even with RFNBO threshold","=(B15-B9)/B19","g CO2e/kWh",""),
("Break-even with fossil diesel","=(B13-B9)/B19","g CO2e/kWh",""),
("e-methanol, grid with renewable PPAs, regulatory accounting","=B9","g CO2e/MJ","Electricity counted as zero under DA (EU) 2023/1184 Art. 4(2) and 2023/1185 (Finland below 18 g CO2eq/MJ); indicative"),
("Hydrogen leakage at 3% (GWP100 11.6, Sand et al. 2023)","=B3/B5/B2*0.03*11.6*1000","g CO2e/MJ","added to any case; 1% gives a third of this")]
for r in res: la.append(list(r))
la.append([]); la.append(["Change the values in column B (rows 2 to 15) to test other assumptions. See report chapter 5 and lca/lca.py for the hourly and Monte Carlo analysis."])
for row in la.iter_rows(min_row=2,max_row=28):
    for x in row[:4]: x.border=B
for r in range(18,29): la.cell(row=r,column=2).number_format="0.00"
widths(la,[46,12,14,52])

# 7 Levers & gaps
lg=wb.create_sheet("Levers_Gaps")
header(lg,1,["Company","Key decarbonisation levers","Areas where more information is needed"])
for c in COMPANIES:
    lg.append([c["name"],"\n".join("- "+x for x in c["levers"]),"\n".join("- "+x for x in c["gaps"])])
for row in lg.iter_rows(min_row=2):
    for x in row: x.alignment=wrap
widths(lg,[12,70,80])

# 8 Sources
so=wb.create_sheet("Sources")
header(so,1,["Company","Source"])
for k,v in SOURCES.items():
    k=k.replace("Orsted","Ørsted")
    for u in v: so.append([k,u])
EXTRA=[("Methods","WRI and WBCSD (2004, 2011). GHG Protocol Corporate Standard and Scope 3 Standard"),
("Methods","European Commission (2023). Delegated Regulation (EU) 2023/2772, ESRS E1 Climate change"),
("Methods","Science Based Targets initiative. Near-term criteria v5.2, Net-Zero Standard v1.2, oil and gas policy: https://sciencebasedtargets.org/sectors/oil-and-gas"),
("Targets","Neste (2025). Neste revises some of its climate targets, press release, 15 December 2025: https://www.neste.com/news/neste-revises-some-of-its-climate-targets"),
("Targets","Neste (2024). Withdrawal from the 120 MW electrolyser at Porvoo, press release, 24 October 2024"),
("Targets","Equinor (2025, 2026). Capital Markets Update 2025 and Capital Markets Day 2026: https://www.equinor.com/news/20260616-equinor-capital-markets-day-2026"),
("Targets","Ørsted (2025). SBTi approves Ørsted's strengthened pathway to net-zero in 2040: https://orsted.com/en/media/news/2025/01/sbti-approves-orsteds-strengthened-pathway-to-net--14241124"),
("Targets","Vattenfall (2026). Q4 report 2025 and Our targets page: https://group.vattenfall.com/about-us/strategy/our-targets/"),
("Scope 2","Association of Issuing Bodies (2025). European Residual Mixes 2024: https://www.aib-net.org"),
("LCA","European Parliament and Council (2018). Directive (EU) 2018/2001 (RED II), Annex V; Directive (EU) 2023/2413 (RED III)"),
("LCA","European Commission (2023). Delegated Regulations (EU) 2023/1184 and 2023/1185 on RFNBOs"),
("LCA","Schlömer et al. (2014). IPCC AR5 WGIII Annex III, life cycle emissions of wind power (median 11 g CO2e/kWh)"),
("LCA","Fraunhofer ISE (2026). Energy-Charts, CO2-equivalent intensity of electricity, Finland, 2025, 15-minute values: https://www.energy-charts.info"),
("LCA","IEA (2024). Global Hydrogen Review 2024; Danish Energy Agency (2024). Technology Data catalogues"),
("LCA","Matzen and Demirel (2016), J. Clean. Prod. 139, 1068-1077: https://doi.org/10.1016/j.jclepro.2016.08.163"),
("LCA","Dahiru et al. (2025), Sustainable Energy & Fuels: https://doi.org/10.1039/d5se00663e"),
("LCA","Bos, Kersten and Brilman (2020), Applied Energy 264, 114672: https://doi.org/10.1016/j.apenergy.2020.114672"),
("Model","Bynum et al. (2021). Pyomo, 3rd edition; Huangfu and Hall (2018). HiGHS solver"),
("Methods","European Commission (2026). Delegated Regulation (EU) 2026/1563, revised ESRS (applies from FY2027)"),
("Equinor","Equinor (2026). Annual Report 2025, E1-6 table p113: https://cdn.sanity.io/files/h61q9gi9/global/9b3eac2a01f1ce70efa5c751106472c1a59a0ee3.pdf"),
("LCA","Fortum (2024). What makes renewable hydrogen renewable? (Finland meets the 18 g CO2eq/MJ grid condition): https://www.fortum.com/en/media/2024/10/what-makes-renewable-hydrogen-renewable"),
("LCA","Sand et al. (2023). A multi-model assessment of the Global Warming Potential of hydrogen. Commun. Earth Environ. 4, 203: https://doi.org/10.1038/s43247-023-00857-8"),
("LCA","Electricity Maps (2026). Finland, yearly carbon intensity 2025: https://app.electricitymaps.com/zone/FI"),
("Related","TPI Centre; Climate Action 100+; NewClimate Institute CCRM 2025; Straub et al. (2025); Nordea Crossing 1.5°C (Oct 2026); Deloitte Finland CSRD benchmark 2026")]
for k,u in EXTRA: so.append([k,u])
so.append([]); so.append(["Accessed","December 2026"])
widths(so,[12,120])
# 9 Reporting basis
rb=wb.create_sheet("Reporting_Basis")
header(rb,1,["Company","GWP basis","Page","Scope 1 in EU ETS 2025 (%)","Page","Scope 3 data quality","Base year and restatements"]+[f"S3 cat {i}" for i in range(1,16)])
LBL={"R":"Reported","X":"Excluded as not relevant or immaterial","":"Not reported, data or assessment pending"}
for c in COMPANIES:
    m=c["meta"]; rb.append([c["name"],m["gwp"],m["gwp_p"],m["ets"],m["ets_p"],m["prim"],m["rebase"]]+[LBL[m["s3"][i]] for i in range(1,16)])
for row in rb.iter_rows(min_row=2):
    for x in row: x.alignment=wrap
widths(rb,[12,22,8,12,14,40,48]+[11]*15)
rb.freeze_panes="B2"
# 10 Provenance log
import json as _j
pv=wb.create_sheet("Provenance")
pv.append(["Provenance log: every number in the report, Excel model, slides and summary charts, with its source page (PDF page numbers of the 2025 reports), or marked as the author's calculation, assumption or judgement."])
pv["A1"].font=H
header(pv,2,["Where used","Item","Value","Source","Page","Status"])
for r in _j.load(open('../provenance.json')):
    pv.append([r["where"],r["item"],r["value"],r["source"],r["page"],r["status"]])
for row in pv.iter_rows(min_row=3):
    for x in row: x.alignment=wrap
widths(pv,[20,60,14,46,10,30]); pv.freeze_panes="A3"; pv.auto_filter.ref=f"A2:F{pv.max_row}"
from copy import copy
for _ws in wb.worksheets:
    for _row in _ws.iter_rows():
        for _c in _row:
            _f=copy(_c.font); _f.name="Times New Roman"; _f.color="FF000000"; _c.font=_f
for _ws in wb.worksheets:
    for _row in _ws.iter_rows():
        for _c in _row:
            if _c.value=="Orsted": _c.value="Ørsted"
PAL=["9FB3C8","1B365D","5B7FA6"]
def colour(chart,cols):
    for s,cl in zip(chart.series,cols):
        s.graphicalProperties.solidFill=cl; s.graphicalProperties.line.solidFill=cl
colour(ch,["9FB3C8","1B365D"]); colour(ch2,["1B365D"]); colour(ch3,["1B365D","5B7FA6","9FB3C8"])

# chemical formulas as subscripts in text cells
import re as _re
from openpyxl.cell.rich_text import CellRichText, TextBlock
from openpyxl.cell.text import InlineFont
_CHEM=_re.compile(r"(CO2|CH4|N2O|H2O|SF6|NF3|(?<![A-Za-z0-9])H2(?![0-9]))")
def _rich(v,f):
    base=dict(rFont=f.name,sz=f.sz,b=f.b,i=f.i,color="FF000000")
    parts=[];i=0
    for m in _CHEM.finditer(v):
        if m.start()>i: parts.append(TextBlock(InlineFont(**base),v[i:m.start()]))
        for p in _re.split(r"(\d+)",m.group(0)):
            if p: parts.append(TextBlock(InlineFont(**base,vertAlign="subscript") if p.isdigit() else InlineFont(**base),p))
        i=m.end()
    if i<len(v): parts.append(TextBlock(InlineFont(**base),v[i:]))
    return CellRichText(parts)
for _ws in wb.worksheets:
    if _ws.title=="Sources": continue
    for _row in _ws.iter_rows():
        for _c in _row:
            if isinstance(_c.value,str) and not _c.value.startswith("=") and _CHEM.search(_c.value):
                _c.value=_rich(_c.value,_c.font)

from openpyxl.chart.text import RichText
from openpyxl.drawing.text import Paragraph as DP, ParagraphProperties, CharacterProperties, Font as DF
def tnr(chart):
    cp=CharacterProperties(latin=DF(typeface="Times New Roman"),sz=900,solidFill="000000")
    chart.txPr=RichText(p=[DP(pPr=ParagraphProperties(defRPr=cp),endParaRPr=cp)])
    chart.style=1
    if chart.title is not None:
        from openpyxl.chart.title import Title
        from openpyxl.chart.text import Text
        from openpyxl.drawing.text import RegularTextRun
        t=TITLES.get(id(chart))
        if t:
            cpb=CharacterProperties(latin=DF(typeface="Times New Roman"),sz=1100,b=True,solidFill="000000")
            chart.title=Title(tx=Text(rich=RichText(p=[DP(pPr=ParagraphProperties(defRPr=cpb),r=[RegularTextRun(rPr=cpb,t=t)])])),overlay=False)
TITLES={id(ch):"Scope 1+2 emissions, 2024 vs 2025 (Mt CO₂e)",id(ch2):"Change in total emissions, 2024 to 2025 (%)",id(ch3):"Scope mix 2025 (share of total)"}
ch2.x_axis.tickLblPos="low"
for _c in (ch,ch2,ch3): tnr(_c)
# light grid only
for _c in (ch,ch2,ch3):
    try:
        _c.y_axis.majorGridlines.spPr=None
    except Exception: pass
wb.save(OUT); print(OUT)
