"""Усі країни-звітувачі: імпорт зі світу та з України. Дотримується Retry-After; на вичерпаній квоті зупиняється."""
import urllib.request,urllib.error,json,time,os,hashlib,sys
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
from fetch import B,PRODUCTS,MARKETS,ch
Q=[B+f"&period={y}&cmdCode={c}&partnerCode=0,804" for y in(2024,2025,2023,2022,2021,2020) for c in PRODUCTS]
Q+=[B+f"&reporterCode={','.join(map(str,r))}&period=2024&cmdCode={c}" for c in PRODUCTS for r in ch(MARKETS,6)]
n=0;gap=4
for u in Q:
    p=os.path.join(D,"cache",hashlib.md5(u.encode()).hexdigest()+".json")
    if os.path.exists(p): continue
    for a in range(6):
        try: d=json.load(urllib.request.urlopen(u,timeout=60)); break
        except urllib.error.HTTPError as e:
            w=int(e.headers.get("Retry-After") or 10)
            if e.code==429 and w<60: gap=min(gap+2,15); time.sleep(w+gap); continue
            print("STOP",e.code,w,"got",n,"of",len(Q),flush=True); sys.exit()
        except Exception as e: time.sleep(5)
    else: print("skip",u[-60:]); continue
    json.dump(d,open(p,"w",encoding="utf8")); n+=1; r=d.get("data") or []
    print(n,u[-45:],len(r),len({x["reporterCode"] for x in r}),"gap",gap,flush=True); time.sleep(gap)
print("DONE",n)
