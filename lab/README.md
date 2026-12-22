# The sharp cost of deterministic latents for two bits

**[Read the six-page manuscript](experiments/E002-price/BinaryLatents.pdf)** · [Source](experiments/E002-price/PROOF.md) · [Open the interactive chart](experiments/E002-price/explorer.html)

A computer-assisted proof draft of the sharp binary constant, approximately 1.81837620155245. A joint law with unequal diagonal entries attains the bound. The four tied strategies are the constant code, either coordinate, and an indicator for the lighter diagonal cell. The proof relies on Olson’s binary stochastic optimum. The original upper bound, symmetric prediction and earlier lower example are credited in the manuscript.

## Reproduce locally

From this directory, run the following with standard Python 3. No network access or installation is needed. The recorded runs used Python 3.13. Keep assertions enabled.

```sh
python3 experiments/E002-price/witness.py
python3 experiments/E002-price/verify.py
python3 experiments/E003-stress/stress.py
```

- **witness.py** is an independent rational lower bound. It tests all 256 labeled deterministic maps against an explicit randomized explanation.
- **verify.py** uses grid.py for integer interval arithmetic. It checks the numerical inequalities in the manuscript, including the root enclosure, partition scores, gradient comparisons and box covers. It does not formally verify the written analysis or the cited theorems.
- **stress.py** repeats the certificate on altered subdivisions and checks the latent mixture directly. The registered seeds change the verifier paths. Each run still covers the whole domain.

For a second arithmetic implementation, install python-flint 0.9.0 separately and pass `--arb` to verify.py or stress.py. Expected results are in the adjacent log files. The number of terminal boxes may vary. The optional explore.py search requires SciPy and is only a discovery tool.

This addresses the sum of three conditional information costs for two observed bits and any finite latent. The draft has undergone AI review. It has not been submitted, human-refereed or formalized in Lean.
