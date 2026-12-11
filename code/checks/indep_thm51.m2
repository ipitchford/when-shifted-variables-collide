-- Independent check (lead's own code, Macaulay2): Theorem 5.1 on small degree lists.
-- For monic F_i of degrees d_i with generic coefficients, compare the (s+1)-minors of the
-- coefficient Jacobian J of the product with the (s+1)-minors of the simultaneous
-- remainder matrix C_{s+1}; test radicality and codimension N-s; over QQ, ZZ/2, ZZ/3.
chk51 = (kk, ds, s) -> (
    N := sum ds; k := #ds;
    vsym := flatten apply(k, i -> apply(ds#i, j -> a_(i,j)));
    R := kk[t, vsym];
    F := apply(k, i -> t^(ds#i) + sum(ds#i, j -> a_(i,j)*t^j));
    vs := flatten apply(k, i -> apply(ds#i, j -> a_(i,j)));
    P := product F;
    cP := apply(N, d -> (coefficients(P, Variables=>{t}, Monomials=>{t^d}))_1_(0,0));
    Jm := matrix apply(cP, c -> apply(vs, v -> diff(v, c)));
    Crows := flatten apply(k, i -> (
        G := ideal(F#i);
        apply(ds#i, deg -> apply(s+1, c -> (coefficients((t^c) % G, Variables=>{t}, Monomials=>{t^deg}))_1_(0,0)))));
    Cm := matrix Crows;
    IJ := minors(s+1, Jm); IC := minors(s+1, Cm);
    S := kk[vs];
    phi := map(S, R, {0_S} | gens S);
    IJ = phi IJ; IC = phi IC;
    (IJ == IC, codim IC == N - s, radical IC == IC)
);
for kk in {QQ, ZZ/2, ZZ/3} do (
  for case in {({1,1,1},1), ({1,1,1},2), ({2,1,1},2), ({2,1,1},3), ({2,2,1},2), ({2,2,1},3), ({2,2,1},4), ({2,2,2},3), ({3,1,1},3), ({3,2,1},3), ({3,2,1},4)} do (
    << toString kk << " degrees " << toString case#0 << " s=" << case#1 << " (J==C, codim N-s, radical): " << toString chk51(kk, case#0, case#1) << endl;
  ));
exit 0
