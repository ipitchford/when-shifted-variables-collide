"""Export exact simplex relation and expanded graphs with independently testable feasible witnesses."""
from twincheck import base, links, rows
from itertools import permutations,product
from functools import lru_cache
import json

def relation(n=5):
    # u_i=0 denotes the missing vertex. Remaining exponents are u_i-1.
    return [[(-1)**sum(v>w for i,v in enumerate(u) for w in u[i+1:]),*u] for u in permutations(range(n))]

def make(r):
    graph,W=base()
    t=(0,1,-1)[r%3]
    members={}
    index=0
    for v in sorted(W):
        k=(r+t*W[v])//3
        members[v]=list(range(index,index+k))
        index+=k
    nodes=[set() for _ in range(index)]
    for v in graph:
        for u in graph[v]:
            for i in members[v]:nodes[i].update(members[u])
    assert index==50*r and all(len(e)==r for e in nodes)
    edges=[[i,j] for i,N in enumerate(nodes) for j in sorted(N) if i<j]
    M=[]; hit=set()
    for i,j in sorted(graph):
        if 1<=j<=8:
            for a,b in zip(members[i,j],members[i,-j]):
                M.append([a,b]);hit.update([a,b])
    for a,b in edges:
        if a not in hit and b not in hit:
            M.append([a,b]); hit.update([a,b])
    # Reconstruct a minimum independent dominating set by retaining the actual selections.
    @lru_cache(None)
    def private(b,mask):
        best={}
        for signs in product((-1,0,1),repeat=7):
            active={j*a for j,a in enumerate(signs,2) if a}
            clauses={j for j,row in enumerate(rows,9) if not active.intersection(row)
                     and not (j==9 and mask[0] or j==11 and mask[1])}
            covered={v for j in clauses for v in rows[j-9]}
            if any(a==0 and not {j,-j}<=covered for j,a in enumerate(signs,2)):continue
            key=frozenset(p for p,j in zip(links[b-1],(9,11)) if j in clauses)
            ids=[i for j in sorted(active|clauses) for i in members[b,j]]
            if key not in best or len(ids)<len(best[key]):best[key]=ids
        return best
    answers=[]
    for c in product((-1,0,1),repeat=3):
        ext={j*a for j,a in enumerate(c,1) if a}
        need=frozenset(j*e for j,a in enumerate(c,1) if not a for e in (-1,1))
        states={need:[v for j in sorted(ext) for v in members[0,j]]}
        for b,pq in enumerate(links,1):
            nxt={}
            for S,ids in states.items():
                for key,add in private(b,tuple(p in ext for p in pq)).items():
                    U=S-key
                    if U not in nxt or len(nxt[U])>len(ids)+len(add):nxt[U]=ids+add
            states=nxt
        if frozenset() in states:answers.append(states[frozenset()])
    chosen=sorted(min(answers,key=len))
    assert len(chosen)=={3:47,29:447,37:566}[r] and len(chosen)>len(M)
    return dict(degree=r,order=index,edges=edges,independent_dominating_set=chosen,maximal_matching=M)

def validate(record):
    r,n=record['degree'],record['order']
    adj=[set() for _ in range(n)]
    for a,b in record['edges']:
        assert 0<=a<b<n and b not in adj[a]
        adj[a].add(b);adj[b].add(a)
    assert all(len(e)==r for e in adj)
    reached=set();stack=[0]
    while stack:
        v=stack.pop()
        if v in reached:continue
        reached.add(v);stack.extend(adj[v])
    assert len(reached)==n
    M=record['maximal_matching']
    ends={v for e in M for v in e}
    assert len(ends)==2*len(M) and all(b in adj[a] for a,b in M)
    assert all(i in ends or adj[i]<=ends for i in range(n))
    S=set(record['independent_dominating_set'])
    assert len(S)==len(record['independent_dominating_set'])
    assert all(bool(e&S)==(v not in S) for v,e in enumerate(adj))
if __name__=='__main__':
    records=[make(r) for r in (3,29,37)]
    for rec in records:validate(rec)
    print(json.dumps(dict(sign_and_exponents=relation(),graphs=records),separators=(',',':')))
