# Cancellation models: comparative specification

Status: research draft, 2026-12-05. The two alternatives are proposed by this project; the original meme is inspiration, not a verified full axiom system. All arithmetic below is exact over real numbers unless explicitly stated. P, N, T mean positive, negative, pleccative.

## 1. Shared requirements and the obstruction

We want a common zero, distinct nonzero unit elements P(1), N(1), T(1), an embedding of the usual real line, and ordinary addition on that line. The full pairwise cancellation hypothesis is `S(a) + U(a) = 0` for all distinct signs S, U and a > 0.

**Theorem 1 (no associative pairwise cancellation).** In any associative operation with identity 0, if p+n=0 and n+t=0, then p=p+0=p+(n+t)=(p+n)+t=0+t=t. Thus p and t cannot be distinct. This requires no commutativity or multiplication. Any associative model retaining the three distinct signs must reject at least one cancellation rule.

## 2. Model A: symmetric cancellation on a tripod

### 2.1 Carrier and arithmetic

The carrier is X = {0} union {(s,a): s in {P,N,T}, a > 0}. Only one nonzero direction can be present. Write a_s for (s,a). There is one canonical zero.

Define `x ⊕ y` by the following exhaustive cases:

- `0 ⊕ x = x ⊕ 0 = x`.
- Same sign: `a_s ⊕ b_s = (a+b)_s`.
- Different signs and a>b: `(a-b)_s`.
- Different signs and b>a: `(b-a)_u`.
- Different signs and a=b: `0`.

The ordinary real embedding is r -> P(r) for r>0, N(-r) for r<0, and 0 otherwise. Its image is closed under ⊕, which agrees with real addition. This model reproduces the previously discussed illustrative calculation `P(4) ⊕ T(11) = T(7)`, then `T(7) ⊕ T(5) = T(12)`, then `T(12) ⊕ P(2) = T(10)`. It is a proposed reconstruction, not an attribution of a complete definition to the screenshot's author.

### 2.2 Proven properties

- Closure and uniqueness of output follow from exhaustive mutually exclusive cases.
- Commutativity follows because exchanging the arguments preserves same-sign sums and the larger magnitude with its original sign.
- Zero is a two-sided identity by definition.
- Non-associativity follows from Theorem 1. Explicitly `(P(1) ⊕ N(1)) ⊕ T(1) = T(1)` but `P(1) ⊕ (N(1) ⊕ T(1)) = P(1)`.
- Cancellation law fails: `P(1) ⊕ N(1) = P(1) ⊕ T(1)` although N(1) != T(1). Translation need not be injective.
- Every nonzero x has exactly two additive opposites: the equal magnitude on either other ray. The same-sign sum is strictly positive; differing magnitudes leave a nonzero remainder. Hence subtraction is not a unique inverse operation.
- For a positive scalar k, let k a_s = (ka)_s, and let 0x=0. Then k(x⊕y)=kx⊕ky for k>=0: scaling preserves the magnitude comparison, sum and difference (k=0 separately). Also (k+l)x=kx⊕lx for nonnegative k,l, and scalar compositions agree with real multiplication.
- The magnitude obeys |x⊕y| <= |x|+|y|, directly from the sum/difference definition.

**Theorem 2 (no ordinary distributive multiplication).** Assume there is a multiplication with 1=P(1) as two-sided unit, 0 as absorbing element, ordinary real multiplication on the real embedding, and distributivity over ⊕ on both sides. Write p=P(1), n=N(1), t=T(1). Set v=n*t. Left distribution applied to p⊕t=0 and n⊕t=0 gives n⊕v=0 and p⊕v=0, respectively (n*p=n, n*n=p). The only common opposite of n and p is t, so n*t=t. Right distribution applied to (p⊕n)*t gives 0=t⊕t=T(2), a contradiction. Thus no such multiplication exists, even without requiring multiplication to be associative or commutative. Multiplication, division, powers, and roots are deliberately not specified for this model. One can investigate weakened multiplication axioms separately; they must not be advertised as ring arithmetic.

### 2.3 Geometry and a well-defined aggregate

Define d(x,y) = |a-b| when the points lie on the same ray, a+b when they lie on different rays, and d(0,x)=|x|. This is the ordinary path-length metric of a three-ray tree: the unique simple path travels directly along one ray or via the origin. Triangle inequality follows because a walk via a third point cannot be shorter than the unique direct path. The operation ⊕ is twice the geodesic midpoint (scaling the midpoint along its ray). For equal signs the midpoint radius is (a+b)/2, and on different signs it is |a-b|/2 along the larger ray or zero. This proves the claim in all cases.

For an unordered batch of weighted points x_i with weights w_i >=0 and total weight W>0, define a squared-distance mean as the minimizer of sum_i w_i*d(z,x_i)^2. Let M_s=sum of w_i*|x_i| on ray s, and M=sum_s M_s. On ray s at radius r>=0 the objective is C+W*r^2-2r*(2M_s-M) with C independent of s. Its minimum is at r_s=max(0,(2M_s-M)/W). At most one ray has 2M_s>M, because the nonnegative masses sum to M. If none does, the unique minimizing point is 0; otherwise it is the positive r_s on that ray. This supplies a deterministic, permutation-invariant batch mean. It is not a repeated application of ⊕. For two unit weights it is precisely the midpoint.

Implementation suggestion: accumulate W and the three M_s independently, then finalize once. The accumulator itself is associative and commutative under componentwise addition in exact arithmetic, so parallel reduction is mathematically well defined. Floating point rounding is a separate issue. For P(1), N(1), T(1) the batch mean is zero even though some binary folds return a unit. A batch of points can also be aggregated without division by returning W times this mean, but that aggregate is not an associative binary operator on X.

