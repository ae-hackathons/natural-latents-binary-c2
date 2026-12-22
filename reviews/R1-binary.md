# Referee report R1: "The sharp cost of deterministic latents for two bits"

Reviewed: `lab/homes/binary/experiments/E002-price/PROOF.md` (22 Dec 2026), with
`verify.py`, `grid.py`, `witness.py`, `../E003-stress/stress.py` and their logs.
Cited work: Olson, `stochastic-to-deterministic-latents` at a35ae22.
The copies in `submission-binary/experiments/E002-price` and `E003-stress` are byte-identical
to the lab copies (checked with `cmp`).
Reviewer scripts are in `reviews/scripts/R1/`. Run each with `python -I <script>` (numpy, scipy,
sympy and mpmath needed). The scripts that load the draft find it at
`../../../experiments/E002-price` relative to themselves, or at `$DRAFT_DIR`. For the Arb runs,
use python-flint 0.9.0.

Status: complete (22 Dec 2026). Verdict in section 5.

## 1. Independent numerics (no use of Olson's formula)

Scripts: `direct_tau.py` (library), `step1_pstar.py`, `step1_search.py`, `step1_regions.py`.
τ is computed by minimising D(L) directly over stochastic kernels P(l | u,v) with k labels
(softmax logits, L-BFGS-B with an analytic gradient of the entropy expansion
D = 2H(UL)+2H(VL)+2H(UV)−3H(UVL)−H(L)−H(U)−H(V)). That expansion was checked against a literal
sum of three conditional mutual informations on 200 random latents (max difference 2.5e−15).
No cubic, contact law or score decomposition is used.

**τ(p\*) and T(p\*).** At the 12-digit p\* of the draft (renormalised):

| k labels | starts | min D(L) | minus draft τ = 0.19025897724 |
|---|---|---|---|
| 2 | 150 | 0.1902589772360 | −4.0e−12 |
| 3 | 150 | 0.1902589772360 | −4.0e−12 |
| 4 | 150 | 0.1902589772360 | −4.0e−12 |

The ±4e−12 is the rounding of p\* to 12 digits. Larger alphabets do not help. The optimiser's
2-label optimum has components (0.844976, 0.054904, 0.054904, 0.045216) and its diagonal swap,
with weights 0.5309 and 0.4691, which is the draft's q\* and the witness's q.

All 15 partitions at p\*: the constant code 0000, the two coordinate codes 0011 and 0101 and the
singleton 0001 (cell 11, the lighter diagonal) tie at 0.345962396337 (draft: 0.34596239634).
The next code is the singleton 0111 (the heavier diagonal cell) at +0.012112. The draft checks
"+0.012", so that test has a margin of only 1.1e−4, which is enough on a rectangle of width 1e−20.
T/τ at the rounded p\* = 1.818376201547, inside the claimed (…5524, …5525) up to the
p\* rounding.

**Search for T/τ > K** (`step1_search.py`, 7 min on 16 cores):
* 312,000 random laws: Dirichlet(0.3/1/3), uniform in the draft's (v,z,t) chart, and log-uniform
  v down to 1e−5 with z,t pushed towards 1. With 4 starts and k = 2, the best screening ratio is
  1.81505, at (0.4649, 0.0606, 0.0497, 0.4249). The peak is a sharp kink, so random sampling
  misses it. **No sampled law exceeds K.**
* Nelder–Mead maximisation of T/τ (τ re-optimised at every step) from the 24 best distinct
  sampled laws plus 4 hand-picked starts. The 12 best runs (I printed only those) all end within
  4e−6 of the same law, and the best five agree to 9 digits on
  (0.469813394, 0.054903905, 0.054903905, 0.420378796), with ratio 1.818376201552. The other
  seven stopped early, 3e−10 to 3e−7 below that ratio. Refining with 60 starts and k = 2, 3
  gives 1.818376201552. **The search found no maximiser other than p\* (up to symmetry), and
  no ratio above K.**
* Symmetric family a = d, b = c: max 1.817917013 at v = 0.110027864. This reproduces Seinari's
  1.817917 and is below K by 4.6e−4.
