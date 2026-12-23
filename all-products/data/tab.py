import re,html,sys
def rows(f):
    s=open(f,encoding='utf8').read()
    for r in re.findall(r'<tr.*?</tr>',s,re.S):
        yield [re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',c))).strip() for c in re.findall(r'<t[dh].*?</t[dh]>',r,re.S)]
if __name__=='__main__':
    for f in sys.argv[1:]:
        print('==',f);last=None
        for c in rows(f):
            if any('Bovine' in x for x in c): last=c
            if any('Ukraine' in x for x in c): print(last if last else '',c[:16]);last=None
