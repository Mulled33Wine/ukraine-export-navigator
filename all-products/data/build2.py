"""Кеші -> data.js: усі країни, 12 товарів, мита, ПДВ, право перевезень."""
import json,glob,os,re,html,collections,math,sys
D=os.path.dirname(os.path.abspath(__file__));L=os.path.join(D,"law")
J=lambda p:json.load(open(p,encoding="utf8"))
PR="0409 151219 080232 0811 1806 1905 1902 200979 1101 940360 330499 6109".split()
HS=dict(zip("040900 151219 080232 081190 180690 190531 190219 200979 110100 940360 330499 610910".split(),PR))
# --- країни
T=collections.defaultdict(dict);P=collections.defaultdict(dict);refs=[];wb={}
for f in glob.glob(os.path.join(D,"cache","*.json")):
    d=J(f)
    if isinstance(d,list):
        if len(d)>1 and d[1]: wb[d[1][0]["indicator"]["id"]]={x["countryiso3code"]:x["value"] for x in d[1] if x["value"] is not None}
        continue
    if "results" in d: refs.append(d["results"]);continue
    r=d.get("data") or [];ps={x["partnerCode"] for x in r};tr=ps<={0,804}
    for x in r:
        k=(x["cmdCode"],x["reporterCode"]);v=(x["primaryValue"] or 0,x["netWgt"] or 0)
        if tr: T[k][(int(x["period"]),x["partnerCode"])]=v
        elif len(r)<500: P[k][x["partnerCode"]]=v
iso={};old=set()
for r in refs:
    for x in r:
        c=x.get("PartnerCode",x.get("reporterCode"));i=x.get("PartnerCodeIsoAlpha2") or x.get("reporterCodeIsoAlpha2");i3=x.get("PartnerCodeIsoAlpha3") or x.get("reporterCodeIsoAlpha3")
        if c is not None and i: iso[int(c)]=(i,i3)
geo={x["id"]:x for x in J(os.path.join(L,"wbc.json"))[1] if x["region"]["id"]!="NA"}
two={x["iso2Code"]:x["id"] for x in geo.values()}
# --- мита
A={}
EU="AT BE BG HR CY CZ DK EE FI FR DE GR HU IE IT LV LT LU MT NL PL PT RO SK SI ES SE".split()
wn={}
for m in re.finditer(r'countrycode="(\d+)" iso3Code="(\w*)"',open(os.path.join(L,"avail.xml"),encoding="utf-8-sig").read()): wn[m[1]]=m[2]
for f in sorted(glob.glob(os.path.join(D,"cache_t","*.json")),key=lambda f:os.path.basename(f).split("_")[1]):
    part,y=os.path.basename(f).split("_")[:2];d=json.loads(open(f,encoding="utf8").read().replace(":[,",":[null,"));S=d["structure"];dim=S["dimensions"]["series"];at=S["attributes"]["observation"]
    for k,o in d["dataSets"][0]["series"].items():
        ix=k.split(":");rep=dim[1]["values"][int(ix[4])]["id"];h=dim[3]["values"][int(ix[2])]["id"];b=o["observations"];b=b[sorted(b)[-1]]
        g=lambda n:at[n-1]["values"][b[n]]["id"] if b[n] is not None else None
        A[(part,rep,HS[h])]=(None if b[0] is None else round(float(b[0]),1),int(y),int(g(10) or 0))
