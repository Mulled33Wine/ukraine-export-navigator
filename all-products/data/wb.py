import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fetch import get,wb,D
for i in wb:
    d=get(f"https://api.worldbank.org/v2/country/all/indicator/{i}?format=json&mrnev=1&per_page=400"); print(i,d and len(d)>1 and (len(d[1]),d[1][60]["date"],d[1][60]["value"]), str(d)[:150] if not d or len(d)<2 else '')
for f in("partnerAreas","Reporters"):
    d=get(f"https://comtradeapi.un.org/files/v1/app/reference/{f}.json"); print(f,d and (len(d["results"]),d["results"][30]))
