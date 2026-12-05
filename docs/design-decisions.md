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
