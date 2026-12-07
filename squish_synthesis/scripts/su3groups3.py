import numpy as np, itertools as it
w=np.exp(2j*np.pi/3); eps=np.exp(4j*np.pi/9)
C=np.diag([1,w,w*w]); D=np.diag([eps,eps,eps*w]); E=np.array([[0,1,0],[0,0,1],[1,0,0]],complex)
V=-1j/np.sqrt(3)*np.array([[1,1,1],[1,w,w*w],[1,w*w,w]]); X=-1j/np.sqrt(3)*np.array([[1,1,w*w],[1,w,w],[w,1,w]])
mp=np.linalg.matrix_power
print('det V,X,D:',np.round([np.linalg.det(V),np.linalg.det(X),np.linalg.det(D)],4))
def elems(sr,tr,ur,yr):
    return np.array([(w**p)*mp(C,q)@mp(E,r)@mp(V,2*s+t)@mp(X,u)@mp(D,y) for p,q,r,s,t,u,y in it.product(range(3),range(3),range(3),sr,tr,ur,yr)])
def distinct(M):
    F=M.reshape(len(M),-1); d=np.abs(F[:,None,:]-F[None,:,:]).max(-1); 
    return len(M)-np.triu(d<1e-6,1).any(0).sum()
def closed(M,n=2000):
    F=M.reshape(len(M),-1); rng=np.random.default_rng(0); bad=0
    for _ in range(n):
        a,b=rng.integers(len(M),size=2); P=(M[a]@M[b]).flatten()
        if np.abs(F-P).max(1).min()>1e-6: bad+=1
    return bad
cases={'D27 (s=t=u=y=0)':([0],[0],[0],[0]),'D54 (t=u=y=0)':([0,1],[0],[0],[0]),
'S108 (y=u=0)':([0,1],[0,1],[0],[0]),'S216 per text (u=0, y free)':([0,1],[0,1],[0],[0,1,2]),'S216 alt (y=0, u free)':([0,1],[0,1],[0,1],[0]),
'S648 (all)':([0,1],[0,1],[0,1],[0,1,2])}
for name,c in cases.items():
    M=elems(*c); print(f"{name:30s} combos={len(M):4d} distinct={distinct(M):4d} non-closed products={closed(M)}/2000")
