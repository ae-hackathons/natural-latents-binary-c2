"""Step 3, section 6 (v <= 0.01): check the chord identities and the intermediate bounds
at sample laws, down to v = 1e-12, in 60-digit arithmetic."""

import mpmath as mp

mp.mp.dps = 60
e = lambda t: -t * mp.log(t) if t > 0 else mp.mpf(0)
h = lambda t: e(t) + e(1 - t)
F = lambda t, j: e(t) + e(j) - e(t + j)

worst = {}
for v in [mp.mpf(10) ** (-q) for q in (2, 3, 4, 6, 9, 12)] + [mp.mpf("0.0073")]:
    for z in (mp.mpf(0), mp.mpf("0.3"), mp.mpf("0.9"), mp.mpf("0.999")):
        b, c = v * (1 + z) / 2, v * (1 - z) / 2
        w, s = b * c, 1 - v
        u = mp.findroot(lambda q: q**2 * (q - v) - w * (q + s), v + v ** (mp.mpf(2) / 3))
        rho = mp.sqrt(s * s - 4 * u * u)
        A, D = (s + rho) / 2, (s - rho) / 2
        m = s / 2
        B = lambda t: F(t, b) + F(t, c)
        G = lambda t: B(s - t)
        J3 = lambda t: e(s - t + b) + e(s - t + c) - e(s - t) - e(s - t + v)

        def law(t):
            return [s - t, b, c, t]

        def scores(p):
            a_, b_, c_, d_ = p
            J = sum(map(e, p))
            R = h(a_ + b_) + h(a_ + c_)
            return R - J, 2 * J - R, 3 * J - 2 * R

        Iq, Wq, Phiq = scores([A, b, c, D])
        assert abs(Iq - (Wq - Phiq)) < mp.mpf(10) ** -50
        for t in (D, 2 * D, (D + m) / 2, m):
            I, W, Phi = scores(law(t))
            S = I + 2 * B(t) - h(t)
            tau = W - Phiq
            d1 = abs(I - (h(t) - B(t) + J3(t)))
            d2 = abs(S - (B(t) + J3(t)))
            d3 = abs(tau - (B(t) + G(t) - G(D) + h(D) - 2 * B(D) + J3(D)))
            worst["identities"] = max(worst.get("identities", 0), d1, d2, d3)
        L = -mp.log(D)
        lhs = 2 * sum(mp.log(1 + j / D) for j in (b, c))
        rhs = L + mp.log(A) + 2 * sum(mp.log(1 + j / A) for j in (b, c))
        worst["contact identity"] = max(worst.get("contact identity", 0), abs(lhs - rhs))
        k = mp.mpf(9) / 5
        tau = lambda t: B(t) + G(t) - G(D) + h(D) - 2 * B(D) + J3(D)
        Ifun = lambda t: h(t) - B(t) + J3(t)
        Sfun = lambda t: B(t) + J3(t)
        vals = {
            "D/v (draft < 0.15)": D / v,
            "u/v^(2/3) (draft < 0.8)": u / v ** (mp.mpf(2) / 3),
            "(h(D)-2B(D))/D (draft > -3.023)": (h(D) - 2 * B(D)) / D,
            "B(2D)/D - L - logA (draft in [0.5, 0.021+4-4log2])": B(2 * D) / D - L - mp.log(A),
            "M1(2D)/D (draft > 0)": (k * tau(2 * D) - Sfun(2 * D)) / D,
            "I(2D)/D (draft > 5)": Ifun(2 * D) / D,
            "M0(2D)/D (draft > 0)": (k * tau(2 * D) - Ifun(2 * D)) / D,
            "M1(m)/v (draft > 0)": (k * tau(m) - Sfun(m)) / v,
        }
        for kname, val in vals.items():
            lo, hi = worst.get(kname, (mp.inf, -mp.inf))
            worst[kname] = (min(lo, val), max(hi, val))

for kname, val in worst.items():
    if isinstance(val, tuple):
        print("%-55s range [%s, %s]" % (kname, mp.nstr(val[0], 6), mp.nstr(val[1], 6)))
    else:
        print("%-55s max error %s" % (kname, mp.nstr(val, 3)))
print("0.021 + 4 - 4 log 2 =", mp.nstr(0.021 + 4 - 4 * mp.log(2), 6))
