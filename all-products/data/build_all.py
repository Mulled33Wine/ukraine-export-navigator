"""BACI + WITS + правила -> all-products/products.js, meta.js, d/<група>.js"""
import json,glob,os,re,collections,statistics as st,math,sys
D=os.path.dirname(os.path.abspath(__file__));os.chdir(D);sys.path.insert(0,D);O=os.path.join(D,"..","..","data");OUT=os.path.join(D,"..")
from rules import *
src=open("build2.py",encoding="utf8").read();src=src[:src.index('out={"m":{}')]
g={"__file__":os.path.join(os.path.abspath(O),"build2.py"),"__name__":"x"};exec(compile(src,"b2","exec"),g)
V,RED,CV,MTL,km,geo,wn,EU,wb=(g[k] for k in "V RED CV MTL km geo wn EU wb".split())
L=json.load(open("L.json"));N=json.load(open("names.json",encoding="utf8"));LS=set(L)
cc={};three={}
import csv
for r in csv.DictReader(open("cache/baci_cc.csv",encoding="utf8")):
    i=r["country_iso2"];i={"490":"TW"}.get(r["country_code"],i)
    if i and i!="N/A": cc[r["country_code"]]=i;three[i]=r["country_iso3"]
three["TW"]="TWN"
Y=range(2019,2025);B={y:json.load(open(f"cache/baci_{y}.json")) for y in Y}
X=collections.defaultdict(dict)
for f in glob.glob("cache/ua_*"):
    for x in json.load(open(f)): X[x["cmdCode"]][x["period"]]=x["primaryValue"]
# мита: зважено за українським експортом HS6
W=collections.defaultdict(float)
for y in(2022,2023,2024):
    for k,v in B[y]["H"].items(): W[k[:6]]+=v[0]
T={};iso_n={v:k for k,v in wn.items()}
ld=lambda f:json.loads(open(f,encoding="utf8").read().replace(":[,",":[null,"))
for f in glob.glob("cache/t/*.json"):
    part,rep,y=os.path.basename(f)[:-5].split("_");d=ld(f);S0=d["structure"];P=S0["dimensions"]["series"][3]["values"];at=S0["attributes"]["observation"];h=collections.defaultdict(list)
    for k,o in d["dataSets"][0]["series"].items():
        b=o["observations"]["0"];c=P[int(k.split(":")[2])]["id"]
        if c[:4] in LS: h[c[:4]].append((c,None if b[0] is None else float(b[0]),int(at[9]["values"][b[10]]["id"] or 0) if b[10] is not None else 0))
    for c,l in h.items():
        known=[(W.get(a,0),v) for a,v,n in l if v is not None and not(n and v==0)];hid=len(known)<len(l) or any(n for _,_,n in l)
        if not known: T[(part,rep,c)]=(None,None,None,int(y),1);continue
        w=sum(x for x,_ in known);avg=sum(x*v for x,v in known)/w if w else sum(v for _,v in known)/len(known);vs=[v for _,v in known]
        T[(part,rep,c)]=(round(avg,1),round(min(vs),1),round(max(vs),1),int(y),int(hid))
got={k[1] for k in T if k[0]=="000"}
R3=lambda i3,k:None if wb.get(k,{}).get(i3) is None else round(wb[k][i3],2)
M={}
def meta(i):
    i3=three[i];q=geo.get(i3);M[i]={"k":round(km(float(q["latitude"]),float(q["longitude"]))) if q and q["latitude"] else None,"r":q["region"]["id"] if q else None,"rl":R3(i3,"GOV_WGI_RL.EST"),"lpi":R3(i3,"LP.LPI.OVRL.XQ"),"vat":list(V[i]) if V.get(i) else None,"red":RED.get(i),"cv":"".join(z for z,s in(("C",CV["cmr"]),("T",CV["tir"]),("A",CV["atp"]),("M",MTL)) if i in s)}
E=collections.defaultdict(dict);ser=collections.defaultdict(lambda:[None]*6)
for n,y in enumerate(Y):
    for k,v in B[y]["T"].items():
        if k[:4] in LS: ser[k][n]=v
med=lambda l:st.median(l) if l else None
sg=lambda x:None if x is None else float(f"{x:.4g}")
pairs=dutyp=0
for k,s in ser.items():
    c,j=k[:4],k[4:];i=cc.get(j)
    if not i or i in("UA","RU","BY") or not any(x and x[0]>=50 for x in s[3:]): continue
    if i not in M: meta(i)
    uv=[x[1]/x[2] for x in s if x and x[2]>0][-3:];up=[x[4]/x[5] for x in s if x and x[5]>=5][-3:]
    rep="918" if i in EU else iso_n.get(three[i]);t=T.get(("000",rep,c));p=T.get(("804",rep,c));last=s[5] or [0]*6
    e=[[round(x[0]) if x else 0 for x in s],sg(med(uv)),round(last[2]),[round(x[3]) if x else 0 for x in s[3:]],sg(med(up)),list(t) if t else 0,[p[0],p[4]] if p and p[0] is not None else 0]
    q=B[2024]["C"].get(k)
    if q and last[0]>=500: e+=[q[0],[[cc.get(str(a),"?"),round(v/last[0]*1000),sg(u)] for a,v,u in q[1][:5]]]
    E[c][i]=e;pairs+=1;dutyp+=bool(t)
for i,(k,r) in {'TW':(8000,'EAS'),'PS':(2050,'MEA'),'GI':(3050,'ECS')}.items():
    if i in M and not M[i]['k']: M[i]['k']=k;M[i]['r']=M[i]['r'] or r
