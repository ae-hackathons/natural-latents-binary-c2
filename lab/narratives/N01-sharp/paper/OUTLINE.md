# Outline: Sharp price of deterministic binary latents

*N01 · stage standing · built 2026-12-22T13:47 from the ledger. Rebuild with `lab.py paper outline N01`.*

**Thesis.** A binary observation pair has a worst possible cost ratio strictly below two. The maximizer is a switch between deterministic codes.

**Why it matters.** A tight universal bound tells us how much quality we lose by requiring the explanation to be reproducible from two observations.

## Sections

1. Introduction: why it matters, the objective, related work (from the scout).
2. **C1** (section, supported): There is a sharp global upper bound below two. Evidence: E002, E003. Figure: no figure planned.
3. **C2** (section, supported): An explicit binary law attains the proposed bound. Evidence: E002, E003. Figure: no figure planned.
4. What didn't hold: cut and refuted claims, registered misses by id, thesis history.
5. Limits: the claims' scopes and each experiment's "What doesn't it show?".
6. Methods appendix: templates, pre-registrations, ladders, instruments.

## Open gaps

- None: every claim in the outline is supported.

## Related work (from the scout)

- L001: MAIS-O62. Minimal network width for exact modular addition (2026). The original target is the least width for each odd modulus. We focus on five.
- L002: A Width Bound for Quadratic Network Modular Addition (2026). Opus and Iris Shi give the lower bound seven at five and numerical width-eight candidates. We seek an exact proof.
- L003: CSLib Frontier. ModularAddition.Fourier (2026). The exact construction uses four units per frequency plus one. Our target saves a unit by mixing.
- L004: MAIS-O6. Does geometric simplicity force a legible mechanism? (2026). This concerns local learning coefficient minimizers. Width alone cannot answer it.
- L005: Owen and Claude Opus 5.5 on exact width eight and frequency patterns (2026). October 12. Reports a width-eight certificate, two pure pairs, one bias and an aligned triple in examples. E013 and E026 ask what every minimizer must do.
- L006: Owen and Claude Opus 5.5 on exact widths at five and seven (2026). October 16, corrected archive October 20. Reports Lean minima eight and twelve, plus a general lower bound. Predates the lab. The seven-unit exclusion in E008 concerns a restricted dictionary of helpers, not arbitrary networks.
- L007: Seinari on composite modular addition and a stronger lower bound (2026). December 21. Reports a Lean lower bound of (3p+3)/2 for odd p at least seven and savings from coprime divisors sharing a constant. Overlaps E015, E016 and the E023 interval at nine.
- L008: Composing Global Solutions to Reasoning Tasks via Algebraic Objects in Neural Nets (2025). Tian constructs quadratic networks on finite abelian groups with zero-mean projection. E024 and E026 address full one-hot minima, including the unit supplying the constant.
- L009: Owen's corrected Lean archive and certificates for addition modulo five and seven (2026). Correction to L006. E008 excludes width twelve at modulus seven for specific helpers. The archive gives an unrestricted twelve-unit example. Inspected Hmin_five_eq_eight and Hmin_seven_eq_twelve statements only. Archive SHA256 0d5f086b9c36fa4690153aea3f19549f26f0b669f4438addef2486426ba95c20.
- L010: Binary stochastic optimum, Theorem 6.6 (2026). Olson determines the stochastic denominator by a cubic root.
- L011: Binary factor two (2026). Olson gives the prior global upper bound, chord method and contact potential.
- L012: Certified binary lower bound above 1.8176 (2026). Seinari certifies a lower bound and suggests the symmetric crossover.
- L013: Small steps towards proving stochastic to deterministic natural latents (2025). Harwood and Gillen describe an earlier numerical search with uniform margins.
- L014: Harwood and Gillen, Small steps towards proving stochastic to deterministic natural latents (2026). Correction to L013. The publication date was January 8, 2026. Earlier approximate uniform-marginal search.