# --- ПДВ (PwC)
s=open(os.path.join(L,"vat.html"),encoding="utf8").read();V={}
N={"Bahamas, The":"BS","Bolivia":"BO","Bosnia and Herzegovina":"BA","Brunei Darussalam":"BN","Cabo Verde":"CV","Cameroon, Republic of":"CM","China, People's Republic of":"CN","Congo, Democratic Republic of the":"CD","Congo, Republic of":"CG","Czech Republic":"CZ","Egypt":"EG","Eswatini":"SZ","Hong Kong SAR":"HK","Ivory Coast (Côte d'Ivoire)":"CI","Korea, Republic of":"KR","Kosovo":"XK","Lao PDR":"LA","Liberia, Republic of":"LR","Macau SAR":"MO","Moldova":"MD","Namibia, Republic of":"NA","Palestinian territories":"PS","Saint Lucia":"LC","Slovak Republic":"SK","Taiwan":"TW","Tanzania":"TZ","Türkiye":"TR","Uzbekistan, Republic of":"UZ","Venezuela":"VE","Vietnam":"VN","Puerto Rico":"PR","Myanmar":"MM","Yemen":"YE"}
wbn={x["name"]:x["iso2Code"] for x in geo.values()}
SP={"CA":(5,15),"CN":(9,13),"IN":(5,18),"MY":(5,10),"GH":(20,20),"US":(0,0),"TZ":(18,18),"PK":(18,18),"SA":(15,15),"PR":(11.5,11.5),"BR":None,"IQ":None,"MM":None}
miss=[]
for x in re.findall(r"<tr.*?</tr>",s,re.S):
    t=[re.sub(r"\s+"," ",html.unescape(re.sub("<[^>]+>"," ",c))).strip() for c in re.findall(r"<t[dh].*?</t[dh]>",x,re.S)]
    if len(t)<2 or t[0] in("Territory","Topic") or t[0].startswith("Standard VAT"): continue
    n=re.sub(r"\(Last reviewed.*","",t[0]).strip();i=N.get(n) or wbn.get(n)
    if not i: miss.append(n);continue
    m=re.search(r"\d+(\.\d+)?",t[1]);V[i]=SP[i] if i in SP else ((0,0) if t[1].startswith("NA") else (float(m[0]),)*2 if m else None)
# знижені ставки: найнижча ненульова з переліків Tax Foundation / Kintsugi
RED=dict(AT=10,BE=6,BG=9,HR=5,CY=5,CZ=12,DE=7,EE=9,ES=4,FI=10,FR=5.5,GR=6,HU=5,IE=4.8,IT=4,LV=5,LT=5,LU=3,MT=5,NL=9,PL=5,PT=6,RO=11,SK=5,SI=5,SE=6,CH=2.6,GB=5,IS=11,NO=12,TR=1,MD=8,LI=2.6,AL=6,KZ=5,ME=7,MK=5,RS=10,TJ=5)
# --- конвенції ООН
UN={"Bosnia and Herzegovina":"BA","Czech Republic":"CZ","Egypt":"EG","Iran (Islamic Republic of)":"IR","Kyrgyzstan":"KG","Netherlands (Kingdom of the)":"NL","Republic of Moldova":"MD","Republic of Korea":"KR","Russian Federation":"RU","Slovakia":"SK","State of Palestine":"PS","Syrian Arab Republic":"SY","Türkiye":"TR","United Kingdom of Great Britain and Northern Ireland":"GB","United States of America":"US"}
def part(f):
    s=open(os.path.join(L,f),encoding="utf8").read();r=set()
    for x in re.findall(r"<tr.*?</tr>",s,re.S):
        t=[re.sub(r"\s+"," ",html.unescape(re.sub("<[^>]+>"," ",c))).strip() for c in re.findall(r"<td.*?</td>",x,re.S)]
        if 3<=len(t)<=5 and re.search(r"\d{4}",t[-1]):
            n=re.sub(r"[\d ,]+$","",t[0]).strip();i=UN.get(n) or wbn.get(n)
            if i: r.add(i)
    return r
CV={k:part(k+".html") for k in("cmr","tir","atp")}
MTL=set("AL AD AO AR AM AU AT AZ BH BD BB BE BZ BJ BO BA BW BR BN BG BF KH CM CA CV TD CL CN CO CG CR HR CU CY CZ CD DK DO EC EG SV GQ EE SZ ET FJ FI FR GA GM GE DE GH GR GD GT GY HN HU IS IN ID IE IL IT CI JM JP JO KZ KE KW LV LB LI LT LU MG MY MV ML MT MU MX MD MC MN ME MA MZ NA NP NL NZ NI NE NG MK NO OM PK PA PY PE PH PL PT QA RO RU RW LC VC SA SN RS SC SL SG SK SI ZA KR ES LK SD SE CH SY TZ TH TG TO TN TR TM UG UA AE GB US UY VU VN ZW".split())
def km(la,lo):
    r=math.radians;a,b,c,d=r(50.45),r(30.52),r(la),r(lo);return 6371*math.acos(min(1,math.sin(a)*math.sin(c)+math.cos(a)*math.cos(c)*math.cos(b-d)))
