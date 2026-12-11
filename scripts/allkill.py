import subprocess,sys,ast
K=int(sys.argv[1])
def run(script,*a):
    out=subprocess.run(["python3",script,str(K),*a],capture_output=True,text=True).stdout.splitlines()
    return out
# reuse generators: patch to dump full lists
def surv(script,*a):
    src=open(script).read().replace("print(surv[:80])","print(repr(surv))").replace("print(surv[:60])","print(repr(surv))")
    open("_tmp.py","w").write(src)
    o=subprocess.run(["python3","_tmp.py",str(K),*a],capture_output=True,text=True).stdout.splitlines()
    return ast.literal_eval(o[-1])
bad=[]
for (k,m,p,q) in surv("ep2.py","zend"):
    if not (p==K+1 and q==2 and m==2*K+2): bad.append(("zend",k,m,p,q))
for (k,m,p,q) in surv("ep2.py","A"):
    f=k-m+2; r=p-q+2; c=m-2*p+q-4
    N_ok = 2*K*r <= (K+1)*(m-2-f)-K*q+min(K*f,2*r)
    ok = (c<2 and not N_ok) or (p==K and q==1 and m==2*K+5 and f>=5 and not N_ok)
    if not ok: bad.append(("A",k,m,p,q))
for (k,m,l,q,t2) in surv("zr.py"):
    r=k-m+1; n=l-q+1
    if l==K: ok = t2<=q+1 or (q==1 and t2==3 and r>=5) or (q==1 and t2==4 and r>=8 and K>=13)
    elif t2==0: ok=(K+1)*r>l+3*n-K
    elif t2==1: ok=(K+1)*(r-1)>l+3*n-K and K*r>=3*K+2*n and 4*n<K*(K-1)
    else: ok=(q==1 and l-K in (1,2) and t2==2 and r>=6 and K>=12)
    if not ok: bad.append(("B",k,m,l,q,t2))
print("K",K,"UNKILLED:",bad)
