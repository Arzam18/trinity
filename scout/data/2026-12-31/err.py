import sys,random,subprocess
exe,part=sys.argv[1],int(sys.argv[2]);J=[]
for w in('random','real','outside'):
    g=-1;L=[]
    for l in open('outside.txt' if w=='outside' else f'self-{w}.txt'):
        if l[0]=='G':g+=1
        else:L.append((w,g,l.split(' ',1)[1].strip()))
    random.seed(3);J+=random.sample(L,900)
random.seed(1);random.shuffle(J);J=J[part::4]
p=subprocess.Popen([exe],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,bufsize=1)
w=lambda s:p.stdin.write(s+'\n');w('uci');w('setoption name Hash value 32')
def go(c):
    w('go '+c);s=0
    while True:
        l=p.stdout.readline().split()
        if 'score' in l:
            i=l.index('score');s=int(l[i+2]) if l[i+1]=='cp' else (3000 if int(l[i+2])>0 else -3000)
        if l and l[0]=='bestmove':return s
o=open(f'err.{part}','w')
for k,g,f in J:
    w('ucinewgame');w('position fen '+f);a=go('depth 1');w('ucinewgame');w('position fen '+f);b=go('nodes 300000');print(k,g,a,b,f,file=o)
w('quit')
