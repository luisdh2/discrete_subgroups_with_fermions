import sys, re, glob, os
import numpy as np
pdir, qdir = sys.argv[1], sys.argv[2]
def read_pla(f):
    n=m=None; cubes=[]
    for l in open(f):
        l=l.strip()
        if l.startswith('.i '): n=int(l.split()[1])
        elif l.startswith('.o '): m=int(l.split()[1])
        elif l and l[0] in '01-': a,b=l.split(); cubes.append((a,b))
    return n,m,cubes
def eval_pla(n,m,cubes,X):  # X: (N,n) bool, column j = variable j (pla char j)
    out=np.zeros((X.shape[0],m),bool)
    for a,b in cubes:
        t=np.ones(X.shape[0],bool)
        for j,c in enumerate(a):
            if c=='1': t&=X[:,j]
            elif c=='0': t&=~X[:,j]
        for k,c in enumerate(b):
            if c=='1': out[:,k]^=t
    return out
def sim(qf,n,X):
    lines=open(qf).read().split('\n'); nq=int(re.search(r'qreg q\[(\d+)\]',open(qf).read()).group(1))
    S=np.zeros((X.shape[0],nq),bool); S[:,:n]=X
    for l in lines:
        q=[int(v) for v in re.findall(r'q\[(\d+)\]',l)]
        if l.startswith('x '): S[:,q[0]]^=True
        elif l.startswith('cx '): S[:,q[1]]^=S[:,q[0]]
        elif l.startswith('ccx '): S[:,q[2]]^=S[:,q[0]]&S[:,q[1]]
    return S,nq
for pf in sorted(glob.glob(pdir+'/*.pla')):
    name=os.path.basename(pf)[:-4]; qf=os.path.join(qdir,name+'.qasm')
    if not os.path.exists(qf): print(name,'no qasm'); continue
    n,m,cubes=read_pla(pf)
    X=((np.arange(2**n)[:,None]>>np.arange(n)[None,:])&1).astype(bool)  # try both bit orders below
    best=None
    for order in ('pla_j=q_j','pla_j=q_{n-1-j}'):
        Xp = X if order=='pla_j=q_j' else X[:,::-1]
        F=eval_pla(n,m,cubes,Xp)
        S,nq=sim(qf,n,X)
        inputs_ok = (S[:,:n]==X).all()
        live=[q for q in range(n,nq) if S[:,q].any()]
        matched={}
        for k in range(m):
            for q in live:
                if (S[:,q]==F[:,k]).all(): matched[k]=q
        unmatched=[k for k in range(m) if k not in matched]
        # unmatched outputs: are they single literals / constants of the pla?
        triv=[k for k in unmatched if all(sum(c!='-' for c in a)<=1 for a,b in cubes if b[k]=='1')]
        extra=[q for q in live if q not in matched.values()]
        res=(len(matched),order,unmatched,triv,extra,inputs_ok,nq)
        if best is None or res[0]>best[0]: best=res
    k,order,un,triv,extra,iok,nq=best
    flag='OK' if (set(un)<=set(triv) and not extra and iok) else 'CHECK'
    print(f"{name:9s} n={n:2d} m={m} outputs matched={k}/{m} unmatched={un} (trivial={triv}) dirty_ancilla={len(extra)} order={order} {flag}")
