import subprocess,re,math,random,collections as C
P=lambda s:1/(1+math.exp(-max(-3000,min(3000,s))/309));R=[]
for i in range(4):
    for l in open(f'err.{i}'):
        k,g,a,b,f=l.split(' ',4);R.append([k,g,int(b),f.strip()])
def ev(exe):
    p=subprocess.run([exe],input=''.join(f'position fen {r[3]}\neval\n' for r in R)+'quit\n',capture_output=True,text=True).stdout
    return [int(x) for x in re.findall(r'(-?\d+)',''.join(l.split(': ')[1]+'\n' for l in p.splitlines() if 'NNUE, side' in l))] ,p
import sys
E=[('1.0.0',"b_release-1.0.0/target/release/trinity"),('main',"$X".replace('$X',sys.argv[1])),('turn0',"b_net-turn0/target/release/trinity")]
V={}
for n,x in E:
    v,p=ev(x);print(n,len(v),len(R),p.splitlines()[-2:]);V[n]=v
if all(len(v)==len(R) for v in V.values()):
    e={n:[P(a)-P(r[2]) for a,r in zip(V[n],R)] for n in V}
    for sel in('main',):
        order=sorted(range(len(R)),key=lambda i:-abs(sum(e[m][i] for m in V)))
    for ks in(('random','real'),('outside',)):
        o=[i for i in order if R[i][0] in ks];n=len(o)
        print(ks,n)
        for nm,a,b in(('top fifth',0,.2),('next',.2,.5),('calm half',.5,1)):
            s=o[int(a*n):int(b*n)];print('  %-10s'%nm,{m:round(100*math.sqrt(sum(e[m][i]**2 for i in s)/len(s)),2) for m in V},'(typical error, points)')
        print('  all       ',{m:round(100*math.sqrt(sum(e[m][i]**2 for i in o)/len(o)),2) for m in V})
