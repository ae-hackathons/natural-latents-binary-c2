# The cost of deterministic explanations

[Proof draft](experiments/E002-price/BinaryLatents.pdf) · [Interactive illustration](experiments/E002-price/explorer.html) · [Verifier](experiments/E002-price/verify.py)

## Objective

<!-- lab:objective (written by lab.py; edit with lab.py, not by hand) -->
**Mode:** answer · **Horizon:** sprint · **Deliverable:** paper · **Version:** 1 · **Preset:** hackathon

**Goal:** Solve a meaningful open problem. Determine the sharp cost of replacing a stochastic latent by a deterministic explanation of two binary observations.

**The bar:** Prove a sharp value or a strict new bound on all binary laws. Use reproducible certificates and distinguish earlier results.
<!-- /lab:objective -->

## Directives

<!-- lab:directives (written by lab.py; edit with lab.py, not by hand) -->
*None active.*
<!-- /lab:directives -->

## Result

The sharp ratio for binary observations is approximately **1.81837620155245**. A table with unequal diagonal probabilities attains the bound. Four deterministic codes tie. See [the argument](experiments/E002-price/PROOF.md) for the exact definition, assumptions and credits.

## Reproduce

From the research-lab repository root, run the following commands with Python and the standard library.

```sh
python3 lab/homes/binary/experiments/E002-price/witness.py
python3 lab/homes/binary/experiments/E002-price/verify.py
python3 lab/homes/binary/experiments/E003-stress/stress.py
```

The first command checks an independent rational example. The second checks the inequalities and numerical enclosures used in the manuscript. The third changes how the domain is split and how codes are enumerated. Review the analytic steps in the draft alongside the programs.

## Scope

The cost is the sum of three conditional mutual informations, with two observed bits and any finite latent alphabet. This is a computer-assisted draft. New proof steps have had AI review. Human review and formalization remain open.
