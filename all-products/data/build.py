"""Кеш -> data/dataset.json: компактний набір для сторінки."""
import json,glob,os,sys,collections
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
from fetch import PRODUCTS,MARKETS
T=collections.defaultdict(dict);P=collections.defaultdict(dict);refs=[];wbd={}
for f in glob.glob(os.path.join(D,"cache","*.json")):
    d=json.load(open(f,encoding="utf8"))
    if isinstance(d,list):
        if len(d)>1 and d[1]: wbd[d[1][0]["indicator"]["id"]]={x["countryiso3code"]:(round(x["value"],2),x["date"]) for x in d[1] if x["value"] is not None}
        else: print("WB?",d)
        continue
    if "results" in d: refs.append(d["results"]); continue
    r=d.get("data") or []
    trunc=len(r)>=500
    tr={x["partnerCode"] for x in r}<={0,804}
    for x in r:
        k=(x["cmdCode"],x["reporterCode"]); v=(x["primaryValue"] or 0,x["netWgt"] or 0)
        if tr: T[k][(int(x["period"]),x["partnerCode"])]=v
        elif not trunc: P[k][x["partnerCode"]]=v
iso={}
for r in refs:
    for x in r:
        c=x.get("PartnerCode",x.get("reporterCode")); i=x.get("PartnerCodeIsoAlpha2") or x.get("reporterCodeIsoAlpha2")
        i3=x.get("PartnerCodeIsoAlpha3") or x.get("reporterCodeIsoAlpha3")
        if c is not None: iso[int(c)]=(i,i3)
print("refs",[len(r) for r in refs],"wb",{k:len(v) for k,v in wbd.items()})
out={"m":{},"d":{}}
for m in MARKETS:
    i,i3=iso.get(m,(None,None))
    out["m"][m]={"i":i,"wb":{k:v.get(i3) for k,v in wbd.items()}}
for (c,m),v in T.items():
    s=[[round(v.get((y,p),(0,0))[j]) for y in range(2020,2026)] for p in(0,804) for j in(0,1)]
    e={"v":s[0],"w":s[1],"uv":s[2],"uw":s[3]}
    q=P.get((c,m))
    if q:
        tot=q.get(0,(0,0))[0]; l=sorted(((k,x) for k,x in q.items() if k),key=lambda a:-a[1][0])
        if tot: e["c"]=[[iso.get(k,(str(k),))[0],round(x[0]),round(x[1])] for k,x in l[:7]]; e["h"]=round(sum((x[0]/tot)**2 for _,x in l),3); e["ct"]=round(tot); e["sum"]=round(sum(x[0] for _,x in l)/tot,2)
    out["d"].setdefault(c,{})[m]=e
json.dump(out,open(os.path.join(D,"dataset.json"),"w"),separators=(",",":"))
print("size",os.path.getsize(os.path.join(D,"dataset.json")))
import statistics as st
for c in PRODUCTS:
    d=out["d"][c]; pr=[]
    for m,e in d.items():
        y=[k for k in range(6) if e["v"][k]>0 and e["w"][k]>0]
        if y: pr.append((round(e["v"][y[-1]]/e["w"][y[-1]],2),out["m"][m]["i"]))
        bad=[2020+k for k in range(6) if e["v"][k]==0]; nw=[2020+k for k in range(6) if e["v"][k]>0 and e["w"][k]==0]
        if bad or nw: print("  gap",c,out["m"][m]["i"],"noval",bad,"noweight",nw)
    pr.sort(); med=st.median(p for p,_ in pr)
    print(c,len(d),"comp",sum("c" in e for e in d.values()),"med",med,"lo",pr[:3],"hi",pr[-3:])
print(sorted({(e["sum"]) for d in out["d"].values() for e in d.values() if "sum" in e})[:5])
print({m["i"]:m["wb"] for m in list(out["m"].values())[:3]})
open(os.path.join(D,"..","data.js"),"w").write("window.EXPORT_DATA="+json.dumps(out,separators=(",",":"))+";")
