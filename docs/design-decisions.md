# Design decisions

## Scope

- Distinguish the motivating meme from the project's own axioms.
- Define exact arithmetic before any packed floating-point representation.
- Separate proofs, counterexamples, and empirical tests.

## D001 — Cancellation between distinct signs (open)

Candidate model: zero plus three rays of positive magnitudes, labelled P, N, and T. Ordinary positive/negative cancellation should be retained if possible.

Question: should equal magnitudes on *any* two distinct rays cancel to zero?

If yes, and zero is an additive identity, associative addition is impossible for three distinct rays: let p, n, t be the distinct unit elements. Then (p+n)+t = t, but p+(n+t) = p. Since p != t, these expressions differ. This is a conditional proof, not an assertion of the original author's complete rules.

An alternative model must change at least one of these requirements. No alternative is selected yet.

## D001 update — Explore both (accepted 2026-12-05)

The user explicitly requested comparative exploration instead of selecting one cancellation rule now. [Cancellation models](cancellation-models.md) documents the symmetric tripod and an independent-coordinate alternative, with an optional absorbing-ray example. The selection of concrete alternative semantics is provisional and made for comparison, not ratified as a final specification. Rust implementation remains deferred pending mathematical design decisions.

## D002 — Tripod cancellation is primary; cyclic multiplication under study

The user selected the symmetric tripod for further exploration and proposed PT=P, NT=T, TT=N for multiplication while retaining standard real signs. Assume commutativity, product magnitudes and absorbing zero provisionally. Compare against other tables rather than fixing an API. See [cyclic multiplication](cyclic-multiplication.md) for division, partial distributivity, exhaustive sign-table exploration, finite-state connections and geometry. Python is the reference experimentation tool; Rust implementation remains after the mathematical specification. Independent-coordinate models remain historical baselines.

## D003 — Intrinsic metric calculus (research draft)

Use the existing path-length metric to define limits and curve speed; use three one-sided outward derivatives for real-valued functions at the origin. Positive real scaling is distinct from cyclic pleccative multiplication. These are provisional modeling choices, not a change to D002. See [metric calculus](metric-calculus.md) for proofs and a Python regression suite. Do not infer classical derivative rules, general integration or novelty from these results. Rust and Lean verification remain deferred.

## D004 — Explicit power trees and set-valued equations (research draft)

Preserve D002 multiplication and D001 cancellation. Squares and cubes are unambiguous; higher powers are exposed as explicit trees or a declared left-fold convention, never silently reassociated. Roots are preimages, with unique cube roots; exponent zero and negative/fractional exponent conventions remain open. Use exact symbolic branch splitting for fully parenthesized one-variable addition/multiplication equations. These choices are provisional; see [powers and equations](powers-equations.md). Theory continues before Rust.

## D005 — Exponent extensions and multivariable constraints (proposed, not accepted)

Compare radial reciprocal, reduced-rational root relations and pleccative exponent output twist (T action) against alternatives. Preserve explicit parenthesization. Use tagged log magnitude and ordinary real trig plus explicit tripod curves; do not claim a global continuous exponential extension. Generalize equation translation to multiple variables by exact sign cases; full CAD solver deferred. Draft Lean sign proofs are unverified (toolchain absent). See [extensions and decision review](extensions-and-decision-review.md). Await discussion of conventions, not yet a fixed API. Rust remains deferred.

## D006 — Compare swap and cyclic pleccative exponent actions (research, not ratified)

User prefers the cyclic rotation intuitively and explicitly requested exploration of both. The forward rotation is the composition of multiplication by T(1) followed by multiplication by N(1); the swap is the T map alone. Preserve ordinary exponents, explicit power grouping, set-valued roots, and both named experimental actions. Recommend forward rotation for the symmetry goal, not for any demonstrated solver speedup. See [exponent rotations](exponent-rotations.md). Rust remains deferred.

## D008 — Adopt forward cyclic pleccative exponent action (accepted 2026-12-05)

The user explicitly approved the forward rotation as the primary model after the D006/D007 comparison. For an integer index T(n), n>0, use `F_n(x)=rho(L_n(x))`, with `rho: P -> N -> T -> P`, preserving magnitude and zero. For supported positive rational indices apply rho to the output set; roots are complete preimages using rho inverse. The swap remains a named experimental baseline, not the default. The original addition and multiplication tables remain unchanged. This decision ratifies the sign action only; other provisional exponent/domain conventions and unverified Lean proofs retain their existing status. No solver advantage or novelty is claimed. Rust remains deferred until the remaining theory decisions are settled.

## D009 — Reduced fractional powers (research proposal, not ratified)

The user prioritized fractional exponents. Retain D008's rotation and compare reduced rational root relations, principal projections and unreduced alternatives. The proposed primary relation keeps all solutions, with an exact parity classification and equivalent root-first evaluation for reduced nonzero fractions. See [fractional powers](fractional-powers.md). Zero/negative conventions remain provisional; Lean verification and Rust are deferred.