* Family b = c (two parameters): max 1.818376201552 at v = 0.10980780979, x = 0.02471729887.
  This is the draft's (v\*, x\*) to all 11 printed digits.

**Each region separately** (`step1_regions.py`; for each region, 4000 samples, then Nelder–Mead
from the 6 best, clipped to the region). These are the draft's intermediate claims:

| Region (chart v, z = y/v, t = 2x/(1−v)) | sup T/τ found | Draft's bound there |
|---|---|---|
| v ∈ [0.01, 0.107] | 1.797641 (at the face v = 0.107) | 1.816 (§5) |
| v ∈ [0.113, 0.14] | 1.805003 (at the face v = 0.113) | 1.816 (§5) |
| v ∈ [0.107, 0.113], y ≥ 0.02 | **1.814547** (at y ≈ 0.0207, x = 0) | 1.816 (§5) |
| v ∈ [0.107, 0.113], x ≥ 0.05 | 1.798457 | 1.816 (§5) |
| v ≤ 0.01 | 1.351310 | 9/5 (§6) |
| v ∈ [0.14, 0.5] | 1.677875 (at v = 0.14) | 9/5 (§6) |
| sparse laws, one zero cell (20,000 samples) | 1.559825 | 1.816 (§7) |

Every region respects the draft's bound. The tightest is the y = 0.02 face of the local box:
1.8145 against 1.816, a slack of 1.5e−3. The verifier certifies even K₀ = 1.8165 there (§4
below), which agrees with this. Outside the local box, the ratio stays below 1.816 everywhere I
looked.

**Conclusion of step 1:** independent direct optimisation reproduces τ(p\*), T(p\*), the
four-way tie and the location of the maximum. It finds nothing above K.

## 2. Dependencies on cited results

Ledger tiers are from `docs/claims.md` at a35ae22. "Lean" means a public, kernel-verified
declaration in Olson's tree. I checked the names exist with matching hypotheses, but did not
rebuild the Lean.

| Draft step | What it uses | Cited as | Ledger tier of the citation | Kernel-verified content that suffices |
|---|---|---|---|---|
| §2 score decomposition D(L) = W − Σ P(l) Φ(p\|l) | identity | "expanding the information terms" | (1.1), library | `latent_score_eq` |
| §2 the cubic, u > v, unique positive root | Olson Lemma 6.1 | Thm 6.6 | paper (inside BIN-TAU-EXACT) | `exists_unique_pos_root`, `isTopRoot_of_pos_root` |
| §2 τ = W − Φ(q) in the mixed regime | Olson Thm 6.6 | Thms 3.2, 6.6 | **BIN-TAU-EXACT: paper** | `tau_eq_contact`, `tau_eq_at_topRoot` (full support, ad ≥ bc) |
| §2 τ = I when ad ≤ u² | Olson Thm 6.6, constant branch | Thm 6.6 | **paper** | `tau_eq_self` / `tau_eq_at_topRoot` (full support) |
| §2 "useful global inequality" τ(p) ≥ W(p) − ℓ_q(p) for every p | tangent at a contact majorises Φ (Thm 3.2, 1⇒2, at q) + q constant-optimal | Thms 3.2, 6.6 | **paper** (BIN-CONSTANT-TEST, BIN-TAU-EXACT) | `tau_ge_of_majorizes` ∘ `majorizes_tangentCert_of_normBound` ∘ `normBound_of_positivityGate` ∘ `positivityGate_contactAt` (+ `contactAt_pos`) — a two-line composition with no single named theorem |
| §2 coefficients L₀, L_b, L_c, (A+j)(D+j) = g+j | Olson factor-two Lemma 3.1 | Lemma 3.1 | kernel (listed in the BIN-CENTER row) | `tangentCert_contact_values` |
| §3 existence of the tie, T(p\*) = I(p\*) | none (interval arithmetic) | — | — | — |
| §4 Φ(q)_v, Φ(q)_Y | gradient of the contact potential (Olson factor-two (3.3)); the draft re-derives it | "equal diagonal coefficients" | paper in the page | derivative lemmas in `CenterRayMargins` / `CenterDerivatives` (not checked in detail) |
| §5 tests "one"/"two" | global inequality only | §2 | see above | see above |
| §5 test "constant" | τ = I when ad ≤ u², monotonicity of u | Thm 6.6 | paper | `tau_eq_self` |
| §6 chord lemma (k = 9/5) | the draft's own second-derivative computation, adapted from Olson §2 | Olson §§2–5 | BIN-CHORD-CUT is kernel-verified, but only at k = 2. The draft re-derives it for general k (checked in §3 below) | — |
| §6, v ≥ 0.14: radial concavity | **Olson factor-two (3.8)**, v²k_c'' < v/s | [curv] | paper proof in the page. It is an ingredient of BIN-CENTER (kernel-verified). Lean has `chartContactSecondOrder_lt` and `hasDerivAt_rayHeightSlope`, but its own docstring says "the concavity along a ray … is stated by no declaration in this tree" | partly |
| §6, v ≤ 0.01 | contact identity (equal diagonal coefficients), chord formula, constant branch below D | §§2–3 | as above | as above |
| §7 sparse laws | boundary transfer | the draft's own argument | — | `T_le_mul_tau_of_forall_fullSupport` |
| §8 witness | nothing | — | — | — |

