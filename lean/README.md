# Lean: the binary constant exceeds 1.8183

Two theorems, stated with Alexis Olson's definitions of `T` (the best deterministic score), `tau` (the infimum over
finite stochastic latents) and `IsPMF`, imported unchanged from
[stochastic-to-deterministic-latents](https://github.com/AlexisOlson/stochastic-to-deterministic-latents) at commit
`a35ae22`:

```lean
theorem BinaryLatents.exists_law_ratio_gt :
    ∃ p : Fin 2 × Fin 2 → ℝ, IsPMF p ∧ (18183 / 10000 : ℝ) * tau p < T p

theorem BinaryLatents.not_T_le_mul_tau :
    ¬ ∀ p : Fin 2 × Fin 2 → ℝ, IsPMF p → T p ≤ (18183 / 10000 : ℝ) * tau p
```

```
'BinaryLatents.exists_law_ratio_gt' depends on axioms: [propext, Classical.choice, Quot.sound]
'BinaryLatents.not_T_le_mul_tau' depends on axioms: [propext, Classical.choice, Quot.sound]
```

No `sorry`, no `native_decide`. This is above the best ratio on symmetric laws (about 1.817917, computed numerically by Seinari and by our
referee), the earlier candidate for the maximum. The previous Lean-checked lower bound was 1.8176 (Seinari).

**Witness.** The law is p = (4698, 549, 549, 4204)/10⁴. The latent mixes q₁ = (8450, 549, 549, 452)/10⁴ and its
diagonal swap with weights 2123/3999 and 1876/3999. In nats, the latent scores at most 0.190256489306 (Olson's
`latent_score_eq`, then `tau_le_score`), and every code scores at least 0.345946275047. The second bound comes from
an exact block decomposition of Olson's `detScore` for every code `Fin 2 × Fin 2 → Fin 4` (`CodeScore.lean`) and a
kernel `decide` over all 4⁴ codes. The fourteen logarithms are bracketed to 10⁻⁹ in `LogBounds.lean`, using Olson's
`logRatioSeries_enclosure` and Mathlib's `Real.log_two_near_10`.

| File | Lines | Contents |
|---|---|---|
| [BinaryLatents/Lower.lean](BinaryLatents/Lower.lean) | 265 | The witness, both bounds, the two theorems, and a proof outline |
| [BinaryLatents/CodeScore.lean](BinaryLatents/CodeScore.lean) | 199 | `log 2 · detScore p g` as a sum of one term per code label |
| [BinaryLatents/LogBounds.lean](BinaryLatents/LogBounds.lean) | 186 | Rational brackets on the logarithms |
| [AxiomsCheck.lean](AxiomsCheck.lean) | | `#check` and `#print axioms` with full names, and Olson's definitions printed |
| [REPLAY.log](REPLAY.log) | | The last from-scratch replay |

## Replay

```sh
lake exe cache get        # Mathlib's prebuilt files (Lean 4.33.0-rc2, Mathlib 51e6992, as pinned by Olson)
lake build                # once: builds Olson's project, about 3 minutes
./replay.sh               # deletes this project's build output, rebuilds it (about 15 s), checks axioms → REPLAY.log
```

[AGENTS.md](AGENTS.md) holds the rules the proving agent worked under. The statements were fixed before the proof was
written. Claude Opus 5.5 wrote the proof, and it was checked as above.
