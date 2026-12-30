# axiomatic-py

├── README.md
├── LICENSE
├── pyproject.toml
├── requirements.txt
├── main.py
│
├── src/
│ └── axiomatic_math/
│ │
│ ├── **init**.py
│ │
│ ├── core/
│ │ ├── **init**.py
│ │ ├── math_base.py
│ │ ├── objects.py
│ │ ├── expressions.py
│ │ ├── variables.py
│ │ ├── domains.py
│ │ ├── operators.py
│ │ └── serialization.py
│ │
│ ├── logic/
│ │ ├── **init**.py
│ │ ├── propositions.py
│ │ ├── predicates.py
│ │ ├── quantifiers.py
│ │ ├── equality.py
│ │ ├── relations.py
│ │ └── inference.py
│ │
│ ├── sets/
│ │ ├── **init**.py
│ │ ├── sets.py
│ │ ├── finite_sets.py
│ │ ├── infinite_sets.py
│ │ ├── set_operations.py
│ │ ├── set_relations.py
│ │ └── set_theory.py
│ │
│ ├── numbers/
│ │ ├── **init**.py
│ │ ├── number.py
│ │ ├── natural.py
│ │ ├── integer.py
│ │ ├── rational.py
│ │ ├── real.py
│ │ ├── complex.py
│ │ └── constants.py
│ │
│ ├── algebra/
│ │ ├── **init**.py
│ │ ├── structures.py
│ │ ├── semigroups.py
│ │ ├── monoids.py
│ │ ├── groups.py
│ │ ├── rings.py
│ │ ├── fields.py
│ │ ├── vector_spaces.py
│ │ └── homomorphisms.py
│ │
│ ├── linear_algebra/
│ │ ├── **init**.py
│ │ ├── vectors.py
│ │ ├── matrices.py
│ │ ├── transformations.py
│ │ ├── determinants.py
│ │ ├── eigenvalues.py
│ │ └── decompositions.py
│ │
│ ├── tensors/
│ │ ├── **init**.py
│ │ ├── tensors.py
│ │ ├── tensor_spaces.py
│ │ ├── tensor_products.py
│ │ ├── contractions.py
│ │ └── transformations.py
│ │
│ ├── analysis/
│ │ ├── **init**.py
│ │ ├── sequences.py
│ │ ├── limits.py
│ │ ├── continuity.py
│ │ ├── derivatives.py
│ │ ├── integrals.py
│ │ ├── series.py
│ │ └── topology.py
│ │
│ ├── axioms/
│ │ ├── **init**.py
│ │ ├── logic.py
│ │ ├── set_theory.py
│ │ ├── peano.py
│ │ ├── arithmetic.py
│ │ ├── groups.py
│ │ ├── rings.py
│ │ ├── fields.py
│ │ └── linear_algebra.py
│ │
│ ├── proofs/
│ │ ├── **init**.py
│ │ ├── proof.py
│ │ ├── theorem.py
│ │ ├── assumptions.py
│ │ ├── inference_rules.py
│ │ ├── verifier.py
│ │ ├── tactics.py
│ │ └── dependencies.py
│ │
│ ├── symbolic/
│ │ ├── **init**.py
│ │ ├── parser.py
│ │ ├── simplification.py
│ │ ├── rewriting.py
│ │ ├── substitution.py
│ │ └── latex.py
│ │
│ └── backends/
│ ├── **init**.py
│ ├── numerical.py
│ ├── sympy_backend.py
│ ├── numpy_backend.py
│ └── solver_backend.py
│
├── tests/
│ ├── **init**.py
│ ├── core/
│ ├── logic/
│ ├── sets/
│ ├── numbers/
│ ├── algebra/
│ ├── linear_algebra/
│ └── proofs/
│
├── examples/
│ ├── basic_sets.py
│ ├── number_systems.py
│ ├── algebraic_structures.py
│ ├── linear_algebra.py
│ └── formal_proofs.py
│
└── docs/
├── architecture.md
├── mathematical_objects.md
├── axioms.md
└── proof_system.md
