import json,urllib.request,urllib.error,time,os,hashlib
R=json.load(open("hs.json",encoding="utf-8-sig"))["results"]
h4=[x["id"] for x in R if x["aggrlevel"]==4];h6=[x["id"] for x in R if x["aggrlevel"]==6]
B="https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=804&flowCode=X&partnerCode=0&partner2Code=0&customsCode=C00&motCode=0"
Q=[(y,c) for y in(2024,2023,2022) for c in[h4[i:i+440] for i in range(0,len(h4),440)]]+[(2024,h6[i:i+480]) for i in range(0,len(h6),480)]
for n,(y,c) in enumerate(Q):
    u=B+f"&period={y}&cmdCode={','.join(c)}";p=os.path.join("cache","ua_"+hashlib.md5(u.encode()).hexdigest()+".json")
    if os.path.exists(p): continue
    for a in range(5):
        try: d=json.load(urllib.request.urlopen(u,timeout=60));break
        except urllib.error.HTTPError as e:
            w=int(e.headers.get("Retry-After") or 10);print(e.code,w,flush=True)
            if e.code==429 and w<60: time.sleep(w+5);continue
            raise SystemExit("STOP")
    x=d.get("data") or []
    if len(x)>=500: print("TRUNC",y,c[0])
    json.dump(x,open(p,"w"));print(n,y,c[0],len(x),flush=True);time.sleep(3)
