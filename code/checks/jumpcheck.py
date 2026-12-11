"""Finite coefficient-slice checks for three inputs, common degree m.

No normalisation, partitions, or conductor formula enter the calculation.
Work directly in a (2m-1)-plane of coefficient space. After pivoting on
the first m powers in simultaneous remainders, use F and tF as the
last two domain basis elements. The residual columns
at each other input G are F-G and t(F-G) mod G, with F the first input.
Compute successive truncated local lengths by sparse exact elimination.
A stationary length proves that this particular slice has that length,
by Nakayama. Testing specific slices is not a genericity proof.

Run with Python 3.10+ and no external packages.
"""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement
from random import Random

def arithmetic(p):
    if p == 2:
        # GF(16) in the basis 1,T,T^2,T^3 modulo T^4 + T + 1.
        def times(a,b):
            result = 0
            for _ in range(4):
                if b & 1:
                    result ^= a
                a <<= 1
                if a & 16:
                    a ^= 19
                b >>= 1
            return result
        table = [[times(a,b) for b in range(16)] for a in range(16)]
        inverses = {a:table[a].index(1) for a in range(1,16)}
        return (lambda a:a%16, lambda a:inverses[a], lambda a,b:a^b,
                lambda a,b:table[a][b], lambda a:a)
    if not p:
        return Fraction, lambda x: 1/x, lambda a,b: a+b, lambda a,b: a*b, lambda a: -a
    return (lambda a:a%p, lambda a:pow(a,-1,p),
            lambda a,b:(a+b)%p, lambda a,b:(a*b)%p, lambda a:(-a)%p)

def trial(m, p, seed):
    from_int, inv, add, mul, neg = arithmetic(p)
    n = 2*m-1
    rng = Random(seed)
    def combine(a, b, scale):
        for key, val in b.items():
            value = add(a.get(key, 0), mul(val, scale))
            if value:
                a[key] = value
            elif key in a:
                del a[key]
    def sub(a,b):
        x = a.copy()
        combine(x,b,neg(1))
        return x
    def product(a,b):
        out = {}
        for l,mul1 in a.items():
            for r,mul2 in b.items():
                key = tuple(sorted(l+r))
                out[key] = add(out.get(key,0),mul(mul1,mul2))
        return {e:x for e,x in out.items() if x}
    def pick():
        return from_int(rng.randint(-9,9))
    # Retain a stable draw sequence and then impose an identity block.
    arrays = [[{(j,):x for j in range(n) if (x:=pick())}
               for _ in range(m)] for _ in range(3)]
    # The first n coefficients are the slice coordinates.
    for j in range(n):
        arrays[j//m][j % m] = {(j,):from_int(1)}
    rows = []
    for other in arrays[1:]:
        v = [sub(a,b) for a,b in zip(arrays[0], other)]
        rows += [(v[i], sub(v[i-1] if i else {}, product(other[i], v[-1])))
                 for i in range(m)]
    equations = [sub(product(a,d),product(b,c)) for (a,b),(c,d) in combinations(rows,2)]
    def key(t):
        return len(t), t
    def length(bound):
        # Truncate at total degree bound. All minors have order at least
        # two, so monomial multipliers through bound-2 exhaust the image.
        pivots = {}
        for deg in range(bound-1):
            for extra in combinations_with_replacement(range(n),deg):
                for equation in equations:
                    row = {tuple(sorted(e+extra)):v for e,v in equation.items()
                           if deg+len(e)<=bound}
                    while row:
                        lead = min(row, key=key)
                        if lead not in pivots:
                            c = inv(row[lead])
                            pivots[lead] = {t:mul(v,c) for t,v in row.items()}
                            break
                        combine(row,pivots[lead],neg(row[lead]))
        from math import comb
        return comb(n+bound,bound)-len(pivots)
    lengths = [1,n+1]
    for degree in range(2,7):
        lengths.append(length(degree))
        if lengths[-1]==lengths[-2]:
            break
    return lengths

if __name__ == "__main__":
    print("field m seed quotient lengths (orders 0,1,...)")
    for m in (2, 3):
        for p, name in ((0, "Q"), (2, "F16"), (3, "F3"), (5, "F5")):
            # Fixed witness slices selected during exploratory runs.
            seed = 13 if (m,p) == (2,3) else 1
            lengths = trial(m,p,seed)
            target = 4*m - (not p or m%p!=0)
            print(name,m,seed,lengths)
            if lengths[-2:] != [target,target]:
                raise ArithmeticError("Witness length differs from prediction")
    # An exceptional slice. Its degree-two length alone exceeds 7.
    negative = trial(2,3,1)
    if negative[2] <= 7:
        raise ArithmeticError("Special-slice control was not detected")
    print("F3 2 1 special slice, through order two", negative[:3])