**Is BIN-TAU-EXACT needed?** No, not in its paper-only generality. The argument uses τ in two
directions:

* *Upper bound T ≤ Kτ.* This needs only **lower** bounds on τ. (i) The global inequality
  τ ≥ W − ℓ_q, with q the contact of a full-support reference law; along a chord
  ℓ_q(p) = Φ(q), so this also gives τ ≥ W − Φ(q) wherever §4 and §6 use the chord formula.
  (ii) τ ≥ I for full-support laws with ad ≤ u² (§5 "constant" test, chord points d < D,
  v > v_c). Both are kernel-verified for full-support laws, as listed above. Sparse laws are
  reached only through §7's limit, never through the formula. The draft's local argument (§4)
  and the chord lemmas (§6) are proved for the *formula* K(W − Φ(q)) − code; since
  τ ≥ W − Φ(q), they transfer to the true margins.
* *Sharpness, K\* ≥ K.* This needs only τ(p\*) ≤ W − Φ(q\*), which is elementary: mixing q\* and
  its diagonal swap (Φ(q⁺) = Φ(q⁻) because the two swapped laws have the same marginal
  entropies) is a feasible latent with exactly that score. `witness.py` does the same at a
  rounded rational law.

So the uniqueness of the optimal component measure (Thm 6.7), the general-support statement and
the rational test (Thm 4.1) are never used. **The only input the draft uses that is not
kernel-verified as a stated declaration is Olson's (3.8)** (radial curvature of the contact
potential), used only for v ≥ 0.14. Even that could be dropped: the draft's own §5 certificate
extends unchanged to v ∈ [0.14, 0.24] at K₀ = 1.8 (I ran it). Reaching v_c ≤ 1/3 would need a
different reference contact when the box centre leaves the mixed regime.

The draft, however, **cites the paper theorems** (Olson Thms 3.2 and 6.6), whose ledger tier is
`paper proof`, and never mentions the Lean declarations. As written, then, the proof formally
rests on paper-only rows. That is fixable by citation (see issue F2).

**Is "τ ≥ W − ℓ" justified as written (§2, lines 67–70)?** Mostly, with one missing premise.
* "Its tangent ℓ majorizes Φ … a failure at r would improve the constant latent by decomposing q
  into a small mass at r and the compensating law near q, by differentiation." This is the proof
  of Olson Thm 3.2 (1 ⇒ 2) applied at q. It is valid because q has full support
  (A, D, b, c > 0 when b, c > 0 and u < m), so q − εr stays a law for every r in the closed
  simplex.
* The premise **"A contact q is constant-optimal" is asserted without argument.** It is true:
  for the reference law (m, b, c, m) with u < m, Thm 6.6 says an optimal latent has components
  q⁺ and q⁻. Any component of an optimal latent is constant-optimal, because by the
  decomposition, refining that component would lower the score of the whole latent.
  (Alternatively, `positivityGate_contactAt` proves the majorisation directly.) This needs a
  sentence and a citation.
