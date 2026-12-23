"""Обережно дозавантажує конкурентів: по одному запиту; зупиняється, щойно API відмовляє."""
import urllib.request,urllib.error,json,time,os,hashlib,sys
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
from fetch import B,PRODUCTS,MARKETS,ch,get,wb
for i in wb: get(f"https://api.worldbank.org/v2/country/all/indicator/{i}?format=json&mrnev=1&per_page=400")
n=0;t=time.time()
for c in PRODUCTS:
    for r in ch(MARKETS,6):
        u=B+f"&reporterCode={','.join(map(str,r))}&period=2024&cmdCode={c}"
        p=os.path.join(D,"cache",hashlib.md5(u.encode()).hexdigest()+".json")
        if os.path.exists(p): continue
        if time.time()-t>240: print("час вийшов, отримано",n); sys.exit()
        try: d=json.load(urllib.request.urlopen(u,timeout=30))
        except urllib.error.HTTPError as e: print("стоп",e.code,"Retry-After",e.headers.get("Retry-After"),e.read()[:200],"отримано",n); sys.exit()
        json.dump(d,open(p,"w",encoding="utf8")); n+=1; time.sleep(2)
print("усе",n)
