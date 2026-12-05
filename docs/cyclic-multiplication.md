# Tripod arithmetic: cyclic multiplication research

Status: experimental candidate, 2026-12-05. The sign table follows the user's explicit proposal; commutativity, ordinary magnitude multiplication and absorbing zero are provisional completion choices. The existing symmetric cancellation addition is unchanged. No Rust API or packed format is finalized.

## 1. Exact definition

Use the carrier X and addition from [cancellation-models.md](cancellation-models.md). P, N, T denote positive, negative, pleccative. For a,b>0 define `a_s * b_t = (ab)_{m(s,t)}`. Zero absorbs on both sides. Here is m, with rows and columns in P,N,T order:

| * | P | N | T |
|---|---|---|---|
| P | P | N | P |
| N | N | P | T |
| T | P | T | N |

This is cyclic dominance on distinct signs, but not the usual rock-paper-scissors magma: the diagonal entries differ. The embedded ordinary real line retains its arithmetic, but its positive unit is not a global unit.

## 2. Exact properties and counterexamples

- Closure, commutativity, zero absorption, no nonzero zero divisors and `|xy|=|x||y|` follow directly from the table and the real magnitude product.
- No global multiplicative identity exists. An identity must preserve magnitudes, so its radius must be 1; none of the three rows is the identity map. In particular `P(1)*T(5)=P(5)`.
- Associativity fails already at unit radii: `(P*N)*T=T`, but `P*(N*T)=P`. For any positive radii both parenthesizations have the same radius abc, so the sign table is a complete criterion for associativity for every real magnitude. All triples containing zero agree.
- Power associativity fails: `((T*T)*T)*T=N` but `(T*T)*(T*T)=P`. Thus a power operation must specify a parenthesization. Python checks all binary tree shapes up to 12 identical T leaves by dynamic programming. For seven T units all three signs are possible.
- Positive scalar scaling `scale(k,x)` is distinct from multiplication by `P(k)` when x is pleccative. The former preserves the ray and distributes over addition; the latter merges rays.

### 2.1 A useful exact distributivity criterion

For fixed nonzero multiplier a_s, let f_s(t)=m(s,t). If f_s is a permutation of the three signs, it preserves equality and inequality of signs. Since positive scaling by a preserves comparisons and differences, the definition of addition shows `a_s*(x⊕y)=(a_s*x)⊕(a_s*y)` in every case. Conversely if two distinct signs u,v map to the same sign w, take x=1_u, y=1_v. The left side is zero and the right side is `(2a)_w`, a contradiction. Consequently a fixed multiplier distributes over addition exactly when its sign row is a permutation (zero also distributes trivially). By commutativity this holds on both sides.

In the user's table, N swaps P and N and fixes T; T swaps N and T and fixes P. Both rows are permutations. P maps T to P, fixes P and N, and is not a permutation. Therefore N and T multipliers distribute; P multipliers do not. Example: `P*(P⊕T)=0`, but `(P*P)⊕(P*T)=P(2)`. This is an exact real-arithmetic statement, not a floating-point test result.

## 3. Division as solving an equation, not a universal inverse

Given nonzero b_s and target c_u, solve `b_s*x=c_u` by dividing the magnitude c/b and finding every sign t such that m(s,t)=u. For a nonzero divisor and zero target the sole solution is zero (no zero divisors). Division by zero is undefined as a single-valued operation: 0*x=0 for all x and 0*x=y has no solution for nonzero y.

- Divisor N or T: one solution for every target. Their sign actions are involutions, so the same sign transformation undoes the first, with reciprocal radius. For example `T(3)*T(4)=N(12)` and solving `T(3)*x=N(12)` uniquely yields T(4).
- Divisor P: a negative target has one solution, a positive target two, and a pleccative target none. Example `P(2)*x=P(8)` has P(4) and T(4) as solutions. Do not return one arbitrarily.
- An API should expose `solve_mul` returning zero, one, or two solutions (or all for zero/zero), and a separate partial `try_div` if desired. Do not use ordinary multiplicative-inverse notation without defining a different structure.

Subtraction also needs a solution set. For nonzero a_s, solve `a_s ⊕ x = b_t`: if t differs from s and b>0, x=(a+b)_t uniquely; on the same ray with b>a, x=(b-a)_s uniquely; b=a gives x=0; for 0<b<a, x=(a-b) on either other ray. For a zero target, the two opposite rays at radius a are solutions. When the known addend is zero the target itself is the solution.

## 4. Exhaustive comparison of candidate multiplications

