---
tags:
  - lean
  - lean4
  - theorem-proving
  - formal-mathematics
  - proof-assistants
---

# Lean: Formalizing Mathematics

**Lean** is a programming language and interactive theorem prover. Mathematicians use it to encode definitions and theorems, construct proofs, and have those proofs checked by Lean's kernel. Lean 4 is the current generation of the language, and **Mathlib** is its large, community-maintained library of formalized mathematics.

Lean does not discover the truth of a theorem automatically. A person or an automated tool must construct a proof. Lean checks that the proof is valid from the definitions, axioms, and imported results used by the development.

## 1. From an informal theorem to a formal proof

A typical formalization workflow looks like this:

1. **State the mathematics precisely.** Identify the objects, definitions, hypotheses, and conclusion.
2. **Choose formal definitions.** Represent the mathematical concepts using Lean's type system and existing Mathlib definitions where appropriate.
3. **Build the proof.** Write proof terms directly or use tactics that help construct them.
4. **Check the result.** Lean's kernel verifies that the resulting term has the required theorem type.
5. **Review the correspondence.** Check that the formal statement and assumptions faithfully express the intended mathematical claim.

![Workflow from a mathematical statement to a kernel-checked Lean proof](images/proof-assistant-workflow.svg)

## 2. What does Lean code look like?

A small example is the theorem that adding zero to a natural number leaves it unchanged:

```lean
import Mathlib

theorem add_zero_example (n : Nat) : n + 0 = n := by
  rfl
```

The theorem declaration states the claim. The proof uses `rfl`, which closes this particular goal by reflexivity after Lean reduces the relevant definition. More substantial theorems require lemmas, structured reasoning, and often results imported from Mathlib.

Lean's type system is based on dependent type theory. In the propositions-as-types perspective, a proposition is represented as a type and a proof is a term inhabiting that type. This provides the logical foundation for kernel checking.

## 3. Tactics, terms, and Mathlib

- **Proof terms** are the underlying objects that Lean checks.
- **Tactics** are commands that help construct proof terms by transforming goals and applying rules or lemmas.
- **Mathlib** supplies reusable definitions and theorems across areas such as algebra, analysis, topology, number theory, and probability.
- **Build tools** such as Lake manage Lean projects, dependencies, and compilation.

Tactics make interactive proof development more convenient, but the final proof still has to pass kernel checking. A tactic is not trusted merely because it reports success; the proof term it produces is what matters.

## 4. Why formalize mathematics?

Formalization can help with:

- **Proof verification:** checking each inference against a formal foundation.
- **Reusable mathematics:** building libraries of definitions and theorems that later work can import.
- **Finding gaps:** forcing implicit assumptions and omitted steps to become explicit.
- **Collaboration:** sharing precise, executable proof developments.
- **AI-assisted mathematics:** allowing automated systems to propose proof steps that can then be checked independently by Lean.

![How informal mathematics is translated into a formal statement and checked proof](images/theorem-formalization.svg)

## 5. What formal verification does not guarantee

A kernel-checked proof establishes a result relative to the formal statement, imported axioms, and definitions in the environment. It does not automatically guarantee that:

- the formal statement is the theorem the author intended;
- the definitions model the intended mathematical concepts correctly;
- all relevant assumptions have been included;
- the result resolves a broader conjecture than the one actually formalized.

For important results, experts therefore examine both the formal development and the mathematical choices used to encode the problem.

## 6. Lean in current mathematical research

Lean has become increasingly visible in large collaborative formalization projects and in AI-assisted theorem proving. Recent discussions around major results, including the Riemann Hypothesis and the Navier–Stokes existence and smoothness problem, illustrate why formal proof checking attracts attention. In each case, it is important to distinguish a verified formal proof of a precisely stated theorem from the separate question of whether that theorem fully resolves the original mathematical problem.

See the related pages:

- [Riemann Hypothesis](../../millennium-prize-problems/riemann-hypothesis/index.md)
- [Navier–Stokes existence and smoothness](../../millennium-prize-problems/navier-stokes/index.md)

## Further resources

- [Lean documentation](https://lean-lang.org/documentation/)
- [Theorem Proving in Lean 4](https://lean-lang.org/theorem_proving_in_lean4/)
- [Mathlib documentation](https://leanprover-community.github.io/mathlib4_docs/)
- [Lean on GitHub](https://github.com/leanprover/lean4)
- [Mathlib on GitHub](https://github.com/leanprover-community/mathlib4)
