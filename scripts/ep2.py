import numpy as np, sys
from scipy.optimize import linprog
K=int(sys.argv[1]); mode=sys.argv[2]   # 'zend' or 'A'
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
surv=[]; tot=0
for k,m in pairs:
    for p in range(K,m):
        e=k-p
        for q in range(1,p):
            d=p-q
            if mode=='zend':
                if p<K+1 or q<max(2,2*K+4-m) or 2*p>m+q-2: continue
                nalpha=0
            else:
                if q<max(1,2*K+4-m) or 2*p>m+q-4: continue
                nalpha=2*d+2
            tau=m-q; tot+=1
            items=[(a,b) for a in range(0,p+1) for b in range(1,e+1) if K<=a+b<=m-1]
            if not items: continue
            rows=[[a for a,b in items],[b for a,b in items],[b*(p-a)+a*(e-b) for a,b in items]]
            ub=[p+K*d, e*min(K+1,1+2*K*d/p), K*e*d]
            if nalpha: rows.append([-(1 if a>=1 else 0) for a,b in items]); ub.append(-nalpha)
            res=linprog(np.zeros(len(items)),A_ub=np.array(rows,float),b_ub=ub,A_eq=np.ones((1,len(items))),b_eq=[tau],bounds=(0,None),method='highs')
            if res.status==0: surv.append((k,m,p,q))
print("K",K,mode,"pairs",len(pairs),"instances",tot,"LP-feasible",len(surv))
print(surv[:80])
