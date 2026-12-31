import sys,glob;sys.path.insert(0,sys.argv[1]);import chess.pgn,random
out=open('outside.txt','w');st=open('starts.txt','w');n=0
for f in sorted(glob.glob('games/ccrl/**/*.pgn',recursive=True)):
    fh=open(f,errors='ignore')
    while (g:=chess.pgn.read_game(fh)):
        b=g.board();n+=1;res={'1-0':1,'0-1':0}.get(g.headers.get('Result'),.5);print('G',res,0,file=out);p=0
        for m in g.mainline_moves():
            p+=1
            if p>16 and not b.is_check() and not b.is_capture(m) and not m.promotion:print(0,b.fen(),file=out)
            b.push(m)
            if 12<=p<=40 and not b.is_check() and not b.is_game_over():print(b.fen(),file=st)
print(n,'games')
