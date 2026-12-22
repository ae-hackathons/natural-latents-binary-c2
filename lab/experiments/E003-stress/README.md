# E003: Does the proof survive randomized subdivisions and arithmetic checks?

The prose record. The page people read is [PAGE.md](PAGE.md); the machine record is [card.json](card.json). Everything above **Results** is written before the run.

## Why this ran

The original proof already passed. This is a replication that varies the proof checks after seeing the first answers.

## From hunch to test

A dependence on dyadic splits or a mistaken code catalog could survive re-running identical software.

## Design

Vary subdivisions and independently compute the score of each code via labeled partitions. Check an explicit latent via its two components. Keep the analytic inputs and target unchanged.

## Baby steps

<!-- lab:ladder (written by lab.py; edit with lab.py, not by hand) -->
| Step | Question | Cost | Go if | Outcome |
|---|---|---|---|---|
| 0 | Derive the prediction | hours | a number or shape that data can check | pass |
| 1 | Check it against data | varies | the registered match criterion | pass |
<!-- /lab:ladder -->

## Pre-registration

<!-- lab:prereg (written by lab.py; edit with lab.py, not by hand) -->
Frozen 2026-12-22T13:45:36Z by `lab.py register`, before any data. The registered wording below never changes; amendments add new hypotheses with their own time.

**Question:** Can independent domain covers and relabelings reproduce both bounds?

**Kill criterion:** Any coverage gap, alternative cheaper code, violated sign or negative control failure.

| Hyp. | Claim | Registered statement | Prior | Registered at |
|---|---|---|---|---|
| H1 | N01.C1 | Each altered complete cover certifies the same universal upper bound and rejects the false threshold. | 0.95 | 2026-12-22T13:45:36Z |
| H2 | N01.C2 | Direct auxiliary entropy and all labeled deterministic encoders reproduce the extremal ratio within the stated interval for every permutation tested. | 0.94 | 2026-12-22T13:45:36Z |
<!-- /lab:prereg -->

## What would make this run worthless

An unchecked box or a failed negative control invalidates the reproduction.

## What each outcome would mean

A pass supports reproducibility. A failure requires locating the obstruction before relying on the result.

## Results

Every randomized verification passed on both backends. Run **python3 stress.py** or, with python-flint 0.9.0 installed, **python3 stress.py --arb**. The logs record the full schedules by seed, the counts and the rejected negative controls. The mathematics and most verifier logic are shared with the original experiment. The alternate encoder check computes the stochastic score directly from the latent mixture.

The 40 optimal labeled maps consist of four constant maps and twelve label assignments for each of three optimal nonconstant partitions. Relabeling never changes the information cost.
