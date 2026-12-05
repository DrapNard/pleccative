# D006 — Comparing pleccative exponent sign actions

**Current decision (D008):** the forward rotation is accepted as the primary pleccative exponent action; the swap is retained for experimental comparison. The discussion below records the historical alternatives. See [design decisions](design-decisions.md#d008--adopt-forward-cyclic-pleccative-exponent-action-accepted-2026-12-05).

2026-12-05. User prefers the cyclic idea intuitively but requested comparison of both. No final choice is ratified. Keep D001/D002 and the provisional left-fold, radial reciprocal and reduced-rational conventions in D004/D005. This document is a refinement of D005 B2/B3, not a replacement for ordinary powers.

## 1. Candidate definitions

Let P,N,T be signs and O the common zero. For positive integer n, define the candidate pleccative-index power F_n^pi(x)=pi(L_n(x)), where pi permutes the signs and preserves magnitude and O. L_n is the ordinary left-associated power. Negative ordinary indices continue to use the provisional radial reciprocal. For a positive reduced rational a=p/q, define F_a^pi(x) as the image under pi of the D005 rational-power relation E(x,p/q); this can be empty or multivalued. The index is labelled T(a), not an iteration count in the existing multiplication. No meaning for irrational T indices or a pleccative zero index is assumed.

| Input sign | Swap sigma | Rotation rho | Reverse control rho^-1 |
|---|---|---|---|
| P | P | N | T |
| N | T | T | P |
| T | N | P | N |

All actions fix O. The swap has order 2; the rotations have order 3. The reverse direction is equally reversible and included as a control, but the forward rotation follows the user's proposed P->N->T->P orientation from the preceding comparison.

## 2. Connection to the original multiplication (new observation)

Write A(x)=N(1)*x and B(x)=T(1)*x, keeping the parentheses. From D002, A exchanges P,N, fixes T; B exchanges N,T, fixes P. Then sigma=B, rho=A composed with B, and rho^-1=B composed with A. This is checked directly on P,N,T and O. Thus the rotation is realizable by two original multiplication operations, not an arbitrary new primitive. The compositions generate all six sign permutations (identity, A, B, AB, BA, ABA). Composition is associative even though multiplication is not. This does not prove that the exponent must be defined in this way.

Every sign permutation is an isometry of the tripod, and commutes with the addition in the sense pi(x+y)=pi(x)+pi(y). Proof: it preserves sign equality, relative radii, and the zero result in all cancellation cases. Both candidates are therefore equally compatible with addition and geometry. Neither preserves multiplication: indeed any multiplication-preserving permutation must fix P, which is the unique nonzero sign with two sign-square preimages; must fix N, the sign with one preimage; and then T, which has none. This argument uses the original multiplication table. Identity is the only such permutation. A nonidentity output action does not restore ordinary laws of exponents.

## 3. Exact roots and equations

For integer n>0, F_n^pi(x)=y if and only if L_n(x)=pi^-1(y). This gives a complete solution set and no new branch-search cost in principle. For y=O the unique root is O. For y=s(r), r>0, every root has radius r^(1/n). For odd n the left power is sign-preserving and the root is uniquely on pi^-1(s). For even n the ordinary left power sends P,N to P, T to N, and no sign to T. Therefore:

| Target | Ordinary even root signs | Swap even root signs | Rotation even root signs |
|---|---|---|---|
| P | P,N | P,N | none |
| N | T | none | P,N |
| T | none | T | T |

With target magnitude 9 and index T(2), the rotation sends P(3)^T(2) and N(3)^T(2) to N(9), and T(3)^T(2) to T(9). There is no root of P(9) at this index. The swap sends P(3),N(3) to P(9), T(3) to T(9), so N(9) lacks a root. The union of the ordinary and forward-rotation even-index root domains covers all rays; this is also true for the swap. Neither twisted candidate alone has more solutions: both have the same multiset of counts {0,1,2}. Odd roots are unique for both. For a rational index, define the inverse relation by membership y in F_a^pi(x), not by silently using exponent 1/a. The input-domain and zero conventions of D005 are retained. With rational/algebraic constants and rational indices, the new twist is simply a finite output-sign relabelling in the D005 semialgebraic solver construction; no general CAD solver or runtime speedup is demonstrated.

## 4. Which option is useful?

- Swap: agrees with the positive ray for integer positive bases, can be inverted by applying it once again; directly a single T(1) multiplication.
- Rotation: gives a genuinely distinct exponent even on positive bases (e.g. P(2)^T(1)=N(2)); treats all rays in one cycle; invert with two applications of rho (or reverse the two multiplications). The notation F_1^rho composed three times returns x, not a claim about exponent multiplication or addition.
- Both: same root-solving complexity, geometry, and number of branches; neither restores associative multiplication or global power laws. Both are discontinuous as a function of a real index if one demands the conflicting integer endpoints and strictly positive magnitudes (D005 connectedness argument). For fixed integer index each action and power is continuous in the base, including O for n>0. The reverse rotation gives a distinct root distribution, not a third mathematical advantage.

Do not introduce the usual rewrite x^(a+b)=x^a*x^b; already L_4(T(1))=N(1) but L_2(T(1))*L_2(T(1))=P(1). A sign action cannot fix that without changing earlier powers. Keep ordinary exponent behavior on real positive bases separate from a *pleccative* exponent, so changing the latter does not change conventional positive-index calculations.

Recommendation: forward rotation as the principal experimental candidate, swap as a named comparison operation. For solution sets and algorithms both are equally simple, so the preference reflects the stated symmetry goal, not a measured mathematical or performance superiority. Neither is finalized. No Rust API, no external novelty or benchmark claim. The Python experiment checks exact examples, not general proofs. Lean tooling remains unavailable in this runtime.

## Reproduce

`python3 experiments/check_exponent_rotations.py` (SymPy). See `experiments/exponent-rotation-results.txt`. Each of the three candidates has 248 exact power/root round trips, 256 addition/metric pairs and 420 rational reduction checks; 16 input points additionally check the multiplication-derived actions and periods. All six permutations are exhaustively tested for sign-multiplication automorphism status.

## 5. Concrete equation comparison (D007)

Write F(x)=F^pi_2(x), where the pleccative index is T(2). The following are complete solution sets, with O included in every row. Other entries denote nonzero solutions.

| Equation | Swap | Forward rotation |
|---|---|---|
| F(x)=x | P(1), T(1) | N(1), T(1) |
| F(x)+x=O | N(1) | P(1) |
| F(x)=L_2(x) | P(r), N(r), any r>0 | none |

Proof: every nonzero F(x) has radius r². The first two equations require r²=r, hence r=1, and respectively equal or distinct signs. The third equation already has equal radii and holds exactly when pi fixes the sign of L_2(x). L_2 has image signs P,N; swap fixes P, rotation fixes neither. O is checked directly. The last equation is a meaningful distinction: rotation keeps ordinary and pleccative-index squares distinct on every nonzero input, but swap deliberately preserves some classical behavior. Neither is universally superior for equations. Keep rotation as preferred experimental default (symmetry and distinction), swap as comparison; no final ratification or performance advantage. Run `python3 -B experiments/compare_exponent_equations.py` for exact bounded checks; results in `experiments/exponent-equation-comparison-results.txt`.
