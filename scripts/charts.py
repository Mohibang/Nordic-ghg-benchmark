import sys; sys.path.insert(0,".")
from data import COMPANIES,total
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
O='../charts/'
C1,C2,C3,GR="#1B365D","#9FB3C8","#A6A6A6","#7F7F7F"
C2b="#5B7FA6"
plt.rcParams.update({"axes.edgecolor":"#7F7F7F","axes.labelcolor":"#333333","xtick.color":"#333333","ytick.color":"#333333","font.family":"Liberation Serif","font.size":9,"axes.spines.top":False,"axes.spines.right":False})
names=[c["name"].replace("Orsted","Ørsted") for c in COMPANIES]
def save(f,n): f.tight_layout(); f.savefig(O+n,dpi=200); plt.close(f)
# 1 S1+2
f,ax=plt.subplots(figsize=(6.6,3.0)); import numpy as np; x=np.arange(len(names)); w=.38
a=[c["years"][2024]["s1"]+c["years"][2024]["s2m"] for c in COMPANIES]; b=[c["years"][2025]["s1"]+c["years"][2025]["s2m"] for c in COMPANIES]
ax.bar(x-w/2,a,w,color=C2,label="2024"); ax.bar(x+w/2,b,w,color=C1,label="2025")
for i,(p,q) in enumerate(zip(a,b)): ax.text(i,max(p,q)+.25,(lambda d:"0%" if abs(d)<0.5 else f"{d:+.0f}%")((q/p-1)*100),ha="center",fontsize=7.5)
ax.set_xticks(x,names,fontsize=8); ax.set_ylim(0,12.5); ax.set_ylabel("Mt CO₂e"); ax.set_title("Scope 1 + 2 (market-based), 2024 vs 2025",loc="left",fontweight="bold"); ax.legend(frameon=False)
save(f,"s12.png")
# 2 total change
f,ax=plt.subplots(figsize=(6.4,3.0)); ch=[(total(c["years"][2025])/total(c["years"][2024])-1)*100 for c in COMPANIES]
ax.barh(names,ch,color=[C1 if v<0 else C3 for v in ch]); ax.axvline(0,color=GR,lw=.8)
for i,v in enumerate(ch): ax.text(v+(0.3 if v>=0 else -0.3),i,f"{v:+.1f}%",va="center",ha="left" if v>=0 else "right",fontsize=8)
ax.set_xlim(-16,16); ax.invert_yaxis(); ax.set_title("Change in total Scope 1-3 emissions, 2024 to 2025",loc="left",fontweight="bold"); ax.set_xlabel("%")
save(f,"total_change.png")
# 3 mix
f,ax=plt.subplots(figsize=(6.4,3.2)); left=np.zeros(len(names))
for k,col,lab in (("s1",C1,"Scope 1"),("s2m",C2b,"Scope 2"),("s3",C2,"Scope 3")):
    v=np.array([c["years"][2025][k]/total(c["years"][2025])*100 for c in COMPANIES]); ax.barh(names,v,left=left,color=col,label=lab); left+=v
for i,c in enumerate(COMPANIES): ax.text(101,i,f"{total(c['years'][2025]):.1f} Mt",va="center",fontsize=8)
ax.set_xlim(0,115); ax.invert_yaxis(); ax.legend(ncol=3,frameon=False,loc="lower center",bbox_to_anchor=(.45,-.30)); ax.set_title("Scope mix 2025 (% of total) and total emissions",loc="left",fontweight="bold")
save(f,"mix.png")
# 4 target progress
prog=[("Neste",12,24,"vs 2019, target 2030"),("Fortum",18,85,"per MWh vs 2023, target 2030"),("Vattenfall",70,77,"g/kWh vs 2017, target 2030"),
      ("Ørsted",97,96,"g/kWh vs 2018, target 2030"),("Equinor",34,50,"operated vs 2015, target 2030"),("UPM",58,65,"fossil CO₂ vs 2015, target 2030"),
      ("Stora Enso",61,50,"vs 2019, target 2030"),("SSAB",5,48,"S1-3 core vs 2018, target 2033")]
