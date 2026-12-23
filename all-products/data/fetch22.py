"""Групи, додані в HS 2022: імпорт країн з UN Comtrade (CIF), бо BACI у версії HS 2017 їх не містить."""
import json,urllib.request,time,os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)));os.makedirs("cache/h22",exist_ok=True)
C="2404 8485 8524 8549 8806 8807".split();t0=time.time()
for y in(2024,2023,2022):
    for c in C:
        for p in(0,804):
            f=f"cache/h22/{y}_{c}_{p}.json"
            if os.path.exists(f): continue
            if time.time()-t0>540: sys.exit("ще раз")
            u=f"https://comtradeapi.un.org/public/v1/preview/C/A/HS?flowCode=M&partnerCode={p}&partner2Code=0&customsCode=C00&motCode=0&period={y}&cmdCode={c}"
            try: d=json.load(urllib.request.urlopen(u,timeout=40)).get("data") or []
            except Exception as e: print(y,c,p,e);time.sleep(15);continue
            json.dump([[x["reporterCode"],x["primaryValue"],x["netWgt"],x["cifvalue"] is not None,x["classificationCode"]] for x in d],open(f,"w"));print(y,c,p,len(d),flush=True);time.sleep(5)
print("DONE")
