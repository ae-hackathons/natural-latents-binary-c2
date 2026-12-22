# Rules for proving a lemma in this project

This Lake project proves, in Lean, the lower-bound half of the BIN-C2 result in `../experiments/E002-price/PROOF.md`:
some binary law has `T p > 1.8183 · tau p`. It builds on Alexis Olson's Lean project
`stochastic-to-deterministic-latents` (Apache-2.0), pinned at commit a35ae22, whose definitions it uses unchanged.

## Setup

- Lean 4.37.1 through elan. Run `export PATH=$HOME/.elan/bin:$PATH` first.
- Mathlib is pinned at `58f6e1a` and prebuilt. The necessary modules from Olson's project and `stoch_to_det` are prebuilt too.
  Sources are in `.lake/packages/<name>`. Search them with `grep -rn` to find lemma names; check names before using
  one from memory.
- Olson's project already proves certificate-free log bounds and binary entropy evaluations (see
  `.lake/packages/stochastic_to_deterministic_latents/StochasticToDeterministicLatents/Binary/FactorTwo/LogSeries.lean`,
  `LogValues.lean` and their neighbours). Reuse what fits.

## Checking your file

From this directory: `lake env lean BinaryLatents/<YourFile>.lean` checks one file against the built dependencies.
If you split the work into several files under `BinaryLatents/`, `lake build BinaryLatents` builds this project's own
library (dependencies are already built and are not rebuilt). **Never run `lake update`, `lake clean`, or anything that
changes `.lake/packages`.**

## Rules

1. Edit only `BinaryLatents/Lower.lean`, and any new files you add under `BinaryLatents/` (import them from
   `Lower.lean`, and list them in `BinaryLatents.lean`). Scratch files belong in a scratch directory outside the project.
2. **Never change the statement of a given theorem**: not its name, binders, hypotheses or conclusion. You may add
   definitions and helper lemmas above it in the same file, and change the docstring.
3. No `sorry`, `admit`, `axiom`, `native_decide`, `implemented_by`, `unsafe`, `Lean.ofReduceBool`, or `set_option`
   that disables checks. `set_option maxHeartbeats N in` on a single declaration is fine when needed.
4. When you finish, temporarily append `#print axioms <theorem>` for each theorem and confirm the output is exactly
   `[propext, Classical.choice, Quot.sound]` (a subset is fine). Then remove those lines.
5. If you come to believe a statement is false or not provable as stated, stop. Report the reason. Do not weaken
   the statement or work around it.
6. Prefer readable proofs: short helper lemmas with docstrings that say what they prove in words.

## Report

When you finish, report: done or not done, the final line count, the names of the helper lemmas, the output of the
`#print axioms` check, the witness law and latent you used, and anything a reviewer should look at.
