-- Generator degrees of the proper-partition ideals L_s(G) for G = complement of C_n
-- (vertices 0..n-1, non-edges {i,i+1}). L_s = intersection over proper s-partitions of
-- the linear primes (x_i - x_j : i,j in the same part).
setPartitions = (S, s) -> (
    if #S == 0 then return (if s == 0 then {{}} else {});
    v := first S; rest := drop(S, 1);
    out := {};
    for P in setPartitions(rest, s) do
        for i from 0 to #P - 1 do out = append(out, replace(i, prepend(v, P#i), P));
    for P in setPartitions(rest, s - 1) do out = append(out, prepend({v}, P));
    out);
antihole = (n, kk, s) -> (
    R := kk[x_0..x_(n-1)];
    nonadj := (i, j) -> (abs(i - j) == 1 or abs(i - j) == n - 1);
    parts := select(setPartitions(toList(0..n-1), s), P -> all(P, B -> all(subsets(B, 2), e -> nonadj(e#0, e#1))));
    if #parts == 0 then return "unit ideal (no proper partitions)";
    I := intersect apply(parts, P -> ideal flatten apply(P, B -> apply(drop(B, 1), j -> x_(B#0) - x_j)));
    (#parts, sort unique flatten degrees mingens I, codim I, pdim(R^1/I)));
for n in {6, 8} do for kk in {QQ, ZZ/2, ZZ/3} do for s from n//2 to n-1 do
    << "n=" << n << " " << toString kk << " s=" << s << " (proper partitions, generator degrees, codim, pdim): " << toString antihole(n, kk, s) << endl;
exit 0