f,ax=plt.subplots(figsize=(6.4,3.3))
for i,(n,a_,t,lab) in enumerate(prog):
    ax.barh(i,t,color="#E7EBF0"); ax.barh(i,a_,height=.45,color=C1 if a_>=t else C2b); ax.plot([t,t],[i-.4,i+.4],color="black",lw=1.2)
    ax.text(101,i,f"{a_}% of {t}% ({lab})",va="center",fontsize=7)
ax.set_yticks(range(len(prog)),[p[0] for p in prog]); ax.invert_yaxis(); ax.set_xlim(0,185); ax.set_xticks([0,25,50,75,100])
ax.set_title("Scope 1-2 progress: achieved (bar) vs target (line)",loc="left",fontweight="bold"); ax.set_xlabel("% reduction from base year")
save(f,"progress.png")
# 5 biogenic vs fossil S1
bio=[(c["name"].replace("Orsted","Ørsted"),c["years"][2025]["s1"],c["biogenic"]) for c in COMPANIES if c.get("biogenic") and c["biogenic"]>0.1]
bio.sort(key=lambda b:-b[2])
f,ax=plt.subplots(figsize=(6.4,2.6)); y=np.arange(len(bio))
ax.barh(y-.2,[b[1] for b in bio],.38,color=C1,label="Fossil Scope 1 (in totals)"); ax.barh(y+.2,[b[2] for b in bio],.38,color=C2,label="Biogenic CO₂ (reported outside scopes)")
ax.set_yticks(y,[b[0] for b in bio]); ax.invert_yaxis(); ax.set_xlabel("Mt CO₂, 2025"); ax.legend(frameon=False,fontsize=7.5)
ax.set_title("Fossil vs biogenic direct emissions, 2025",loc="left",fontweight="bold"); save(f,"biogenic.png")
# per-company mini chart
for c in COMPANIES:
    ys=[2024,2025]
    f,ax=plt.subplots(figsize=(3.0,2.1)); bot=np.zeros(len(ys))
    for k,col,lab in (("s1",C1,"S1"),("s2m",C2b,"S2"),("s3",C2,"S3")):
        v=np.array([c["years"][y][k] for y in ys]); ax.bar([str(y) for y in ys],v,bottom=bot,color=col,label=lab,width=.55); bot+=v
    for i,t in enumerate(bot): ax.text(i,t*1.01,f"{t:.1f}",ha="center",va="bottom",fontsize=7)
    ax.set_ylabel("Mt CO₂e",fontsize=7); ax.tick_params(labelsize=7); ax.legend(fontsize=6,frameon=False,ncol=3,loc="upper center",bbox_to_anchor=(.5,-.12))
    ax.set_ylim(0,max(bot)*1.15); save(f,f"co_{c['name'].replace(' ','_')}.png")
print("ok")
# 6 Scope 3 category coverage (9 x 15)
from matplotlib.colors import ListedColormap
code={"R":2,"X":1,"":0}
M=np.array([[code[c["meta"]["s3"][i]] for i in range(1,16)] for c in COMPANIES])
f,ax=plt.subplots(figsize=(6.6,3.3))
ax.imshow(M,cmap=ListedColormap(["#FFFFFF","#C8C8C8",C1]),vmin=0,vmax=2,aspect="auto")
ax.set_xticks(range(15),[str(i) for i in range(1,16)],fontsize=8); ax.set_yticks(range(len(names)),names,fontsize=8)
ax.set_xticks(np.arange(-.5,15,1),minor=True); ax.set_yticks(np.arange(-.5,len(names),1),minor=True)
ax.grid(which="minor",color="#7F7F7F",lw=.5); ax.tick_params(which="minor",length=0)
for s in ax.spines.values(): s.set_visible(True)
ax.set_xlabel("Scope 3 category (GHG Protocol)")
from matplotlib.patches import Patch
ax.legend(handles=[Patch(fc=C1,label="Quantified and reported"),Patch(fc="#C8C8C8",ec="#7F7F7F",label="Excluded as not relevant or immaterial"),Patch(fc="white",ec="#7F7F7F",label="Not reported yet, data pending")],
          fontsize=7,frameon=False,ncol=3,loc="upper center",bbox_to_anchor=(.45,-.17))
ax.set_title("Scope 3 categories reported in the 2025 E1-6 disclosures",loc="left",fontweight="bold")
save(f,"s3_coverage.png")
print("ok2")
