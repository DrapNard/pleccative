# Pleccative arithmetic

Experimental study of a proposed third sign. Mathematical specification comes first; a Rust crate will implement the documented operations only after their semantics are established.

See [design decisions](docs/design-decisions.md). No novel mathematical result or practical advantage is claimed at this stage.

- [Comparative mathematical specification](docs/cancellation-models.md): two candidate models, impossibility proofs, geometric interpretation and known algebraic baselines.
- `python experiments/check_models.py`: bounded exact-integer regression checks (not formal proofs).
- [Recorded test results](experiments/results.txt).
- [Cyclic multiplication research](docs/cyclic-multiplication.md): user-proposed table, exact properties, division, exhaustive alternatives and associative sign transformations.
- `python3 experiments/check_multiplication.py`: exhaustive sign-table search and bounded exact regression checks; [results](experiments/multiplication-results.txt).
- [Metric calculus](docs/metric-calculus.md): curves, limits, speed, directional derivatives, stability of arithmetic, square roots and explicit tripod optimization.
- `python3 experiments/check_calculus.py`: exact rational regression checks; [results](experiments/calculus-results.txt).
- [Powers, roots and equations](docs/powers-equations.md): square/cube roots, all parenthesizations, exact branch-wise polynomial solving and limitations.
- `python3 experiments/check_equations.py` (SymPy 1.14.0 tested): symbolic reference experiment; [results](experiments/equation-results.txt).
