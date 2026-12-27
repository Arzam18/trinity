from sel import *
SEEN=set('Igel JustBot|Clever Girl|Luminex|Heimdall|Ruthorin|FunComp|Arasan|Thrawn|GOOB|NARC Singularity|EEternal RS|SimpleChess|Kestrel|Mythos|Lucerna|Farzin|Erebus|SparkFish|Bitfox|Scazzatron|EveAnn|Rarog|Veloce|Stardust Quasar|Ember|Mittens CCRL|Cadence|Aqueval|Igel'.split('|'))|{'Igel','JustBot'}
FIVE={'akimbo','Patricia','Bread','Prune','Hobbes'}
OUT={'Dragon by Komodo':'sold, not a free download','Stockfish':'too strong, the referee program','ShashChess':'a Stockfish version','SugaR AI':'a Stockfish version'}
P=[p for p in pairs(1000,3450,3620,0) if 60<=p[2][1]-p[1][1]<=100 and p[0] not in SEEN|FIVE|set(OUT)]
best={}
for p in P:
    k=min(p[1][3],p[2][3])
    if p[0] not in best or k>best[p[0]][0]:best[p[0]]=(k,p)
print('STEP 2, by the fewer games of the two versions')
R=sorted(best.values(),key=lambda x:-x[0])
for k,p in R[:14]:print('  ',p[1][0],p[1][1:],'->',p[2][0],p[2][1:],'gap',p[2][1]-p[1][1])
print('STEP 3 bands')
for lo in range(3450,3620,34):
    c=[(x[3],k,x) for k,v in fam.items() if k not in SEEN|FIVE|set(OUT) for x in v if lo<=x[1]<lo+34 and x[3]>=500]
    c.sort(key=lambda z:-z[0]);print(lo,lo+33,[ (z[2][0],z[2][1],z[2][3]) for z in c[:7]])
