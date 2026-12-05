# D009 — Fractional powers: complete classification (proposed)

The user prioritized fractions over Lean verification. D008's forward cycle stays accepted; this note proposes a precise reduced-rational convention for ordinary fractions and their pleccative counterparts. The convention is not yet ratified. Retain the D004 left-fold convention when a single integer power is required, and keep explicit power trees as a separate operation.

## Definition

Write a nonzero input as s(r), with s in {P,N,T}, r>0. For integer n != 0, L_n is the left-fold power, applied to s(1/r) when n<0 (radial reciprocal, not a global multiplicative inverse). L_0(x)=P(1) for nonzero x is provisional. For n odd L_n preserves sign; for n even it sends P,N to P and T to N. This follows from the multiplication table: P stays P, and N and T each alternate between their initial odd sign and their respective even sign when repeatedly multiplied by themselves.

For a rational index a=p/q, use its unique reduced form with q>0. Define

    E_a(x) = { y : L_q(y) = L_p(x) }.

For nonzero input the magnitude of each result is r^(p/q). At zero, positive indices return zero, negative indices are undefined, and 0^0 is undefined. A defined relation with no solutions is different from an undefined expression. Positive pleccative fractional indices T(a) use the accepted output rotation: F_a(x)=rho[E_a(x)]. For a nonzero pleccative index, a is strictly positive. A pleccative negative magnitude is not a separate case.

## Classification (nonzero input and nonzero ordinary index)

Each table cell lists all possible output signs; the magnitude is always r^(p/q). Negative p follows the same parity law.

| Reduced p/q | Input P | Input N | Input T |
|---|---|---|---|
| p odd, q odd | P | N | T |
| p even, q odd | P | P | N |
| p odd, q even | P,N | T | none |

There is no even/even reduced fraction. Proof: when q is odd, L_q is the identity on signs, hence the output sign must be that of L_p. When q is even, p is odd and the target sign equals the input sign; take the three preimages of the even sign map (P has P,N, N has T, T has none). Magnitudes are uniquely determined by positivity. This proves the table for all rational indices, not only tested ones.

For positive pleccative fractional indices, applying rho to each cell gives:

| Reduced p/q | Input P | Input N | Input T |
|---|---|---|---|
| p odd, q odd | N | T | P |
| p even, q odd | N | N | T |
| p odd, q even | N,T | P | none |

In particular E_(1/2)(P(16))={P(4),N(4)}, E_(1/2)(N(16))={T(4)}, E_(1/2)(T(16)) is empty; the pleccative-index outputs are respectively {N(4),T(4)}, {P(4)}, empty.

## Alternative conventions

1. Reduced power-first relation (above): keeps all solutions; exact solver needs at most three sign cases and one positive magnitude. For all nonzero rational indices the output has at most two values.
2. Reduced root-first relation: take all L_q roots of x, then apply L_p to each. This is exactly equivalent to option 1 for this left-fold convention and reduced nonzero fractions. Proof: if q is odd, the root has the same sign as x; if q is even, p is odd and leaves each root sign unchanged. Magnitudes coincide. This equivalence does not cover arbitrary multiplication trees or zero exponent.
3. Principal result only: on positive real bases, conventional real power is a useful explicit option, but selecting just one of two candidates would discard valid solutions in a general equation solver. Keep such a projection separate, not an implicit rewrite.
4. Unreduced or all-tree semantics: these may supply other solutions but introduce dependence on expression representation or parenthesization. For example taking the square then all square roots of P(16) gives P(16),N(16), while exponent 2/2 reduced to 1 gives P(16) alone. Do not equate them. Offer explicit expression-tree operations separately if desired.

## What does not survive

- Composition of rational exponents is not generally valid: applying the half-power twice to P(16) yields {P(2),N(2),T(2)}, while its quarter-power yields {P(2),N(2)}. Keep the expression tree; do not combine exponents automatically.
- A root indexed by T(a) is the inverse relation of F_a, i.e. solve E_a(x) containing rho^-1(y). It is not F_(1/a)(y). For example N(2) belongs to F_(1/2)(P(4)) but F_2(N(2))={N(4)}, not P(4).
- Continuous real-index powers on all branches remain impossible with the ordinary magnitude rule and prescribed integer endpoints. Do not extend by rounding to rational indices.

## Practical recommendation

Keep the reduced rational relation as the main experimental specification, with optional principal real projection. In an eventual implementation use a small finite sign set plus the magnitude, distinguish empty and undefined, and preserve parenthesized composition. A single root computation determines the positive magnitude; no brute-force search over magnitudes is necessary. A general algebraic solver can still translate fixed rational exponents to polynomial constraints with positive magnitude guards. No measured speedup, Lean verification, Rust implementation or originality claim.

`python3 -B experiments/check_fractional_powers.py` verifies 900 sign/parity cases and 54 exact magnitude cases using SymPy, plus named counterexamples. These are regression checks; the general classification and equivalence follow from the parity proof above.
