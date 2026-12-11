# Exact Farkas certificates for infeasible LPs of ep2 (zend, A) and zr (B)
import numpy as np, sys
from fractions import Fraction as Fr
from scipy.optimize import linprog
K=int(sys.argv[1]); mode=sys.argv[2]
pairs=[]
for k in range(2*K+1,4*K-4):
    for m in range(K+2,k):
        if 2*k>3*m-3: continue
        if m<=k-K+1:
            if 2*m*(k-K)>k*(k-1): continue
        else:
            lhs=m*K*(k-K)-((K+1)*k-K*m)*(m+K-k-1)
            if 2*lhs>K*k*(k-1): continue
        pairs.append((k,m))
def inst():
    for k,m in pairs:
        f=k-m+2; r=f-1
        if mode=='B':
            for l in range(K,k):
                e=k-l
                for q in range(1,l):
                    tau=m-q; t2=2*e-2*r-tau
                    if t2<0 or e<f+1+t2 or t2>m-3-K: continue
                    yield (k,m,l,q,t2),l,e,q,tau,0,t2
        else:
            for p in range(K,m):
                e=k-p
                for q in range(1,p):
                    if mode=='zend':
                        if p<K+1 or q<max(2,2*K+4-m) or 2*p>m+q-2: continue
                        na=0
                    else:
                        if q<max(1,2*K+4-m) or 2*p>m+q-4: continue
                        na=2*(p-q)+2
                    yield (k,m,p,q),p,e,q,m-q,na,0
bad=0; cnt=0; feas=0
for key,p,e,q,tau,na,t2 in inst():
    d=p-q
    items=[(a,b) for a in range(0,p+1) for b in range(1,e+1) if K<=a+b<=m-1] if False else None
    m_=key[1]
    items=[(a,b) for a in range(0,p+1) for b in range(1,e+1) if K<=a+b<=m_-1]
    # rows (<=): exact rational rhs
    rows=[[Fr(a) for a,b in items],[Fr(b) for a,b in items],[Fr(b*(p-a)+a*(e-b)) for a,b in items]]
    ub=[Fr(p+K*d), Fr(e)*min(Fr(K+1),1+Fr(2*K*d,p)), Fr(K*e*d)]
    if na: rows.append([Fr(-1 if a>=1 else 0) for a,b in items]); ub.append(Fr(-na))
    if t2: rows.append([Fr(-1 if b>=2 else 0) for a,b in items]); ub.append(Fr(-t2))
    A=np.array(rows,float); bb=np.array(ub,float); n=len(rows)
    res=linprog(np.zeros(len(items)),A_ub=A,b_ub=bb,A_eq=np.ones((1,len(items))),b_eq=[tau],bounds=(0,None),method='highs')
    if res.status==0: feas+=1; continue
    cnt+=1
    # Farkas: y>=0 (n), lam free: for each column y.A_j + lam >= 0 ; y.b + lam*tau = -1
    c=np.zeros(n+1)
    Aub=-np.hstack([A.T,np.ones((len(items),1))]); bub=np.zeros(len(items))
    Aeq=np.array([list(bb)+[tau]])
    r2=linprog(c,A_ub=Aub,b_ub=bub,A_eq=Aeq,b_eq=[-1],bounds=[(0,None)]*n+[(None,None)],method='highs')
    ok=False
    if r2.status==0:
        for D in (10**3,10**5,10**7,10**9):
            y=[max(Fr(v).limit_denominator(D),Fr(0)) for v in r2.x[:n]]; lam=Fr(r2.x[n]).limit_denominator(D)
            # make columns nonneg by raising lam
            need=max(-(sum(y[i]*rows[i][j] for i in range(n))) for j in range(len(items)))
            lam=max(lam,need)
            if sum(y[i]*ub[i] for i in range(n))+lam*tau<0: ok=True; break
    if not ok: bad+=1; print("NOCERT",key)
print("K",K,mode,"infeasible",cnt,"certified",cnt-bad,"feasible(surv)",feas)
