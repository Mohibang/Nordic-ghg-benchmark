import sys,json; sys.path.insert(0,'.')
import neste_pathway as N
A={k:v for k,v in N.ASSUMPTIONS.items() if not k.startswith("Renewable electricity")}
out={}
for t in ("current","original"):
    r=N.solve(t,None,A); out[t]={"emissions":{y:r["emissions"][y] for y in (2030,2035,2040)},"shortfall":r["shortfall"],"capex":round(sum(r["capex"].values())),"npv":r["npv_cost_eur_m"],"online":r["online"]}
    print(t,out[t])
base=N.solve("current",None)
out["base_RE_2030"]=base["abatement"]["Renewable electricity (PPAs, GOs)"][2030]
out["base_total_abate_2030"]=round(N.E2025+N.GROWTH[2030]-base["emissions"][2030],3)
print(out["base_RE_2030"],out["base_total_abate_2030"])
json.dump(out,open('go_sensitivity.json','w'),indent=1,default=str)
