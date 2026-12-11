# Zero-rectangle LP from PC's suggestion 2 (shortest-block lemma), sub-case B
import numpy as np, sys
from scipy.optimize import linprog
K=int(sys.argv[1])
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
surv=[];tot=0
for k,m in pairs:
    f=k-m+2; r=f-1
    for l in range(K,k):          # l=|B|>=d(x)>=K
        e=k-l
        for q in range(1,l):      # Q contains x, Hall: l>=q+1
            tau=m-q; t2=2*e-2*r-tau
            if t2<0 or e<f+1+t2 or t2>m-3-K: continue
            tot+=1; d=l-q
            items=[(a,b) for a in range(0,l+1) for b in range(1,e+1) if K<=a+b<=m-1]
            rows=[[a for a,b in items],[b for a,b in items],[b*(l-a)+a*(e-b) for a,b in items],[-(1 if b>=2 else 0) for a,b in items]]
            ub=[l+K*d, e*min(K+1,1+2*K*d/l), K*e*d, -t2]
            res=linprog(np.zeros(len(items)),A_ub=np.array(rows,float),b_ub=ub,A_eq=np.ones((1,len(items))),b_eq=[tau],bounds=(0,None),method='highs')
            if res.status==0: surv.append((k,m,l,q,t2))
print("K",K,"instances",tot,"feasible",len(surv)); print(surv[:60])
