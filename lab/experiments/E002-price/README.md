# E002: What is the sharp binary cost of determinism?

The prose record. The page people read is [PAGE.md](PAGE.md); the machine record is [card.json](card.json). Everything above **Results** is written before the run.

## Why this ran

Determine the sharp deterministic cost of explaining two bits and attribute the earlier work.

## From hunch to test

Seinari suggests a symmetric maximum. A preliminary hand expansion suggests the ratio may rise if the diagonal masses separate along the tie with the coordinate score. This motivates checking a further tie with a singleton. No new search results were used in registration. Use the exact stochastic formula, reduce parameter ranges, cover boundaries and verify all deterministic codes for a matching law.

## Design

See the registered design fields and the ladder below.

## Baby steps

<!-- lab:ladder (written by lab.py; edit with lab.py, not by hand) -->
| Step | Question | Cost | Go if | Outcome |
|---|---|---|---|---|
| 0 | Derive the prediction | hours | a number or shape that data can check | pass |
| 1 | Check it against data | varies | the registered match criterion | pass |
<!-- /lab:ladder -->

## Pre-registration

<!-- lab:prereg (written by lab.py; edit with lab.py, not by hand) -->
Frozen 2026-12-21T20:19:13Z by `lab.py register`, before any data. The registered wording below never changes; amendments add new hypotheses with their own time.

**Question:** What is the optimal uniform multiplier for binary natural latents?

**Kill criterion:** A violating table, uncovered parameter region or unresolved equality excludes a sharp conclusion.

| Hyp. | Claim | Registered statement | Prior | Registered at |
|---|---|---|---|---|
| H1 | N01.C1 | A uniform sharp upper bound strictly below 1.85 holds, with all edges covered. | 0.8 | 2026-12-21T20:19:13Z |
| H2 | N01.C2 | A full support binary law attains the matching ratio strictly above 1.8176 at a tie of two or more deterministic codes. | 0.83 | 2026-12-21T20:19:13Z |
<!-- /lab:prereg -->

## What would make this run worthless

A finite grid cannot establish a global upper bound. Check the zero-cost case separately, control rounding, and include every deterministic partition in the lower bound.

## What each outcome would mean

Only a verified improvement warrants a new claim. Record partial results separately and preserve failed predictions.

## Results

Both registered predictions held. The [proof](PROOF.md) gives the exact extremizer and its global comparison. It uses an earlier theorem of Olson. A deterministic proof has no training seeds. The [replication](../E003-stress/README.md) separately varies how the code covers the domain.

Run **python3 verify.py** for the proof checks. The default backend uses grid.py. The optional **python3 verify.py --arb** uses python-flint 0.9.0. See verify.log and arb.log. Run **python3 witness.py** for a separate rational example. The exploratory search in explore.py uses SciPy and is unnecessary for verification. The [interactive chart](explorer.html) illustrates a single curve of laws.

The initial version certified a slightly weaker bound away from the peak. The final verifier checks 1.816 outside the local region. Auxiliary thresholds in the proof were chosen during exploration.
