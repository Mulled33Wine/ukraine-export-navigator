"""Незалежний перерахунок вибірки: читає сирі файли BACI, а не d/*.js. Вхід: check_in.json зі сторінки."""
import json,csv,statistics as st
Y=range(2019,2025);B={y:json.load(open(f"cache/baci_{y}.json"))["T"] for y in Y}
code={};[code.setdefault({"490":"TW"}.get(r["country_code"],r["country_iso2"]),[]).append(r["country_code"]) for r in csv.DictReader(open("cache/baci_cc.csv",encoding="utf8"))]
G=json.loads(open("../products.js",encoding="utf8").read()[13:-1]);EU=set("AT BE BG HR CY CZ DK EE FI FR DE GR HU IE IT LV LT LU MT NL PL PT RO SK SI ES SE".split());bad=0;N=0
RF=dict(FI=1.9,EE=1.6,LV=1.5,SE=1.6,NO=1.5,GB=1.3,IE=1.4,GE=2,AM=2,AZ=2.2,KZ=2.2,UZ=2.2,TM=2.2,KG=2.2,TJ=2.2)
CIF=set(G["cif"])
for x in json.load(open("check_in.json")):
    p,i=x["p"],x["i"];s=[next((B[y][p+c] for c in code[i] if p+c in B[y]),None) for y in Y]
    if p in CIF: continue
    raw=st.median([a[1]/a[2] for a in s if a and a[2]>0][-3:]);up=[a[4]/a[5] for a in s if a and a[5]>=5][-3:];up=st.median(up) if up else None
    err=[]
    ok=lambda n,a,b:err.append((n,a,b)) if abs(a-b)>2e-3*max(abs(a),abs(b),1e-9) else None
    ok("raw",raw,x["raw"]);ok("imp",round(s[5][0]) if s[5] else 0,x["v24"])
    if (up is None)!=(x["uap"] is None): err.append(("uap",up,x["uap"]))
    elif up: ok("uap",up,x["uap"])
    k=G["m"][i]["k"] or 8000
    if x["mode"]=="road": D=k*RF.get(i,1.3);c=(750+3.9*D)/2
    elif x["mode"]=="box": D=max(2500,1.6*k);c=(6300+.5*D)/2
    if x["mode"]!="bulk": ok("ship",c*(1.35 if x["cold"] else 1)/x["load"]/1000,x["log"])
    else: D=max(2500,1.6*k);ok("ship",(125+.0085*D)/2/1000,x["log"])
    own=up is not None;P=x["price"];buyer=(P+(x["log"] if own else .08*P))*(1+min(x["t0"],x["t"])/100);con=buyer/(1+x["t"]/100)
    f=G["mep"].get(p);f=f[0 if x["mode"]=="road" else 1] if f else 0;con=max(con,f)
    xd=G["xd"].get(p,[0,0]);xd=xd[1] if i in EU or i=="GB" else xd[0]
    ok("unit",con-x["log"]-max(0,con-x["log"])*xd/100-x["cost"],x["unit"]);N+=1
    if err: bad+=1;print(p,i,err[:4])
print("перевірено",N,"розбіжностей",bad)
