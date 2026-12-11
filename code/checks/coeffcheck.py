"""Compare ranks via full multiplication columns, simultaneous remainders and Euclidean lcm."""
from itertools import product
from collections import Counter

def trim(a):
    while a and not a[-1]: a.pop()
    return a

def mul(a,b,p):
    out=[0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):out[i+j]=(out[i+j]+u*v)%p
    return trim(out)

def div(a,b,p):
    a=a.copy();result=[0]*max(0,len(a)-len(b)+1)
    while len(a)>=len(b):
        i=len(a)-len(b); c=a[-1]*pow(b[-1],-1,p)%p
        result[i]=c
        for j,v in enumerate(b):a[i+j]=(a[i+j]-c*v)%p
        trim(a)
    return trim(result),a

def lcm(a,b,p):
    u,v=a,b
    while v:u,v=v,div(u,v,p)[1]
    q,r=div(a,u,p)
    assert not r
    return mul(q,b,p)

def rank(a,p):
    piv={}
    for v in a:
        for j in range(len(v)):
            if not v[j]:continue
            if j not in piv:
                piv[j]=[x*pow(v[j],-1,p)%p for x in v];break
            v=[(x-v[j]*y)%p for x,y in zip(v,piv[j])]
    return len(piv)

def check(d,p):
    N=sum(d); hist=Counter()
    for c in product(range(p),repeat=N):
        f=[]; h=[1]
        for b in d:
            a=list(c[:b])+[1];c=c[b:];f.append(a)
            h=lcm(h,a,p)
        rho=len(h)-1
        J=[]
        for i,b in enumerate(d):
            a=[1]
            for j,g in enumerate(f):
                if i!=j:a=mul(a,g,p)
            for j in range(b):J.append([0]*j+a+[0]*(b-1-j))
        assert rank(J,p)==rho
        C=[]
        for j in range(N):
            v=[]
            for g in f:
                w=div([0]*j+[1],g,p)[1]
                v+=w+[0]*(len(g)-1-len(w))
            C.append(v)
            assert rank(C,p)==min(rho,j+1)
        hist[rho]+=1
    assert sum(hist.values())==p**N
    print(p,d,sorted(hist.items()))
    return p**N
if __name__=='__main__':
    dims=[(2,2),(2,1,1),(2,2,1),(1,1,1),(3,2),(1,1,1,1),(2,3,1)]
    print("all tuples:",sum(check(d,p) for d in dims for p in (2,3,5)))
