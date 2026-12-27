import json,re,html,collections
L=[]
for n,c in json.load(open('list.json')):
    c=[html.unescape(x) for x in c]
    try:L.append((n,int(c[2]),int(c[3].replace('+','')),int(c[8].replace("'","")) ))
    except Exception:pass
one=[x for x in L if not re.search(r'\dCPU',x[0])]
fam=collections.defaultdict(list)
for x in one:
    m=re.match(r'(.*?)\s+(?:v?\d[\w.\-]*|dev.*)(\s.*)?$',x[0]);k=(m.group(1) if m else x[0])
    fam[k].append(x)
print(len(L),len(one),len(fam))
def pairs(g,lo,hi,top):
    out=[]
    for k,v in fam.items():
        v=[x for x in v if x[3]>=g and lo<=x[1]<=hi]
        for a in v:
            for b in v:
                if 30<=b[1]-a[1]<=100:out.append((k,a,b))
    return out
if __name__=='__main__':
    for g in(1000,700,500):
        P=pairs(g,3430,3625,0);print('games>=%d: %d pairs, engines: %s'%(g,len(P),', '.join(sorted({p[0] for p in P}))))
    for p in sorted(pairs(700,3430,3625,0),key=lambda p:-min(p[1][3],p[2][3]))[:60]:print(p[0],'|',p[1][0],p[1][1:],'->',p[2][0],p[2][1:],'gap',p[2][1]-p[1][1])
