import sys
for kap in [12,13,14]:
    alive=[]
    for k in range(2*kap+1,4*kap-4):
        for m in range(kap+2,k):
            if 2*k>3*m-3: continue
            if m<=k-kap+1:
                if 2*m*(k-kap)>k*(k-1): continue
            else:
                lhs=m*kap*(k-kap)-((kap+1)*k-kap*m)*(m+kap-k-1)
                if 2*lhs>kap*k*(k-1): continue
            alive.append((k,m))
    ks=sorted(set(a for a,b in alive))
    print(kap,len(alive),"k range",ks[0] if ks else None,ks[-1] if ks else None, "k/kap max",ks[-1]/kap if ks else None)
    print(alive)
