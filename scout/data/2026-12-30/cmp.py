import math,statistics as st,sys
g=lambda e:[int(l.split()[0]) for i in range(4) for l in open(f'{e}.{i}')]
b=g(sys.argv[1])
for e in sys.argv[2:]:
    d=[math.log(max(1,x)/max(1,y)) for x,y in zip(g(e),b)];m=st.mean(d);s=1.96*st.stdev(d)/len(d)**.5
    print(e,'against',sys.argv[1],len(d),'positions: %+.1f%% +/- %.1f'%(100*m,100*s),'total %.3f'%(sum(g(e))/sum(b)))
