# The sharp cost of deterministic latents for two bits

## Abstract

The largest ratio of deterministic to stochastic cost is approximately 1.818. A table with unequal diagonal probabilities attains it. The main manuscript contains the exact interval and equation defining the optimum.

## Introduction

We ask how expensive it is to replace a stochastic explanation by a function of both observations. We adopt the sum of conditional dependence and the information lost upon dropping either observation. Earlier work by Olson identifies the stochastic optimum. Seinari supplied a certified binary example and proposed a symmetric maximizer.

## Results

### Global comparison

The analytic argument controls both tails. In the main calculation, 618 boxes cover the middle range, including referrals to a local derivative argument. Outside the extremal neighborhood the ratio is at most 1.816 when the denominator is positive. The result at zero cost follows without division.

### Attainment

The check tests 15 partitions. At the maximum, 4 tie. The common deterministic score is approximately 0.346 nats. The stochastic optimum costs about 0.19 nats.

## What did not hold

The previously suggested symmetric crossover falls below a rational asymmetric example. Both registered mathematical predictions held.

## Methods

The integer verifier and the optional Arb backend use outward rounding. In a follow-up, 3 new domain subdivisions passed on the integer backend and 3 on Arb. Each checks 256 labeled codes along with a direct stochastic construction.

## Limits

The proof concerns binary observations and finite latent alphabets. The two implementations share the analytic reasoning. The new proof has had AI checks. Human review and Lean formalization remain open.

## Contributions

Olson supplied the contact analysis and earlier bound. The Codex lab derived the asymmetric optimum and the matching bound under Lorenzo Vella’s direction. The full manuscript identifies the sources and verification procedures.
