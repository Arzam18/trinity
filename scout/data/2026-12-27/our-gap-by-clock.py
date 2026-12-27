import re,subprocess,math,collections
G=lambda f:subprocess.run(['git','show','origin/HEAD:'+f],capture_output=True,text=True).stdout
ls=subprocess.run(['git','ls-tree','-r','--name-only','origin/HEAD','test-results'],capture_output=True,text=True).stdout.split()
R=collections.defaultdict(list)
for f in ls:
    if 'calibration-' not in f:continue
    t=G(f);m=re.search(r"for '([^']+)' \(bench (\d+)\)",t);tc=re.search(r'tc ([\d+./]+),',t)
    if not m or not tc:continue
    r={}
    for a,b in re.findall(r'^vs (.+?) \(CCRL.*?\n   Games: \d+, Wins: (\d+, Losses: \d+, Draws: \d+)',t,re.M):
        w,l,d=map(int,re.findall(r'\d+',b));r[a.split()[0]]=(w,l,d)
    if '1 thread each' not in t:continue
    if len(r)==5:R[(m.group(2),tc.group(1))].append((f.split('calibration-')[1][:16],r))
lg=lambda p:400*math.log10(p/(1-p))
def pool(rows):
    T={}
    for _,r in rows:
        for k,v in r.items():T[k]=tuple(a+b for a,b in zip(T.get(k,(0,0,0)),v))
    return T
def st(T):
    w,l,d=[sum(v[i] for v in T.values()) for i in range(3)];n=w+l+d;p=(w+d/2)/n
    # variance inside each opponent
    var=sum((v[0]+v[1]+v[2])*(((v[0]+v[2]/4)/sum(v))-((v[0]+v[2]/2)/sum(v))**2) for v in T.values())/n/n
    se=math.sqrt(var)*400/math.log(10)/(p*(1-p));return n,w,l,d,p,lg(p),1.96*se
for tc in('10+0.1','40/60','40/300'):
    o=pool(R[('780879',tc)]);n=pool(R[('948275',tc)])
    if not o or not n:continue
    a,b=st(o),st(n)
    print(tc,'1.0.0: %d runs, %d games W%d L%d D%d %.1f%%'%(len(R[('780879',tc)]),*a[:4],100*a[4]),'| 1.2.0 engine (948275): %d runs, %d games W%d L%d D%d %.1f%%'%(len(R[('948275',tc)]),*b[:4],100*b[4]),'| gap %+.0f +/- %.0f'%(b[5]-a[5],math.hypot(a[6],b[6])))
    for k in o:
        x,y=o[k],n[k];f=lambda v:(v[0]+v[2]/2)/sum(v);se=lambda v:math.sqrt(((v[0]+v[2]/4)/sum(v)-f(v)**2)/sum(v))*400/math.log(10)/(f(v)*(1-f(v)))
        print('    %-9s 1.0.0 %.1f%%  1.2.0 %.1f%%  gap %+.0f +/- %.0f'%(k,100*f(x),100*f(y),lg(f(y))-lg(f(x)),1.96*math.hypot(se(x),se(y))))
    if tc=='40/300':
        d=[x for x in R[('948275',tc)] if x[0]<'2026-12-03'];print('   first two runs only: gap %+.0f +/- %.0f'%(st(pool(d))[5]-st(pool([x for x in R[('780879',tc)] if x[0]<'2026-12-03']))[5],math.hypot(st(pool(d))[6],st(pool([x for x in R[('780879',tc)] if x[0]<'2026-12-03']))[6])),[x[0] for x in R[('780879',tc)]],[x[0] for x in R[('948275',tc)]])
