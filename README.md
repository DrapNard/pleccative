<p align="center"><img src="assets/banner.svg" alt="Pleccative — experimental three-sign arithmetic" width="100%"></p>

<p align="center">
  <a href=".github/workflows/verify.yml"><img src="https://github.com/DrapNard/pleccative/actions/workflows/verify.yml/badge.svg" alt="Verification CI"></a>
  <img src="https://img.shields.io/badge/Lean-4.19.0-9bb4ff.svg" alt="Lean 4.19.0">
  <img src="https://img.shields.io/badge/status-research-d3a6ff.svg" alt="Research status">
</p>

<p align="center"><a href="#the-model">Model</a> · <a href="#research-library">Research</a> · <a href="#verification">Verification</a> · <a href="#roadmap">Roadmap</a></p>

**Pleccative** is a specification-first experiment in arithmetic with three mutually exclusive signs. Inspired by the pleccative-number meme, it asks what can be retained, proved, or usefully computed when two familiar signs become three rays sharing a single zero.

This is not a new field of mathematics, a drop-in replacement for real numbers, or a claim of a novel application. The underlying tripod geometry and finite transformation monoids are known objects. The focus is the proposed combination of operations, its consequences, and reproducible experiments.

## The model

A nonzero number is a sign `P`, `N`, or `T` and a strictly positive magnitude; zero is shared. Same-sign addition sums magnitudes. Distinct signs cancel equal magnitudes; otherwise the larger magnitude determines the surviving sign. Thus `P(5) + T(3) = P(2)`.

The proposed multiplication uses ordinary magnitude products and the following sign table:

| × | P | N | T |
|---|---|---|---|
| **P** | P | N | P |
| **N** | N | P | T |
| **T** | P | T | N |

Both operations are commutative but not associative. There is no global multiplicative identity; distributivity holds for multiplication by negative or pleccative numbers, not in general. Parentheses are part of the mathematical semantics, not an implementation detail.

Ordinary square roots are complete preimages of squaring: `P(16)` has roots `P(4), N(4)`; `N(16)` has root `T(4)`; `T(16)` has none in the base model. The adopted pleccative exponent sign action is the forward cycle below; fractional-power semantics are still proposed, not ratified.

<p align="center"><img src="assets/rotation.svg" alt="Forward sign rotation P → N → T → P" width="480"></p>

## Research library

| Topic | Document |
|---|---|
| Axioms, cancellation and related work | [Cancellation models](docs/cancellation-models.md) |
| Multiplication, division, finite transformations | [Cyclic multiplication](docs/cyclic-multiplication.md) |
| Curves, limits, metric calculus and optimization | [Metric calculus](docs/metric-calculus.md) |
| Powers, roots and exact equation solving | [Powers and equations](docs/powers-equations.md) |
| Extended functions and multivariable constraints | [Extensions](docs/extensions-and-decision-review.md) |
| Alternative exponent sign actions | [Exponent rotations](docs/exponent-rotations.md) |
| Rational indices and set-valued outputs | [Fractional powers](docs/fractional-powers.md) |
| Accepted and provisional design decisions | [Decision log](docs/design-decisions.md) |

## Verification

The Python experiments exercise finite sign cases and exact integer/rational or symbolic examples. They are regression checks, not proofs over arbitrary real inputs. The Lean file contains finite-sign theorem drafts; GitHub Actions checks their compilation and rejects `sorry`/`admit`. A passing Lean job verifies only the formalized statements, not every theorem in the prose.

```sh
python3 -m pip install -r requirements.txt
for script in experiments/check_*.py experiments/compare_exponent_equations.py; do
  python3 -B "$script" || exit 1
done
```

Install [Lean via elan](https://lean-lang.org/install/) and run from the project root:

```sh
lean formal/SignTable.lean
```

The toolchain is pinned in `lean-toolchain`. No mathlib dependency is needed for these finite proofs. The [CI workflow](.github/workflows/verify.yml) runs both checks on pushes, pull requests and manual dispatch.

## Roadmap

- [x] Compare cancellation models and document the primary tripod model.
- [x] Specify the proposed multiplication and analyze its consequences.
- [x] Investigate root sets, parenthesized powers, metric calculus and equation solving.
- [x] Adopt the forward cyclic exponent sign action.
- [ ] Ratify fractional and negative exponent conventions.
- [ ] Verify and expand Lean formalization (magnitudes, metric and solver correctness).
- [ ] Investigate imaginary extensions without silently changing the base model.
- [ ] Compare against standard constraint solvers and finite-state machines.
- [ ] Design the Rust crate and optional Python API once semantics are settled.

Contributions: counterexamples, proof corrections, references, and reproducible experiments are particularly welcome. Keep new conventions explicit and distinguish known results, mathematical proofs, checked formal proofs and empirical tests. See [the decision log](docs/design-decisions.md).

<p align="center"><img src="assets/logo.svg" alt="Pleccative symbol" width="64"></p>