out={"m":{},"d":{}};R3=lambda i3,k:None if wb.get(k,{}).get(i3) is None else round(wb[k][i3],2)
skip=collections.Counter()
for (c,m),v in T.items():
    if m not in iso: skip["noiso"]+=1;continue
    i,i3=iso[m]
    if i in("UA","RU","BY"): continue
    s=[[v.get((y,p),(0,0))[j] for y in range(2020,2026)] for p in(0,804) for j in(0,1)]
    if not any(s[0][2:]): skip["stale"]+=1;continue
    e={"v":[round(x/1e3) for x in s[0]],"w":[round(x/1e3,1) for x in s[1]],"u":[round(x/1e3) for x in s[2]],"x":[round(x/1e3,1) for x in s[3]]}
    if not any(e["v"][2:]): skip["tiny"]+=1;continue
    if not any(e["u"]): del e["u"],e["x"]
    q=P.get((c,m))
    if q and q.get(0,(0,0))[0]:
        tot=q[0][0];l=sorted(((k,x) for k,x in q.items() if k),key=lambda a:-a[1][0])
        if .97<sum(x[0] for _,x in l)/tot<1.03: e["c"]=[[iso.get(k,("?",))[0],round(x[0]/1e3),round(x[1]/1e3,1)] for k,x in l[:7]];e["h"]=round(sum((x[0]/tot)**2 for _,x in l),3)
    rep="918" if i in EU else next((k for k,z in wn.items() if z==i3),None)
    a,b=A.get(("000",rep,c)),A.get(("804",rep,c))
    if a: e["t"]=list(a)
    if b and b[0] is not None: e["p"]=[b[0],b[2]]
    out["d"].setdefault(c,{})[i]=e
    if i not in out["m"]:
        g=geo.get(i3);k=round(km(float(g["latitude"]),float(g["longitude"]))) if g and g["latitude"] else None
        out["m"][i]={"k":k,"r":g["region"]["id"] if g else None,"rl":R3(i3,"GOV_WGI_RL.EST"),"lpi":R3(i3,"LP.LPI.OVRL.XQ"),"vat":list(V[i]) if V.get(i) else None,"red":RED.get(i),"cv":"".join(z for z,q in(("C",CV["cmr"]),("T",CV["tir"]),("A",CV["atp"]),("M",MTL)) if i in q)}
json.dump(out,open(os.path.join(D,"dataset2.json"),"w"))
open(os.path.join(D,"..","data.js"),"w",encoding="utf8").write("window.EXPORT_DATA="+json.dumps(out,separators=(",",":"))+";")
if __name__=="__main__":
    M=out["m"];print("країн",len(M),"skip",dict(skip),"KB",os.path.getsize(os.path.join(D,"..","data.js"))//1024,"vat miss",miss)
    print("без км",[i for i in M if not M[i]["k"]],"без ПДВ",len([i for i in M if not M[i]["vat"]]),[i for i in M if not M[i]["vat"]])
    print({k:len(v) for k,v in CV.items()})
    for c in PR: d=out["d"][c];print(c,len(d),"мито",sum("t" in e for e in d.values()),"преф",sum("p" in e for e in d.values()),"конк",sum("c" in e for e in d.values()))
    for i in("DE","CA","US","TR","JP","GB","MD"): print(i,M[i],{c:(out["d"][c].get(i,{}).get("t"),out["d"][c].get(i,{}).get("p")) for c in("0409","080232","1101","6109")})
