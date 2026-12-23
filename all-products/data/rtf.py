import re,sys
def rtf(s):
    s=re.sub(r"\{\\\*?\\?(fonttbl|stylesheet|colortbl|info|pict|themedata|datastore|latentstyles|listtable|listoverridetable|rsidtbl|generator|xmlnstbl|colorschememapping)(?:[^{}]|\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\})*\}","",s)
    s=re.sub(r"\\'([0-9a-f]{2})",lambda m:bytes([int(m[1],16)]).decode("cp1251","replace"),s)
    s=re.sub(r"\\u(-?\d+) ?(?:\?|\\'..)?",lambda m:chr(int(m[1])%65536),s)
    s=re.sub(r"\\cell\b"," | ",s);s=re.sub(r"\\(par|row|line)\b","\n",s);s=re.sub(r"\\[a-z]+-?\d* ?|[{}]|\\\*","",s)
    return re.sub(r"\n\s*\n+","\n",re.sub(r"[ \t]+"," ",s))
for f in sys.argv[1:]: t=rtf(open(f,encoding="latin-1").read());open(f+".txt","w",encoding="utf8").write(t);print("=====",f,len(t));print(t[-3500:])
