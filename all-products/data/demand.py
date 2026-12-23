"""Імпорт усіх країн зі світу й з України за HS4. Черга за вартістю експорту. Поважає Retry-After; на 403 чекає названий сервером час."""
import json,urllib.request,urllib.error,time,os,glob,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
B="https://comtradeapi.un.org/public/v1/preview/C/A/HS?flowCode=M&partnerCode=0,804&partner2Code=0&customsCode=C00&motCode=0"
v={}
for f in glob.glob("cache/ua_*"):
    for x in json.load(open(f)):
        if len(x["cmdCode"])==4: v.setdefault(x["cmdCode"],{})[x["period"]]=x["primaryValue"]
L=sorted([c for c in v if v[c].get("2024",0)>=1e4 and c!="9999"],key=lambda c:-v[c]["2024"])
os.makedirs("cache/m",exist_ok=True);P=lambda y,c:f"cache/m/{y}_{c}.json"
gap=3;n=0;stops=0
def get(y,cs):
    global gap,n,stops
    u=B+f"&period={y}&cmdCode={','.join(cs)}";e4=0
    while True:
        try: d=json.load(urllib.request.urlopen(u,timeout=60)).get("data") or [];break
        except urllib.error.HTTPError as e:
            w=int(e.headers.get("Retry-After") or 0)
            if e.code==429: gap=min(gap+1,12);time.sleep((w or 10)+gap);continue
            if e.code==403:
                stops+=1;w=w or 900;print("403 pause",w,"after",n,flush=True)
                if stops>400: sys.exit("STOP")
                time.sleep(w+30);continue
            e4+=1
        except Exception as e: e4+=1
        if e4>4: print("skip",y,cs,flush=True);return
        time.sleep(8)
    n+=1;time.sleep(gap)
    if len(d)>=500 and len(cs)>1:
        for c in cs: get(y,[c])
        return
    for c in cs: json.dump([[x["reporterCode"],x["partnerCode"],x["primaryValue"],x["netWgt"]] for x in d if x["cmdCode"]==c],open(P(y,c),"w"))
    if n%25==0: print(n,y,cs,len(d),"gap",gap,time.strftime("%H:%M"),flush=True)
for part in(L[:350],L[350:]):
    for y in(2024,2023,2025,2022,2021,2020):
        T=[c for c in part if not os.path.exists(P(y,c))]
        for i in range(0,len(T),2): get(y,T[i:i+2])
        print("YEAR",y,len(part),flush=True)
print("DONE",n)
