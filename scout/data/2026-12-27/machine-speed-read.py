import json,math,random,statistics as st
random.seed(4);D={k:json.load(open(k+'.json')) for k in('s120','s100t','s100o')}
# by game (consecutive same-round, unknown game id): group by first 24 plies is lost, so resample positions; also by event
def g(J,w=lambda j:1):return [math.log(j['nodes']/j['s']) for j in J if j['nodes']>1000 and j['reached']>=j['d'] and w(j)]
def ci(f,n=2000):
    v=sorted(f() for _ in range(n));return v[int(.025*n)],v[int(.975*n)]
b=lambda x:[random.choice(x) for _ in x]
for k,J in D.items():
    x=g(J);lo,hi=ci(lambda:math.exp(st.mean(b(x))));print(k,len(J),'positions,',len(x),'finished; speed (geometric mean) %.2f M (%.2f to %.2f), median %.2f M; depth %.1f, seconds %.1f'%(math.exp(st.mean(x))/1e6,lo/1e6,hi/1e6,math.exp(st.median(x))/1e6,st.mean(j['d'] for j in J),st.mean(j['s'] for j in J)))
    for r in sorted({j['round'] for j in J}):
        y=g(J,lambda j:j['round']==r)
        if len(y)>=10:print('    event',r,len(y),'%.2f M'%(math.exp(st.mean(y))/1e6))
a=g(D['s120'])
for k in('s100t','s100o'):
    c=g(D[k]);lo,hi=ci(lambda:math.exp(st.mean(b(a))-st.mean(b(c))));print('1.2.0 over 1.0.0 (%s): %.2f (%.2f to %.2f)'%(k,math.exp(st.mean(a)-st.mean(c)),lo,hi))
c=g(D['s100t'])+g(D['s100o']);lo,hi=ci(lambda:math.exp(st.mean(b(a))-st.mean(b(c))));print('over all of 1.0.0: %.2f (%.2f to %.2f)'%(math.exp(st.mean(a)-st.mean(c)),lo,hi))
