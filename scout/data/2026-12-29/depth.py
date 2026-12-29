import sys,subprocess,random,math
exe,out,part,depth,N=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4],int(sys.argv[5])
L=[l.split(' ;')[0] for l in open('/home/user/trinity/tools/net/data/heldout-positions.txt')]
random.seed(4);random.shuffle(L);L=L[:N][part::4]
p=subprocess.Popen([exe],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,bufsize=1)
w=lambda s:p.stdin.write(s+'\n');w('uci');w('setoption name Hash value 64');o=open(out,'w')
for f in L:
    w('ucinewgame');w('position fen '+f);w('go depth '+depth);n=0
    while True:
        l=p.stdout.readline()
        if ' nodes ' in l:n=int(l.split(' nodes ')[1].split()[0])
        if l.startswith('bestmove'):break
    print(n,l.split()[1],file=o)
w('quit');p.wait()