### 2.4 Research connection and limitation

A three-ray metric tree is commonly called a 3-spider, a special case of an open book. Hotz et al. study statistical means and limiting distributions on open books, including sticky means at the common spine; the geometry is not new. See [Hotz et al., Sticky central limit theorems on open books (2012 preprint; 2013 journal)](https://arxiv.org/abs/1202.4267) and [Sticky flavors (2026)](https://link.springer.com/article/10.1007/s10463-026-01008-4). The second paper's abstract/page discusses links to BHV tree space. The algebraic definition and proofs above are supplied here independently. Potential use: compact encoding of a branch and distance and explicit tree statistics. No novelty, performance advantage, or new application is established.

## 3. Model B: independent pleccative direction, no forced cancellation

### 3.1 Carrier and arithmetic

Keep real positive/negative exactly as before, but allow a pleccative coefficient as a separate component: Y=R^2. Write (a,b)=a+b*t, with p=(1,0), n=(-1,0), t=(0,1). Add componentwise: (a,b)+(c,d)=(a+c,b+d); zero=(0,0). Negation is (-a,-b). For example p+t=(1,1), n+t=(-1,1), and p+n=0. The additive inverse of t is -t, not p or n. Therefore the carrier has mixed values and both directions of the pleccative component, not exactly three exclusive rays. This is a deliberate tradeoff, not a claim that the meme originally allowed mixed values.

### 3.2 Proven properties

Closure, additive associativity, commutativity, identity, and inverse follow componentwise from real addition. Cancellation follows by adding the additive inverse of the common term. Subtraction is uniquely defined by addition of the inverse. The real embedding r -> (r,0) is injective. Scalar multiplication is componentwise and obeys the real vector-space axioms componentwise.

### 3.3 Candidate multiplication family (not yet selected)

For a real constant q, impose t^2=q and define `(a,b)*(c,d)=(ac+qbd,ad+bc)`. This is the quotient algebra R[T]/(T^2-q): monic polynomial division gives unique representatives of degree <2, and ring properties descend from polynomial arithmetic. Hence multiplication is associative, commutative, distributive with unit (1,0). Real embedding preserves multiplication. Direct multiplication by the conjugate gives `(a,b)*(a,-b)=(a^2-qb^2,0)`. If D=a^2-qb^2 !=0, inverse is `(a/D,-b/D)`. If D=0 and the input is nonzero, its conjugate is also nonzero and their product is zero, so it has no inverse. Zero has no inverse either.

- q=-1: ordinary complex numbers, a field. D=a^2+b^2 is positive for nonzero input. This is a baseline rather than novel arithmetic.
- q=0: dual numbers, with nonzero nilpotent t. Useful as a known automatic differentiation baseline: evaluating a polynomial f at a+b*t yields f(a)+b*f'(a)*t by the binomial theorem and t^2=0.
- q=+1: split-complex numbers; (1+t)(1-t)=0. Equivalent to R x R under (a,b)->(a+b,a-b), verified by substitution. Zero divisors prevent general division.

For any q<0, rescaling t by 1/sqrt(-q) yields the complex case; for q>0 rescaling by 1/sqrt(q) yields the split-complex case. These variants are known. More general t^2=alpha+beta*t can also be reduced by completing the square over R, so this family alone does not establish a novel algebra.

### 3.4 Representation

Two independent coefficients are needed for the full model. A fixed-width encoding of one sign and one conventional magnitude cannot represent arbitrary independent coefficient pairs at the same precision. For finite sets of M possible values per component there are M^2 pairs, requiring ceil(log2(M^2)) bits in any injective encoding. A pair of f32 values is a natural baseline, not necessarily optimal. Ordinary floating-point operations are not exact and their own rounding can break associativity.

## 4. Optional third avenue: three exclusive rays without pairwise cancellation

The requirement of exactly three rays need not force non-associativity if one weakens other arithmetic expectations. Here is an associative example to explore, not a selected model: represent a usual real number or T(a), a>0. Add real numbers normally; T(a)+r=T(a) for every real r; T(a)+T(b)=T(a+b). The operation is closed, commutative and has identity zero. Associativity follows: if all terms are real it is ordinary addition; if at least one term is T, the result is T of the sum of all T magnitudes regardless of grouping. It lacks additive inverses for T, and translation by T discards real information. No compatible field is possible. This illustrates the cost of preserving the compact exclusive-ray representation without pairwise cancellation, but is not necessarily useful.

## 5. Comparison and decision gates

| Property (exact arithmetic) | A: tripod cancellation | B: independent coefficients | Optional absorbing ray |
|---|---|---|---|
| Exactly three exclusive rays | yes | no | yes |
| Ordinary real addition | yes | yes | yes |
| All pairs of distinct unit signs cancel | yes | no | no |
| Associative addition | no | yes | yes |
| Commutative addition | yes | yes | yes |
| Unique additive inverse | no | yes | no |
| Distributive unital real-extending ring | impossible (Theorem 2) | yes | no (no additive group) |
| General nonzero division | not defined | only for q<0 in this family | not defined |
| One magnitude + sign encoding | yes | no, for unrestricted pairs | yes |

Recommendation for research: retain both A and B as separate models; do not hide differences behind the same arithmetic operators. Model A is closest to the proposed cancellation rules and has a concrete geometric interpretation; B is a control group for familiar algebra. The absorbing model remains an optional example, not a proposed default. Next decision: whether to implement a geometry-first API for A plus an explicitly separate baseline for B, and whether to investigate alternative multiplication rules with weaker axioms. No packed format or Rust API is finalized. No machine-checked Lean proof or performance benchmark has been produced yet; the proofs here are deductive, and bounded exact-integer checks are supplemental.
