# The sharp cost of deterministic latents for two bits

## Abstract

The largest ratio of deterministic to stochastic cost is approximately {{E002:observed}}. A table with unequal diagonal probabilities attains it. The main manuscript contains the exact interval and equation defining the optimum.

## Introduction

We ask how expensive it is to replace a stochastic explanation by a function of both observations. We adopt the sum of conditional dependence and the information lost upon dropping either observation. Earlier work by Olson identifies the stochastic optimum. Seinari supplied a certified binary example and proposed a symmetric maximizer.

## Results

### Global comparison

<!-- N01.C1 -->
The analytic argument controls both tails. In the main calculation, {{E002:box_count}} boxes cover the middle range, including referrals to a local derivative argument. Outside the extremal neighborhood the ratio is at most {{E002:gap_away}} when the denominator is positive. The result at zero cost follows without division.

### Attainment

<!-- N01.C2 -->
The check tests {{E002:partitions}} partitions. At the maximum, {{E002:tied_codes}} tie. The common deterministic score is approximately {{E002:deterministic}} nats. The stochastic optimum costs about {{E002:stochastic}} nats.

## What did not hold

The previously suggested symmetric crossover falls below a rational asymmetric example. Both registered mathematical predictions held.

## Methods

The integer verifier and the optional Arb backend use outward rounding. In a follow-up, {{E003:grid_pass}} new domain subdivisions passed on the integer backend and {{E003:arb_pass}} on Arb. Each checks {{E003:encoders}} labeled codes along with a direct stochastic construction.

## Limits

The proof concerns binary observations and finite latent alphabets. The two implementations share the analytic reasoning. The new proof has had AI checks. Human review and Lean formalization remain open.

## Contributions

Olson supplied the contact analysis and earlier bound. The Codex lab derived the asymmetric optimum and the matching bound under Lorenzo Vella’s direction. The full manuscript identifies the sources and verification procedures.
