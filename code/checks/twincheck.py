"""Finite certificate for the nonuniform blow-ups. Run with python3 twincheck.py.
Only the standard library is needed. Number +/-j as in the manuscript.
"""
from itertools import product

def check(condition):
    if not condition:
        raise ValueError("check failed")

# R7 from the R7+R7 data in Andrew Butz's v2 census. The pivot has been removed.
rows=[(-2,4),(-6,-7,-8),(2,3),(-5,7,-8),(-4,-5,8),
      (-4,6,-7),(-3,-6,8),(-3,5,7),(-2,3,5),(2,4,6)]
links=[(1,2),(-1,2),(1,3),(-1,3),(-2,-2),(-3,-3)]
extern={1:2,-1:2,2:-4,3:-4,-2:2,-3:2}
# First seven pairs in signed order, then ten clause vertices.
vertices=[v for j in range(2,9) for v in (j,-j)]+list(range(9,19))

def nullweights(x,y):
    a,b,c=-x//2,-y//2,(x+y)//2
    return dict(zip(vertices,(b,a,b,b,a,a,c,b,c,a,a,b,c,c,
                              c,b,c,a,b,c,a,c,a,b)))

def base():
    # (block ID,local vertex), with block ID 0 reserved for external pairs.
    W={(0,v):w for v,w in extern.items()}
    G={v:set() for v in W}
    def edge(x,y):
        check(y!=x and x not in G[y])
        G[x].add(y)
        G[y].add(x)
    for j in (1,2,3):
        edge((0,j),(0,-j))
    for i,(p,q) in enumerate(links,1):
        for v,w in nullweights(extern[p],extern[q]).items():
            W[i,v]=w
            G[i,v]=set()
        for j in range(2,9):
            edge((i,j),(i,-j))
        for j,row in enumerate(rows,9):
            for v in row:
                edge((i,j),(i,v))
        edge((0,p),(i,9))
        edge((0,q),(i,11))
    reached=set()
    stack=[(0,1)]
    while stack:
        x=stack.pop()
        if x not in reached:
            reached.add(x)
            stack.extend(G[x])
    check(len(reached)==len(G)==150 and sum(W.values())==0)
    check(all(len(G[v])==3 and sum(W[x] for x in G[v])==0 for v in G))
    check(all(w%3==2 and abs(w)<=4 for w in W.values()))
    return G,W

def local(cost,mask):
    # Key = tuple of port selection bits, value = (weight, size).
    table={}
    for a in product((-1,0,1),repeat=7):
        literals={i*s for i,s in enumerate(a,2) if s}
        clauses={i for i,r in enumerate(rows,9)
                 if not literals.intersection(r)
                 and not (i==9 and mask[0] or i==11 and mask[1])}
        covered={v for i in clauses for v in rows[i-9]}
        if any(not s and not {i,-i}<=covered for i,s in enumerate(a,2)):
            continue
        key=(9 in clauses,11 in clauses)
        value=(sum(cost[v] for v in literals|clauses),len(literals|clauses))
        if key not in table or value<table[key]:
            table[key]=value
    return table

def add(x,y):
    return (x[0]+y[0],x[1]+y[1])

def optimise(r,t):
    G,W=base()
    check(all((r+t*w)%3==0 for w in W.values()))
    weight={v:(r+t*w)//3 for v,w in W.items()}
    check(min(weight.values())>=1 and sum(weight.values())==50*r)
    check(all(sum(weight[x] for x in G[v])==r for v in G))
    bound=sum(max(weight[i,j],weight[i,-j]) for i,j in G if 1<=j<=8)
    tables={}
    for i in (1,5):
        for mask in product((0,1),repeat=2):
            tables[i,mask]=local({v:weight[i,v] for v in vertices},mask)
    best={}
    for state in product((-1,0,1),repeat=3):
        chosen={j*s for j,s in enumerate(state,1) if s}
        required=frozenset(v for v in extern if not state[abs(v)-1])
        states={required:(sum(weight[0,v] for v in chosen),len(chosen))}
        for i,(p,q) in enumerate(links,1):
            updated={}
            mask=(p in chosen,q in chosen)
            for (a,b),entry in tables[1 if i<=4 else 5,mask].items():
                for need,val in states.items():
                    left=need-{p*a,q*b}
                    score=add(val,entry)
                    if left not in updated or score<updated[left]:
                        updated[left]=score
            states=updated
        best[state]=states[frozenset()]
    optimum=min(best.values())
    conditional=[min(v for s,v in best.items() if s[0]==a)[0] for a in (-1,0,1)]
    print("degree, order, matching bound, (minimum, cardinality), conditional minima:",
          r, sum(weight.values()), bound, optimum, conditional)
    return (bound,optimum,conditional)

if __name__=="__main__":
    check(optimise(3,0)==(45,(47,47),[47,47,47]))
    check(optimise(37,1)==(565,(566,47),[567,566,567]))
    check(optimise(29,-1)==(445,(447,47),[447,448,447]))
    print("PASS")
