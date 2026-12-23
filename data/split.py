"""Дозапит конкурентів там, де відповідь уперлася в 500 рядків."""
import urllib.request,urllib.error,json,time,os,hashlib,sys
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
from fetch import B,PRODUCTS,MARKETS,ch
P=lambda u:os.path.join(D,"cache",hashlib.md5(u.encode()).hexdigest()+".json")
U=lambda r,c:B+f"&reporterCode={','.join(map(str,r))}&period=2024&cmdCode={c}"
J=[]
for c in PRODUCTS:
    for r in ch(MARKETS,6):
        if os.path.exists(P(U(r,c))) and len(json.load(open(P(U(r,c)),encoding="utf8")).get("data") or [])>=500: J+=[U(x,c) for x in ch(r,2)]
n=0
for u in J:
    if os.path.exists(P(u)): continue
    for a in range(5):
        try: d=json.load(urllib.request.urlopen(u,timeout=60)); break
        except urllib.error.HTTPError as e:
            w=int(e.headers.get("Retry-After") or 10)
            if e.code==429 and w<60: time.sleep(w+6); continue
            print("STOP",e.code,w,n,len(J)); sys.exit()
    json.dump(d,open(P(u),"w",encoding="utf8")); n+=1; time.sleep(4)
print("DONE",n,len(J))
