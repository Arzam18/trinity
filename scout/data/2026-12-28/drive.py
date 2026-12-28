import sys,subprocess,random,time,os
exe,out,seed,secs,nodes=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]),sys.argv[5]
L=[l.split(' ;')[0] for l in open('/home/user/trinity/tools/net/data/heldout-positions.txt')]
random.seed(seed);random.shuffle(L)
p=subprocess.Popen([exe],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,bufsize=1,env=dict(os.environ,FACTS=out))
w=lambda s:p.stdin.write(s+'\n')
w('uci');w('setoption name Hash value 64');t0=time.time();n=0
for f in L:
    if time.time()-t0>secs:break
    w('ucinewgame');w('position fen '+f);w('go nodes '+nodes);n+=1
    while not p.stdout.readline().startswith('bestmove'):pass
w('quit');p.wait();print(out,n,'positions')
