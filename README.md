# Pleccative arithmetic

Experimental study of a proposed third sign. Mathematical specification comes first; a Rust crate will implement the documented operations only after their semantics are established.

See [design decisions](docs/design-decisions.md). No novel mathematical result or practical advantage is claimed at this stage.

- [Comparative mathematical specification](docs/cancellation-models.md): two candidate models, impossibility proofs, geometric interpretation and known algebraic baselines.
- `python experiments/check_models.py`: bounded exact-integer regression checks (not formal proofs).
- [Recorded test results](experiments/results.txt).
