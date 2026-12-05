# Powers, roots and equations on the cyclic tripod

Research draft D004, 2026-12-05. Uses the unchanged symmetric cancellation addition and cyclic multiplication of D002. P, N and T are the three signs and O is zero. All proofs concern exact arithmetic, not a packed floating-point format. The conventions below are provisional.

## 1. Squares and cubes

For r>0, the square of P(r) or N(r) is P(r²), while the square of T(r) is N(r²). The cube `(x*x)*x` has the original sign and magnitude r³ for all three signs: PP=P, NN=P and PN=N, TT=N and NT=T. Commutativity means the two cube trees agree. O maps to O in both cases.

| Nonzero target | Square-root solution set | Cube-root solution set |
|---|---|---|
| P(a) | P(sqrt(a)), N(sqrt(a)) | P(cbrt(a)) |
| N(a) | T(sqrt(a)) | N(cbrt(a)) |
| T(a) | empty | T(cbrt(a)) |

Zero has exactly one square or cube root, zero, because magnitudes multiply and no product of nonzero elements is zero. Square root is a relation, not a total single-valued operation; cube root is a continuous bijection inverse. For example T(3)*T(3)=N(9), and N(9)*T(3)=T(27).

## 2. Higher powers: explicitly choose an expression tree

For x=T(2), `((x*x)*x)*x=N(16)` but `(x*x)*(x*x)=P(16)`. Hence ordinary exponentiation laws do not hold. Repeated squaring cannot silently replace sequential multiplication. All trees with n copies of a nonzero x have magnitude |x|^n, by induction using multiplicative magnitudes; the sign can differ. This is the absence of power associativity (background: https://ncatlab.org/nlab/show/power-associative%2Balgebra ).

Two deliberately different definitions:

- Left power L_1(x)=x and L_(n+1)(x)=L_n(x)*x. For positive integer n, its sign is the original sign for odd n, P for even n on P or N, and N for even n on T. Proof: P always remains P, multiplication by N alternates N/P, multiplication by T alternates T/N. Zero maps to zero. Thus every odd left power is a bijection, with unique odd root of the same sign and real radius a^(1/n); even left powers have exactly the square-root sign pattern, with radius a^(1/n).
- All-tree powers A_n(s), the set of signs realizable by any full binary tree of n copies of sign s. A_1(s)={s}, and A_n(s)=union over k=1..n-1 of {m(u,v): u in A_k(s), v in A_(n-k)(s)}. Proof: the root of any full binary tree splits it into k and n-k leaves, and every pair of such trees can be joined. For P and N all trees remain in ordinary real arithmetic, so the result is unique. For T the exact first sets are:

| n | 1 | 2 | 3 | 4 | 5 | 6 | 7 onward |
|---|---|---|---|---|---|---|---|
| A_n(T) | T | N | T | P,N | P,T | P,N | P,N,T |

The recurrence gives the first seven entries by finite evaluation. If A_n(T) contains all three, attaching a single T leaf maps them by the permutation m(T,.) to all three again. Thus the last entry is proven for every n>=7, not just tested. In particular, any nonzero target sign is possible for an all-tree T power of degree >=7, with the unique positive magnitude a^(1/n) for that input. An all-tree root means an input that can produce the target in at least one grouping, not a root for every grouping. The root relation must identify the chosen power convention.

Exponent zero is intentionally not defined globally: P(1) is not a multiplicative identity on X. Negative exponents and fractional exponents are not adopted; division is a solution relation and square roots can be absent or multiple. Do not assume x^(a+b)=x^a*x^b. For example L_4(T(1))=N(1), whereas L_2(T(1))*L_2(T(1))=P(1).

## 3. Basic equation solving and safe rewriting

We solve for the entire preimage, not a preferred sign. For a known nonzero a_s, the solutions of a_s + x = b_t are:

- target O: the two other signs with radius a;
- t != s, b>0: b+a on t;
- t=s, b>a: b-a on s;
- t=s, b=a: O;
- t=s, 0<b<a: a-b on either other sign.

For a known zero addend, x is the target. These cases exhaust zero, equal and differing signs and all magnitude comparisons, directly from the definition. Multiplication equations use the row preimage of the target sign and divide magnitudes by the known nonzero magnitude. A zero multiplier yields every x for zero target and none otherwise. N and T multipliers give unique solutions, P may give two or none. See D002. An additive or multiplicative inverse symbol cannot silently discard alternatives.

Rewriting with reassociation, ordinary transposition, cancellation of a noninjective map, or unrestricted distribution is invalid. Applying an injective map to both sides is equivalence; applying a noninjective map only implies the transformed equality. For example, P(1)*x=P(1)*y holds at x=P(1), y=T(1) even though x != y. Multiplication by a nonzero N or T is reversible and distributes; ordinary positive *scalar scaling* is also reversible and distributes, unlike multiplication by P(a) on the tripod. Preserve the expression tree. Commutativity allows swapping children, not arbitrary regrouping.

## 4. A constructive equation-solving theorem

For a fully parenthesized expression E built from one variable x, exact constants, addition and multiplication (including explicit positive integer power trees), fix a nonzero input sign s and write x=s(r), r>0. Then E can be described by finitely many pieces, each with a fixed output sign or O, a real polynomial for its radius, and a domain cut out by polynomial equalities/inequalities in r. Proof by structural induction:

- A variable has radius r; a constant has its constant radius and sign.
- For a product, intersect the two pieces' domains. Apply the finite sign table and multiply radii, or return O if either is zero.
- For a sum, intersect domains. Zero is identity; same signs add radii. For different signs, split by a(r)>b(r), a(r)<b(r) and equality. The radius is respectively a-b, b-a or zero, with the corresponding sign.

To solve E(x)=F(x), do this for each of the three input signs, intersect pairs of domains with equal output sign, and impose equality of the radius polynomials. Handle x=O separately by direct evaluation. This is exact and complete as a mathematical construction: each input has one well-defined evaluation, and every included solution meets both output tests. It produces univariate semialgebraic solution sets, i.e. finite unions of points and intervals, which may be empty or unbounded. See https://mathworld.wolfram.com/SemialgebraicSet.html for background. With rational/algebraic constants, real polynomial root isolation and sign analysis give a terminating exact algorithm in principle; arbitrary noncomputable real constants do not imply an effective implementation. Branch splitting can grow rapidly; no complexity advantage is claimed. General division relations, transcendental functions and multiple unknowns are outside the reference solver's current scope.

### Worked examples

- `P(5)+x=P(2)` gives N(3) or T(3).
- `P(2)*x=P(8)` gives P(4) or T(4).
- `x*x+x=O` gives O, N(1), T(1). On P, the radius r²+r never vanishes for r>0; on N and T distinct signs cancel exactly when r²=r, i.e. r=1.
- `x*x+x=P(2)` gives P(1), N(2). On P solve r²+r=2, on N require r²>r and solve r²-r=2, on T the output can only be N, T or O.
- `x*x+x=P(1)` gives P((sqrt(5)-1)/2), N((sqrt(5)+1)/2), illustrating exact irrational roots.
- `x*x+x=N(1/4)` gives N(1/2) and T((1+sqrt(2))/2), from distinct polynomial cases.
- `P(1)*x=x` gives every P and N point plus O, but no nonzero T. `O*x=O` gives the entire tripod. A finite list alone cannot represent the general solution set.

## 5. Reference experiment and limits

`python3 experiments/check_equations.py` requires SymPy (tested with 1.14.0). It implements symbolic branch splitting for the above grammar, using exact real set operations, polynomial equations and inequalities. It is a research prototype, not a certified general root-isolation engine: SymPy may return unevaluated sets or fail on harder inputs. The mathematical completeness statement applies to the construction, not to every library call. The script exercises 12 symbolic equations, 588 exact rational solution-membership comparisons, and 120 left-power checks, plus the finite all-tree recurrence and piece evaluations. See `experiments/equation-results.txt`. No Lean verification or Rust implementation yet. No novelty or practical speed advantage established. Prioritize explicit power and root semantics and solution sets in any future API.
