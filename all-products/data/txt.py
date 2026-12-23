import re,html,sys
for f in sys.argv[1:]:
    s=open(f,encoding="utf8",errors="replace").read();s=re.sub(r"<(script|style).*?</\1>","",s,flags=re.S)
    print("=====",f,re.findall(r'href="([^"]+\.(?:pdf|docx?|xlsx?|zip|rar)[^"]*|[^"]*Download[^"]*)"',s)[:12])
    s=re.sub(r"</t[dh]>"," | ",s);s=re.sub(r"</(tr|p|div|li|h\d)>|<br/?>","\n",s);s=html.unescape(re.sub("<[^>]+>"," ",s))
    s=re.sub(r"[ \t\xa0]+"," ",s);s=re.sub(r"\n\s*\n+","\n",s);open(f+".txt","w",encoding="utf8").write(s);print(len(s),s[:700])