* "Consequently τ(p) ≥ W(p) − ℓ(p) for every table p" then follows, because ℓ is linear on the
  simplex: Σ P(l) ℓ(p\|l) = ℓ(p). This holds for sparse p too, since the majorisation is on the
  whole closed simplex (Lean's `Majorizes` quantifies over all PMFs).

## 3. Analytic steps

Scripts: `step3_algebra.py` (sympy and 40-digit checks, all PASS), `step3_local.py` (section 4
formulas by finite differences, inequalities sampled), `step3_smallv.py` (§6 small-v identities
and intermediate bounds, at 60 digits, for v down to 1e−12).

**§2 Reduction and singleton formula — correct.**
* The 8-element relabelling/transposition group reaches ad ≥ bc, a ≥ d, b ≥ c. T and τ are
  invariant under it.
* The identity D(g) − I = 2H(g|U) + 2H(g|V) − H(g) for deterministic g is correct.
* Singleton 11: H(g|U) = F(c,d) and H(g|V) = F(b,d). Both displayed forms of S agree with the
  direct computation (sympy, two rational laws).
* W = B(a) + B(d) holds, and so does (A+j)(D+j) = g + j with g = u² − w = u²/(s+u) on the cubic
  (sympy).
* The tangent coefficients at a computed contact equal (L₀, L_b, L_c, L₀) to 1e−30.

**§3 Poincaré–Miranda and the 15 partitions — correct.**
* Both face derivatives match sympy: (I−C)_x = 3 log((1−2x)/(1+2x)) − 2 log(d/a) and
  (S−I)_v = 2 log(2d/v) + ½ log((1−d)/d).
* `peak` evaluates the mean-value form at the face midpoint, with the derivative enclosed over
  the whole face. It checks the four face signs strictly, which is the PM hypothesis.
* `partitions("0")` yields exactly the 15 restricted-growth strings.
* The score formula D(g) = 2H(g,U) + 2H(g,V) − H(g) − H(U) − H(V) − J is implemented
  verbatim, and the other 11 codes are compared with I + 0.012 over the whole rectangle.
  The true gap is 0.012112 (§1).
* The mixed-regime check (ad > u²) and τ > 0 are asserted, and the K enclosure is taken over
  the whole rectangle, so it contains K at any root.

**§4 Local argument — correct, and it covers every direction.**
* All nine derivative formulas (M_v, N_v, P_v, M_X, N_X, 2x(P_X − M_X), M_Y, N_Y, P_Y) agree with
  central finite differences of K(W − Φ(q)) − code to relative error 3e−22, at three interior
  points. I also re-derived each by hand.
  - R_X uses atanh(2x+y) + atanh(2x−y) = atanh(x/Z), with Z = ¼ + X − Y/4.
  - R_Y uses t = 2(ad − w) + v = ½ − 2X + Y/2.
  - Φ(q)_v = (3/2) log(u²/w) comes from P_bP_c = u³K.
* Sampling 1508 points of the box, the ten inequalities hold with slack ≥ 0.085. The smallest
  slack is for 2x(P_X − M_X) > 0, at the corner (0.107, 0.05, 0.02).
* Case logic. The root has Y = 0, so every displacement has ΔY ≥ 0.
  - ΔX ≤ 0, r ≥ 0: M_X ≤ 0.37 M_v with ΔX ≤ 0 gives M_XΔX ≥ 0.37 M_vΔX, and M_Y ≥ −2M_v with
    ΔY ≥ 0, so dM ≥ M_v r.
  - ΔX ≤ 0, r < 0: likewise dN ≥ N_v r > 0.
  - ΔX > 0, r ≥ 0: dM ≥ M_v r + M_XΔX > 0.
  - ΔX > 0, r < 0: dP ≥ P_v r + P_XΔX > 0.
  - When r = 0 and ΔX ≤ 0, strictness comes from the strict inequalities times a nonzero ΔX
    or ΔY.
* **Boundary x = 0.** M, N, W, J and R are even in x, hence analytic in X. Φ(q) does not depend
  on x. So M_X and N_X are valid at X = 0, and the verifier uses the series for atanh(√t)/√t.
  P contains h(d) and B(d) with d = m − x. These are not even in x (their x-derivative at
  x = 0 is nonzero), so P_X = P_x/(2x) blows up at X = 0.
  P is used only when ΔX > 0, where X ≥ X\* > 0 along the whole segment. The draft's sentence
  "Only P_X needs the x > 0 restriction" is exactly right. The same evenness holds in y, so the
  Y = 0 face is fine.
* The box is convex in (v, X, Y), so segments stay inside it. Mixed regime and positivity are
  asserted on every sub-box.
* The uniqueness step (two roots would each have a strictly larger ratio than the other) is
  valid, because `localbox` is run with the whole K interval.

**§5 Concave lower bounds and corner step — correct.**
* K₀τ − I ≥ K₀(W − ℓ) + J − H₁ − H₂. The step uses R = e(a+b) + e(c+d) + e(a+c) + e(b+d)
  ≤ H₁ + H₂, by tangent lines of the concave e.
* K₀τ − S ≥ K₀(W − ℓ) − B(d) − H₁ + e(a) + e(1−d).
* K₀τ − C ≥ K₀(W − ℓ) − W/2, using T ≤ min(coordinate codes) ≤ C.
* Concavity of the three right-hand sides:
  - W, J and B(·) are sums of e or of perspectives F of h, hence concave.
  - K₀W − B(d) = (K₀−1)B(d) + K₀B(a), with K₀ > 1, and (K₀ − ½)W is concave.
  - e(a) and e(1−d) are concave; ℓ and the tangent lines are affine.
* The law p(v,z,t) is affine in each argument separately, so the image of a box lies in the
  convex hull of its 8 corner images. A concave function positive at the corners is positive
  on the hull. This holds even where corners fall outside the normalised region: the bounds
  hold for every law, and the majorisation holds on the closed simplex.
* The mixture test (a fixed convex combination of concave functions) and the "constant" test
  are valid. In the constant test:
  - ad is maximised at (v_lo, t_lo).
  - u(v, w) increases in v (since f_v = w − u² < 0 at the root, as u ≥ v ≥ 2√w) and in w.
  - √H < v ≤ u, or f(√H) < 0 at (v_lo, w_lo), gives ad ≤ u².
  - w = 0 is handled.
* Corner laws with c = 0 or d = 0 are computed exactly (1 − z is exactly 0 in both backends),
  so `E` returns 0 and no log of an interval containing 0 is taken.

**§6 Tails — correct, all constants verified.**
* Chord lemma: λM₀'' = −(2k+1)s + (k+1)Σ(s+2j)λ/(λ + j(s+j)) and the displayed M₁'' both match
  sympy at two rational points with symbolic k. The second identity uses
  1/((a+b)(c+d)) + 1/((a+c)(b+d)) = Σ_j (s+2j)/((a+j)(d+j)).
  - M₀ is symmetric about a = m (R is invariant under a ↔ s−a because s + b = 1 − c).
  - The summands increase in λ, so M₀'' changes sign at most once (+ to −) on [m, A], and M₀
    is unimodal there.
  - M₁'' < 0 as argued: the first three terms vanish at b = c = 0 and have negative partial
    derivatives in b and c.
* v ≥ 0.14: J'' = −1/(vs) and R'' = −2z²/(1 − v²z²) at the centre (sympy). The bound
  z²/(1−v²z²) ≤ 1/(1−v²) is used silently, then
  −(k+1)v/s + 2(k+1)v²/(1−v²) = −(k+1)v/(1+v) (sympy). The centre leaves the mixed regime at
  v_c = 1/(2 + √(4 − 3z²)), where f(m) = 0 (checked). The argument is: concavity, plus
  M₀ ≥ 0 at the seam and at v_c (where M₀ = (k−1)I), plus the chord lemma.
* v ≤ 0.01: every numerical claim was rechecked in `step3_algebra.py`:
  - 0.8v^{2/3} < 0.04, and 0.512 − 0.64·0.22 − 0.26 > 0.
  - D < 0.0033, A > 0.985, D < 0.15v, w < Du, L > 6.5.
  - (h(D) − 2B(D))/D > −3.023, and G(2D) − G(D) > −0.011D.
  - J₃(2D) < 0.041D, and U increasing from 0 to 2 − 2log2.
    U'(r) = log(1+2/r) − 2/(1+r) > 0 because its derivative is −2/(r(r+2)(1+r)²) < 0 and it
    tends to 0.
  - U(1) > 0.5, and 6.98 < B(2D)/D ≤ L + 0.021 + 4 − 4log2.
  - M₁(2D)/D > 0.0818, I(2D) > 5.86D, I(2D) − τ(2D) ≤ 1.159D, M₀(2D) > 1.9D.
  - B(m) > 3v, J₃(m) < 0.081D, M₁(m)/v > 0.31.
  At 60 digits on 28 sample chords (v = 1e−2 … 1e−12, z up to 0.999):
  - The three chord identities for I, S and τ hold to 1e−59, and the contact identity to 1e−43.
  - The extreme observed values are D/v ≤ 0.111, u/v^{2/3} ≤ 0.715 and
    (h(D) − 2B(D))/D ≥ −2.9998 (the bound −3.023 is fairly tight).
  - Also B(2D)/D − L − log A ∈ [0.76, 1.23] ⊂ [0.5, 1.248], M₁(2D)/D ≥ 1.69, M₀(2D)/D ≥ 3.5
    and M₁(m)/v ≥ 2.66.
* Cosmetic: the line "For completeness, put k_c = −Φ(q)" introduces a step the proof needs, so
  "for completeness" is misleading.

**§7 Sparse laws and uniqueness — correct.**
* The ε-mixture with a fresh latent label is a valid latent for p_ε, and its score is
  continuous in ε (finite alphabet). T is a finite minimum of continuous functions.
* The local box and its 8 images are compact in the open simplex, so p_ε eventually leaves
  them.
* This is Olson's boundary transfer, which is kernel-verified as
  `T_le_mul_tau_of_forall_fullSupport`.
* Strictness: T ≤ 1.816τ < Kτ outside the local box, and T < Kτ off the root inside it. This
  gives uniqueness at positive cost.
* Independent laws give T = I = 0.

## 4. Verifier soundness

**Reproduction.** I ran each from its own directory, without `-I`:
* `python verify.py` (0.5 s): its output is identical to verify.log.
* `python verify.py --arb` (python-flint 0.9.0, in a separate venv): its output is identical to
  arb.log.
* `python witness.py`: it reproduces witness.log.
* `python ../E003-stress/stress.py` (3.7 s): its output is byte-identical to stress.log.

**grid.py** (read line by line, then `step4_grid.py`):
* *Outward rounding.* `+` and `−` are exact on the integer grid. `*` takes floor(min)/ceil(max)
  of the four endpoint products. `/` asserts that the divisor excludes 0 and takes
  floor/ceil of the four quotients; Python's `//` and `ceildiv` are correct for negative
  divisors. `R(t, r)` widens by max|r|. Decimal strings and floats enter through exact
  `Fraction`s.
* *log.*
  - `series(a, b)` encloses S·log(a/b) for 1 ≤ a/b ≤ 2. It takes z = (a−b)/(a+b) ≤ 1/3,
    floors and ceils z and z², accumulates floor/ceil term by term over k = 1, 3, …, 69, and
    returns (2·lo, 2·hi + 1).
  - The omitted tail is 2Σ_{k≥71} z^k/k ≤ 2·3⁻⁷¹·(9/8)/71 = 18/(8·71·3⁷¹) ≈ 4.2e−4 of a grid
    unit, so the "+1" covers it, and the static assert checks this.
  - `logint` reduces n/S by 2^k to [1, 2), using the bit lengths and then one doubling. It
    adds k·[ln2_lo, ln2_hi] with min/max, which is right for either sign of k. `R.log` uses
    lo's lower and hi's upper end; log is monotone, and `assert n > 0` fails closed.
* *sqrt.* lo is isqrt(lo·S) (floor); hi is isqrt(hi·S) + [h² < hi·S] (ceil). The direction is
  correct, and isqrt raises on negatives.
* *Randomised containment test* (20,000 draws across 30 orders of magnitude, plus wide
  intervals and the series endpoints a/b = 1, 2, 1 ± 1e−40): 0 failures for log, ×, ÷, −,
  negation and sqrt. Exact Fractions served as the reference; for log I used 80-digit mpmath
  on irrational values. The widest log enclosure was 5.3e−29, for arguments near 1e−30.
* *Arb backend.* `arb(mid, rad)` with an arb radius rounds the radius up (tested:
  rad(1e−10 ± 1e−20) → 1.0000000014e−10). `lower()`/`upper()` are exact endpoints, and
  comparisons are "certainly" comparisons.

**verify.py — each test against the text:**
* `peak`: as in §3 of this report.
* `local`: the expressions are exactly those displayed in the draft's §4. The ten returned
  conditions are the displayed inequalities, with P_X > 0 implemented as `Mx > 0` and
  `Sdiff > 0`. The u enclosure `span(cubic(v_lo, w_lo), cubic(v_hi, w_hi))` uses the
  monotonicity of u in (v, w) correctly, w being enclosed over the box.
* `arc`: degree-4 truncation plus the ball R(0, |t|⁵/(11(1−|t|))), with |t| < 0.1 asserted. It
  is valid for t of either sign.
* `localbox` starts at [0.107, 0.113] × [0, 0.05] × [0, 0.02] and uses exact sub-boxes
  R(lo+hi, hi−lo)/2·10⁶. A box splits only when its tests fail, and keeps both halves.
* `corners` implements the three bounds of §5 term for term: bound 0 = m + J − H₁ − H₂,
  bound 1 = m − B(d) − H₁ + e(a) + e(1−d), bound 2 = m − W/2. The plane is
  (a+d)L₀ + bL_b + cL_c, and the tangent lines are j₀ − (1 + log j₀)j at the centre's masses.
* `certify`:
  - The slabs [0.01, 0.05, 0.10, 0.107, 0.113, 0.14] are contiguous, and z, t each run over
    [0, 10⁹]/10⁹ = [0, 1].
  - Every split keeps both children and asserts l < mid < r. A box of width 1 that cannot be
    certified raises an AssertionError (fail-closed).
  - The referral condition implies v ∈ [0.107, 0.113], x = (1−v)t/2 ≤ (1−v_lo)t_hi/2 ≤ 0.05
    and y = vz ≤ v_hi·z_hi ≤ 0.02.
  - The constant test is as in §3 of this report.
* `seam`: v = 0.14 and t = 0 are fixed, z covers [0, 1] by bisection, and bound 0 is used with
  multiplier 9/5.
* *Floating point:* it appears only in
  - the bisection guess in `cubic` (validated by an interval sign change; the root is unique
    because w > 0),
  - the `combo` weight (converted exactly, then checked in [0, 1] and positive by intervals),
  - and split heuristics.
  No sign, coverage or weight decision rests on a float.

**Mutation tests** (`step4_perturb.py`): verify.py is copied textually, edited, and re-run in
both backends with identical outcomes.

| Mutation | Result |
|---|---|
| baseline | pass |
| PM centre shifted by 2.5 radii in x, or by 3 radii in v | **fails** (face sign) |
| claimed lower decimal raised to 1.81837620155245 | **fails** |
| 15-partition margin .012 → .0122 (true gap .012112) | **fails**; .0121 passes |
| local constant 0.37 → 0.30, or −2 → −1 | **fails** (at v = 0.107, x ≤ 6e−6) |
| §5 referral narrowed to v ≥ 0.110, to y ≤ 0.002, or removed | **fails** near p\* (v = 0.10977) |
| K₀ = 1.6 (stress control), K₀ = 1.81 | **fails** (1.81 fails at y ≈ 0.020, where the true sup is 1.8145) |
| seam multiplier 3/2 | **fails** |
| constant test disabled, or +J dropped from bound 0 | **fails** |
| K₀ = 1.8165 | passes: the slack outside the local box is real, consistent with my sup of 1.8145 |
| local box enlarged to v ∈ [0.09, 0.13] | passes (§4 is robust) |
| §5 run down to v = 0.005, or up to v = 0.16 (also 0.24 at K₀ = 1.8) | passes |
| mixture test disabled | passes (bisection compensates) |

The verifier fails when a constant, a box or a claimed digit is pushed past the truth, and
passes on harmless changes. **I found no soundness defect in the verifier.**

**Robustness nits (cosmetic):**
1. `verify.py` has K₀ = 1.816 in two places: the guard `assert K > dec("1.816")` and the call
   `certify(dec("1.816"))`. Raising the second alone above K would still pass and would be
   unsound for the sharp claim. Use one constant.
2. `grid.series` hard-codes 35 terms and its tail bound separately. The static assert ties them
   only through the literal 71.
3. `witness.py`'s log series (17 terms, tail 2z³⁵/(35(1−z²))) is also correct.

## 5. Verdict

**Blocking issues: none found.**

**Fixable:**
* **F1 — §2, PROOF.md lines 67–70.** The premise "A contact q is constant-optimal" is stated
  without proof.
  - Fix: add that q is a component of an optimal latent of the reference law (m, b, c, m) with
    u < m (Olson Thm 6.6), and that any component of an optimal latent is constant-optimal by
    the score decomposition. Or cite `positivityGate_contactAt` +
    `majorizes_tangentCert_of_normBound` directly.
  - Also say explicitly that the reference must have b, c > 0 and u < m, so that q has full
    support. This is what the differentiation step needs.
* **F2 — §2 and Sources.** The stochastic optimum is cited only as Olson Thms 3.2/6.6, which the
  ledger marks `paper proof` (BIN-CONSTANT-TEST, BIN-TAU-EXACT). The proof needs only:
  - τ ≥ W − ℓ_q for full-support contacts,
  - τ ≥ I for full-support laws with ad ≤ u²,
  - an explicit latent for sharpness.
  The first two are kernel-verified (`tau_ge_of_majorizes`, `majorizes_tangentCert_of_normBound`,
  `normBound_of_positivityGate`, `positivityGate_contactAt`, `contactAt_pos`, `tau_eq_self` /
  `tau_eq_at_topRoot`, `tangentCert_contact_values`, `latent_score_eq`,
  `T_le_mul_tau_of_forall_fullSupport`). Cite these, and state that the uniqueness and
  general-support parts of BIN-TAU-EXACT are not used. As written, a reader checking the
  ledger would conclude the proof rests on paper-only rows, which overstates its dependence.
* **F3 — §6 "Large disagreement", PROOF.md lines 211–215.** This step uses Olson factor-two
  (3.8). Its ledger status is a paper-proof lemma inside BIN-CENTER; Lean has the chart
  inequality `chartContactSecondOrder_lt` and the ray derivatives, but no declaration of the
  radial concavity. Either state that status, or remove the dependency by extending the §5
  certificate past v = 0.14. It already passes unchanged up to v = 0.24 at K₀ = 1.8. Reaching
  v_c ≤ 1/3 needs a reference contact when the box centre is constant-optimal, or the
  "constant" test applied first.

**Cosmetic:**
* C1 — §6 line 211: "For completeness" introduces a step the proof needs.
* C2 — §6 line 213: the bound z²/(1−v²z²) ≤ 1/(1−v²) (z ≤ 1) is used without being stated.
* C3 — §5 bullet 3: "Every normalized point has ad ≤ u²". The test actually proves it for every
  point of the box, which is stronger and fine; say so.
* C4 — verify.py lines 371/375: the constant 1.816 appears twice. Use one constant for the
  guard and for `certify`.
* C5 — §3: the "+0.012" separation of the 11 other codes has true size 0.012112. Quoting the
  number would help a reader judge it.
* C6 — §2: "contact" is used before it is defined. Define q as "the contact law" where A, D
  are introduced.

**Do I believe the theorem?** Yes.
* Every analytic identity and numerical constant I rechecked is right: §2's identities, the
  §3 face derivatives, all nine §4 derivative formulas, the §4 case analysis, the §5
  concavity and corner step, the §6 chord second derivatives and the 25-odd tail constants,
  and the §7 limit.
* The interval verifier is sound on reading and under randomised and mutation testing, and
  reproduces in both backends.
* Direct optimisation of τ, using neither the cubic nor the score decomposition, reproduces
  τ(p\*) to 4e−12 and the four-way tie. Over 312,000 sampled laws and 28 local maximisations,
  it finds nothing above K = 1.81837620155245, with the global maximum at p\*.
* The issues above concern citation hygiene and one paper-level input (3.8), which could be
  removed. None of them affects correctness.

