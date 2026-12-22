"""Step 1a: tau(p*) by direct minimisation over k = 2, 3, 4 labels; T(p*) over 15 partitions."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
from direct_tau import tau_direct, T_all, D_joint, D_cmi, partitions

pstar = np.array([0.469813393972, 0.054903904897, 0.054903904897, 0.420378796235])
pstar = pstar / pstar.sum()
print("p* =", pstar, "sum-1 =", pstar.sum() - 1)

# Consistency of the two score formulas on random latents.
rng = np.random.default_rng(1)
err = 0
for _ in range(200):
    k = rng.integers(1, 5)
    n = rng.dirichlet(np.ones(4 * k) * rng.choice([0.3, 1, 3])).reshape(4, k)
    err = max(err, abs(D_joint(n) - D_cmi(n)))
print("max |entropy expansion - literal CMI| over 200 random latents:", err)

TT = T_all(pstar)
items = sorted(TT.items(), key=lambda kv: kv[1])
print("partition scores (restricted growth strings, cells 00,01,10,11):")
for g, s in items:
    print("  ", "".join(map(str, g)), "%.12f" % s)
Tval = items[0][1]
print("T(p*) =", "%.12f" % Tval, " draft: 0.34596239634")
gap = items[4][1] - Tval
print("gap from 4th-best (tied) to 5th-best code:", items[4][1] - items[3][1], "5th - T:", gap)

claimed_tau = 0.19025897724
for k in (2, 3, 4):
    val, th = tau_direct(pstar, k=k, starts=150, rng=np.random.default_rng(k))
    print(f"k={k}: min D = {val:.13f}   diff from draft tau = {val - claimed_tau:+.3e}   T/tau = {Tval / val:.12f}")

# Show the optimal 2-label latent's components.
val, th = tau_direct(pstar, k=2, starts=150, rng=np.random.default_rng(99))
th = th.reshape(4, 2)
s = np.exp(th - th.max(1, keepdims=True))
s /= s.sum(1, keepdims=True)
n = pstar[:, None] * s
for l in range(2):
    pl = n[:, l].sum()
    print(f"component {l}: weight {pl:.9f}  law {n[:, l] / pl}")
