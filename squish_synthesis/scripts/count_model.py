import sys, glob, os, re
pdir,qdir=sys.argv[1],sys.argv[2]
def read_pla(f):
    cubes=[]
    for l in open(f):
        l=l.strip()
        if l and l[0] in '01-': a,b=l.split(); cubes.append((a,b))
    return cubes
def nodes_balanced(cubes):
    memo=set()
    def build(lits):
        if len(lits)==1: return lits[0]
        h=(len(lits)+1)//2 if False else len(lits)//2
        # pair consecutive literals, then pair results (level-by-level)
        return None
    total=set()
    for a,b in cubes:
        lits=[(j,c) for j,c in enumerate(a) if c!='-']
        level=[('L',l) for l in lits]
        while len(level)>1:
            nxt=[]
            for i in range(0,len(level)-1,2):
                node=('A',level[i],level[i+1]); total.add(node); nxt.append(node)
            if len(level)%2: nxt.append(level[-1])
            level=nxt
    return len(total)
def nodes_chain(cubes):
    total=set()
    for a,b in cubes:
        lits=[(j,c) for j,c in enumerate(a) if c!='-']
        cur=('L',lits[0]) if lits else None
        for l in lits[1:]:
            cur=('A',cur,('L',l)); total.add(cur)
    return len(total)
rows=[]
for pf in sorted(glob.glob(pdir+'/*.pla')):
    name=os.path.basename(pf)[:-4]; qf=os.path.join(qdir,name+'.qasm')
    ccx=sum(1 for l in open(qf) if l.startswith('ccx'))
    c=read_pla(pf)
    b=2*nodes_balanced(c); ch=2*nodes_chain(c)
    rows.append((name,ccx,b,ch))
    print(f"{name:9s} edison_ccx={ccx:4d} balanced_tree={b:4d} {'=' if b==ccx else ' '}  chain={ch:4d} {'=' if ch==ccx else ' '}")
print('balanced exact:',sum(r[1]==r[2] for r in rows),'/',len(rows),' chain exact:',sum(r[1]==r[3] for r in rows))