# групи HS 2022, яких немає в BACI за HS 2017: імпорт країн з UN Comtrade (CIF, тобто вже з доставкою)
H22="2404 8485 8524 8549 8806 8807".split();P22={}
for c in H22:
    s={}
    for n,y in enumerate((2022,2023,2024)):
        for p,o in((0,0),(804,3)):
            for rc,v,w,_,cl in json.load(open(f"cache/h22/{y}_{c}_{p}.json")):
                i=cc.get(str(rc))
                if cl=="H6" and i and i not in("UA","RU","BY"): s.setdefault(i,[[0,0,0,0,0,0] for _ in range(3)])[n][o:o+3]=[v/1e3,v/1e3 if w else 0,(w or 0)/1e3]
    uv0=[0,0]
    for i,t3 in s.items():
        for x in t3[1:]:
            if x[5]>0: uv0[0]+=x[4];uv0[1]+=x[5]
        if not any(x[0]>=50 for x in t3): continue
        if i not in M: meta(i)
        rep="918" if i in EU else iso_n.get(three[i]);t=T.get(("000",rep,c))
        E[c][i]=[[0,0,0]+[round(x[0]) for x in t3],sg(med([x[1]/x[2] for x in t3 if x[2]>0])),round(t3[2][2]),[round(x[3]) for x in t3],sg(med([x[4]/x[5] for x in t3 if x[5]>=5])),list(t) if t else 0,0]
        pairs+=1;dutyp+=bool(t)
    P22[c]=sg(uv0[0]/uv0[1]) if uv0[1]>=5 else None
os.makedirs(OUT+"/d",exist_ok=True)
for ch in sorted({c[:2] for c in L}):
    open(f"{OUT}/d/{ch}.js","w",encoding="utf8").write(f'UEN_D("{ch}",'+json.dumps({c:E[c] for c in L if c[:2]==ch},separators=(",",":"))+");")
PL=[];cnt=collections.Counter()
for c in L:
    r,s=ua(c);cnt[s]+=1
    PL.append([c,N[c],[round(X[c].get(y,0)/1e3) for y in("2022","2023","2024")],s,r])
uvx=collections.defaultdict(lambda:[0,0])
for y in(2023,2024):
    for k,x in B[y]["T"].items():
        if k[:4] in LS: uvx[k[:4]][0]+=x[4];uvx[k[:4]][1]+=x[5]
for p in PL: a,b=uvx[p[0]];p.append(sg(a/b) if b else P22.get(p[0]));p.append([[k,round(X[k]["2024"]/1e3)] for k in sorted((k for k in X if len(k)==6 and k[:4]==p[0] and X[k].get("2024")),key=lambda k:-X[k]["2024"])[:6]])
rl={c:{"e":eu(c),"d":dest(c)} for c in L}
adm=collections.Counter()
for c in L:
    for i in E[c]:
        ks=[x[0] for x in (rl[c]["e"] if i in EU else [])+rl[c]["d"].get(i,[])]
        adm[next((k for k in("ban","no","dbt","part","crt","ok") if k in ks),"nv")]+=1
ne=[(c,i) for c in L for i in E[c] if i not in EU];kd=lambda c,i:{x[0] for x in rl[c]["d"].get(i,[])}
more={"admx":sum(1 for c,i in ne if kd(c,i)&{"ban","no","dbt","part","ok"}),"cert":sum(1 for c,i in ne if any("dpss" in x[2] for x in rl[c]["d"].get(i,[]))),"gb":sum(1 for c,i in ne if i=="GB"),"qx":sum(1 for c,i in ne if "quota" in kd(c,i)),"ch":sum(1 for c,i in ne if i=="CH" and ind(c)),"usx":sum(1 for c,i in ne if i=="US" and c in USX),"ov":sum(1 for c,i in ne if c in OV.get(i,{})),"cif":len(H22)}
cov={"hs":len(L),"min":10000,"out":sum(1 for c in X if len(c)==4 and c not in LS),"outv":round(sum(X[c].get("2024",0) for c in X if len(c)==4 and c not in LS and c!="9999")/1e3),"tot":round(sum(X[c].get("2024",0) for c in X if len(c)==4)/1e6),"st":dict(cnt),"pairs":pairs,"duty":dutyp,"dutye":sum(1 for c in L for i in E[c] if i in EU or i=="GB" or E[c][i][5] or E[c][i][6] or c in OV.get(i,{}) or(i=="CH" and ind(c))),"quota":sum(1 for c in L for i in E[c] if i in EU),"adm":dict(adm),"cty":len(M),"rep":len(got),"none":sum(1 for c in L if not any(v[1] for v in E[c].values()))}
cov|=more;json.dump(cov,open("cov.json","w"))
open(OUT+"/products.js","w",encoding="utf8").write("window.UEN_P="+json.dumps({"p":PL,"m":M,"s":SRC,"r":rl,"mep":{k:list(v) for k,v in MEP.items()},"xd":XD,"ov":OV,"usx":{c:v[:2]+v[4:] for c,v in USX.items() if c in LS},"cif":H22,"out":{c:OUTX.get(c,0) for c in X if len(c)==4 and c not in LS and c!="9999"}|OUTX,"main":sorted(MAIN),"steel":sorted(S),"cov":cov},ensure_ascii=False,separators=(",",":"))+";")
sz=[os.path.getsize(f) for f in glob.glob(OUT+"/d/*.js")];print(cov,"files",len(sz),"MB",round(sum(sz)/1e6,1),"max",max(sz)//1024,"KB; products",os.path.getsize(OUT+"/products.js")//1024,"KB")
print("без ПДВ",sum(1 for i in M if not M[i]["vat"]),"без км",[i for i in M if not M[i]["k"]])
for c,i in(("1512","IN"),("0409","DE"),("1005","EG"),("7208","PL"),("9403","US")): print(c,i,E[c].get(i))
