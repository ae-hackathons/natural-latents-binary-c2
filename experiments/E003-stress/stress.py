"""Independently vary the domain covers and enumerate the labeled maps.
Use python3 stress.py from this folder. Add --arb for the optional backend.
"""

from pathlib import Path
import sys, random, itertools

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "E002-price"))
import verify as cert
from verify import R, E, dec


def enumerate_again(rng, K):
    # Larger rectangle also contains the narrower certified tie.
    x = R("0.02471729886845020080556373", "5e-20")
    v = R("0.10980780979351126267732400", "2e-21")
    u = cert.cubic(v, v * v / 4)
    d = ((1 - v) - ((1 - v) ** 2 - 4 * u * u).sqrt()) / 2
    a = 1 - v - d
    prob = (1 + 2 * x / (a - d)) / 2
    assert prob > 0 and prob < 1
    cells = list(range(4))
    rng.shuffle(cells)
    rows = [
        (j // 2, j % 2, k, p * f)
        for k, f in [(0, prob), (1, 1 - prob)]
        for j in cells
        for p in [(a, v / 2, v / 2, d)[j if k == 0 else 3 - j]]
    ]

    def entropy(data, indices):
        bins = {}
        for r in data:
            key = tuple(r[i] for i in indices)
            bins[key] = bins.get(key, 0) + r[-1]
        return sum(map(E, bins.values()))

    def score(data):
        H = lambda *idx: entropy(data, idx)
        return 2 * (H(0, 1) + H(0, 2) + H(1, 2)) - H(0) - H(1) - H(2) - 3 * H(0, 1, 2)

    tau = score(rows)
    assert tau > 0
    best_count = 0
    for code in itertools.product(range(4), repeat=4):
        H = score([(i, j, code[i * 2 + j], mass) for i, j, _, mass in rows])
        ratio = H / tau
        assert ratio > dec("1.8183762015524")
        if ratio < dec("1.8183762015525"):
            best_count += 1
            assert not (ratio > K or ratio < K)
        else:
            assert ratio > K + dec(".06")
    # four constant maps and 3*12 two-label maps
    assert best_count == 40
    print("cell order", cells, "tied labeled maps", best_count)


for seed in (7, 104729, 991):
    print("seed", seed)
    rng = random.Random(seed)

    def cut(a, b):
        t = (b - a + 2) // 3
        return rng.randint(a + t, b - t)

    K = cert.peak()
    enumerate_again(rng, K)
    cert.localbox(K, cut)
    cert.seam(cut)
    cert.tail()
    cert.certify(dec("1.816"), cut)
    try:
        cert.certify(dec("1.6"), cut)
    except AssertionError as e:
        assert (
            len(e.args) == 1
            and isinstance(e.args[0], list)
            and any(hi - lo == 1 for lo, hi in e.args[0])
        )
        print("negative control rejected at", e.args[0])
    else:
        raise AssertionError("False bound passed")
    print("PASS", seed)