Restrict to commutative sign tables extending ordinary real sign multiplication and keeping magnitudes multiplicative for nonzero sign outputs. Three entries (PT, NT, TT) remain free. There are 3^3=27 tables with only nonzero outputs, or 4^3=64 if an output may be zero (then magnitude is discarded, and zero is absorbing). `check_multiplication.py` enumerates each table and every ordered nonzero sign triple. All cases involving zero are automatically associative. This is an exhaustive proof by finite computation within the declared family; the search does not cover arbitrary magnitude-dependent or noncommutative operations.

Of 27 tables, four are associative, only one has P as global identity: (T,T,T). Allowing zero outputs adds three associative tables, only one of which also has a unit: (T,T,0). These two unital possibilities can also be derived: PT=T by identity, N^2=P forces multiplication by N to be an involution swapping P and N and fixing T, so NT=T. Associativity then gives N*(TT)=TT, hence TT=T or 0. Each table is associative by direct finite check. Neither can be fully distributive (see earlier obstruction theorem).

No table gives unique division by every nonzero sign. Proof: for P and N rows to be permutations of P,N,T, both must have T in their last column, contradicting injectivity of the T column. Allowing zero outputs cannot fix that while requiring a unique solution for every nonzero target. Moreover a fourth sign alone cannot make P an identity while retaining PT=P. A four-state cyclic group can realize T^2=N, but must change PT to T and NT to a fourth state. This corrects the earlier informal suggestion about adding a sign.

The user's table is retained as the main research candidate, not a final standard. The two unital alternatives are controls.

## 5. Associative composition despite nonassociative multiplication

For unit signs define maps on the three rays: P=(P,N,P), N=(N,P,T), T=(P,T,N), listing images of P,N,T. N and T generate all six permutations because they are adjacent transpositions. P identifies two states and preserves the third. Conjugating P by permutations can send any one chosen state to any different state while fixing the remaining two. Every map on three states is a composition of such merges and a permutation: choose a representative from each nonempty fiber, merge the remaining elements into their representative, then extend the bijection from representatives to target values to a permutation of all states. Therefore these operations generate all 3^3=27 sign transformations. The Python breadth-first search confirms 6 bijections, 18 two-image maps and 3 constants, with a shortest word of length at most 5 for each.

Composition of these functions is associative even though the numerical multiplication isn't. A sequence of sign multiplications can therefore be represented as one function (27 possibilities, 5 bits) and composed in sequence order; magnitude factors multiply separately, for nonzero multipliers. Zero can be handled separately as the constant zero map. This must not be confused with multiplying the factors as pleccative numbers; e.g. N applied twice is the identity map, whereas multiplication by N*N=P is not. Composition has no general commutativity, and reordering factors as transformations is invalid.

Known context: this is the full transformation monoid on three elements, not a novel theorem about monoids. The project's table gives a concrete connection to finite-state computation, including reversible state permutations and irreversible merges. A potential experiment is to compare sequential versus composed execution for repeated fixed-sign transformations and compare against an ordinary table-driven finite-state machine. No speed or memory advantage over that baseline is demonstrated; 5 bits encodes a map, not an arbitrary numerical expression or its magnitude. See [GAP reference, Transformations, FullTransformationSemigroup](https://docs.gap-system.org/doc/ref/chap53.html).

## 6. Geometry and research next steps

The domain is still the metric tripod. It can be drawn in a plane (three rays separated by 120 degrees); no three-dimensional representation is necessary, and ordinary Euclidean distance between distinct rays is not its intrinsic path metric. A continuous curve changing rays must pass through zero; a map from a real interval into the tripod can be described by a radius function and a branch label, with branch changes permitted only at radius zero. A usual coordinate derivative cannot be assumed at a branch junction. Multiplication with a fixed nonzero sign is continuous in the tripod metric: permutations scale distances by the magnitude; P merges rays and is Lipschitz with that same factor. The real line is only one pair of rays. A graph of a real-input function into the tripod can be drawn in 3D using the input as a separate coordinate, without treating the tripod itself as 3D.

Related work: [Basrak, Limit Theorems for the Inductive Mean on Metric Trees, 2010](https://www.cambridge.org/core/journals/journal-of-applied-probability/article/limit-theorems-for-the-inductive-mean-on-metric-trees/02B7B57301B820993FC81BBF3EB179FF) concerns the tree-valued statistical setting, not this proposed multiplication. The project has not established novelty of its exact combined operations. Future work: compare with standard finite-state machines, study curve/optimization semantics using the existing metric, and test numerical encoding separately from algebra. Python serves as reference experiment; Rust and formal Lean verification remain deferred until the specification is stable.

## 7. Reproduction

Run `python3 experiments/check_multiplication.py`. Results in `experiments/multiplication-results.txt`. Tests use exact integer magnitudes 1 through 4 plus zero (2,197 ordered triples). The sign table enumeration and transformation closure are exhaustive in their finite domains; magnitude checks are bounded regression tests, supplemented by the general proofs above. No floating-point performance measurements or Lean checks have been run.
