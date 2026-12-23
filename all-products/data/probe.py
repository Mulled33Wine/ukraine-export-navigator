import json,urllib.request,urllib.error,time
h=[x["id"] for x in json.load(open("hs.json",encoding="utf-8-sig"))["results"] if x["aggrlevel"]==4]
print("HS4",len(h),h[-8:])
B="https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=804&flowCode=X&partnerCode=0&partner2Code=0&customsCode=C00&motCode=0"
def t(q,n):
    try:
        r=urllib.request.urlopen(B+q,timeout=60);d=json.load(r);x=d.get("data") or [];print(n,d.get("count"),len(x),len(set(a["cmdCode"] for a in x)),d.get("error"),x[:1] and (x[0]["cmdCode"],x[0]["primaryValue"],x[0]["netWgt"]))
    except urllib.error.HTTPError as e: print(n,e.code,e.headers.get("Retry-After"),e.read()[:200])
    time.sleep(5)
t("&period=2025&cmdCode=TOTAL","2025 total");t("&period=2024&cmdCode=TOTAL","2024 total");t("&period=2024&cmdCode=AG4","2024 AG4");t("&period=2024&cmdCode="+",".join(h[:400]),"400 codes")
