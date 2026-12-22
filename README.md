# The sharp binary constant for deterministic natural latents (BIN-C2)

**[Read the manuscript (PDF, 6 pages)](experiments/E002-price/BinaryLatents.pdf)** · [Source text, revised after review](experiments/E002-price/PROOF.md) · [Interactive explainer](site/index.html) ([live](https://natural-latents-binary-c2-production.up.railway.app)) · discussion in [Olson's repository](https://github.com/AlexisOlson/stochastic-to-deterministic-latents/issues/18)

Two binary observations $U, V$ can share a randomized explanation $L$ that is cheaper than any deterministic summary $g(U,V)$. The cost of an explanation is
$$D(L)=I(U;V\mid L)+I(L;U\mid V)+I(L;V\mid U),$$
$\tau(p)$ is the best randomized cost and $T(p)$ the best deterministic one. Alexis Olson proved $T\le 2\tau$ for every binary law and asked whether $2$ is the true constant ([BIN-C2](https://github.com/AlexisOlson/stochastic-to-deterministic-latents/blob/a35ae22836c09c400c4b071cb752187a94f88237/docs/open-problems.md)). Seinari certified a lower bound of $1.8176$ and estimated the true value at about $1.817917$, at a symmetric law.

**Result.** The sharp constant is $C_2 = 1.81837620155245\ldots$ (an enclosure of width $10^{-13}$). It is attained only at one law, up to relabeling and transposition, and that law is *not* symmetric: its two diagonal cells differ ($0.4698$ against $0.4204$). There, four deterministic codes tie: the constant code, either coordinate, and the indicator of the lighter diagonal cell. The symmetric candidate stops one tie short.

## What is checked, and how

| Claim | How it is checked |
|---|---|
| $C_2 > 1.8183$: some binary law has $T > 1.8183\,\tau$ | **Lean 4**, on Olson's own definitions of $T$, $\tau$ and laws ([lean/](lean/README.md), `BinaryLatents.exists_law_ratio_gt`). No `sorry`, no `native_decide`, standard axioms only. Rebuilds in about 15 s on top of Olson's project. This is above the best symmetric ratio, about 1.817917 (numerical). |
| $C_2 > 1.818376$ | [`witness.py`](experiments/E002-price/witness.py): an explicit law and latent, exact rational arithmetic with rigorous log bounds, all $256$ labeled codes |
| $C_2 < 1.8183762015525$, attained only at $p_*$ | A computer-assisted proof: the written analysis in [PROOF.md](experiments/E002-price/PROOF.md) §§2–7, plus [`verify.py`](experiments/E002-price/verify.py), an interval-arithmetic certificate over the middle range (outward-rounded integer arithmetic, with an optional second backend in Arb). Its inputs from Olson are lower bounds on $\tau$ that are kernel-checked in his Lean project, plus one inequality that is a paper proof there (the radial curvature (3.8), used in one tail; §6 says how to remove it). The new argument is not formalized in Lean. |
| Robustness of the certificate | [`stress.py`](experiments/E003-stress/stress.py): three other subdivision schedules and cell orders, and a negative control that a false bound of $1.6$ is rejected |
| Independent review | [reviews/R1-binary.md](reviews/R1-binary.md), a fresh Claude Opus 5.5 referee. It recomputed $\tau$ by direct optimization over latents with up to 4 labels, without Olson's formula. It searched 312,000 laws plus 28 local maximizations: nothing beats $K$, and the maximum sits at $p_*$. It also rechecked every constant in sympy and mutation-tested the verifier. Verdict: no blocking issues. Its three fixable points (citations and one paper-only input) are addressed in PROOF.md. |

## Reproduce

Python 3 with the standard library only, no network:

```sh
cd experiments/E002-price && python3 witness.py && python3 verify.py    # under a second each
cd ../E003-stress && python3 stress.py                                    # a few seconds
```

Expected output is in the `.log` files next to each script. `verify.py --arb` and `stress.py --arb` use python-flint 0.9.0 as a second arithmetic backend.

Lean (the lower bound): see [lean/README.md](lean/README.md). The project depends on Olson's repository at commit `a35ae22` and uses his definitions of $T$, $\tau$ and probability laws unchanged.

## Layout

| Path | Contents |
|---|---|
| [experiments/E002-price/](experiments/E002-price/) | The manuscript (PDF and its Markdown source), the verifier, the interval library, the rational witness, logs, and the exploratory search that found the law |
| [experiments/E003-stress/](experiments/E003-stress/) | The replication under altered subdivisions |
| [lean/](lean/) | Lean 4 proof of the lower bound on Olson's definitions |
| [reviews/](reviews/) | The independent referee report and its scripts |
| [site/](site/) | The interactive explainer (served by `main.py` for the live demo) |
| [lab/](lab/) | The lab's record: registrations made before the runs, logs, judgements and internal reviews |

## Credits

- The question comes from John Wentworth and David Lorell's natural-latents program. David Lorell posed the sum-of-errors version and proved the first constant ([stoch_to_det](https://github.com/DLorell/stoch_to_det)).
- Alexis Olson proved the binary stochastic optimum, the factor-two bound (in Lean) and the chord analysis that this proof adapts ([stochastic-to-deterministic-latents](https://github.com/AlexisOlson/stochastic-to-deterministic-latents)).
- Seinari's AI-assisted group (Talya and Sara) certified $C_2 > 1.8176$ in Lean and found the symmetric candidate ([issue #17](https://github.com/AlexisOlson/stochastic-to-deterministic-latents/issues/17)).
- Harwood and Gillen reported the earlier numerical peak near $1.82$ ([LessWrong, January 2026](https://www.lesswrong.com/posts/4q3kMfJHB4rxr3Z8m/small-steps-towards-proving-stochastic-deterministic-natural)).

## Provenance

The mathematics was produced by AI. A Codex lab (GPT-6.3 Astra), directed by Lorenzo Vella, found the law and wrote the proof and verifier between December 21 and 22, 2026; its registrations and logs are in [lab/](lab/). Claude Opus 5.5 audited the result, commissioned the independent review and formalized the lower bound in Lean with Claude Opus 5.5 subagents. No human has refereed the proof yet.

Credit line: Lorenzo Vella, with GPT-6.3 Astra (Codex) and Claude Opus 5.5. License: Apache-2.0, matching Olson's repository ([LICENSE](LICENSE)).
