# E003 log

Append-only. One line per event, written by `lab.py log`.

- 2026-12-22 13:45Z · Note · Created: Does the proof survive randomized subdivisions and arithmetic checks? [by director-binary]
- 2026-12-22 13:45Z · Registered · H1, H2 registered with priors 0.95, 0.94. Kill: Any coverage gap, alternative cheaper code, violated sign or negative control failure. [by runner-E003]
- 2026-12-22 13:45Z · Launch · step 0 started: Derive the prediction [by runner-E003]
- 2026-12-22 13:45Z · Step · step 0 pass: Identical bounds predicted for three fresh covers and relabelings. [by runner-E003]
- 2026-12-22 13:45Z · Launch · step 1 started: Check it against data [by runner-E003]
- 2026-12-22 13:46Z · Fact · E003:grid_pass = 3, 3 seeds · source stress.log [by runner-E003]
- 2026-12-22 13:46Z · Fact · E003:arb_pass = 3, 3 seeds · source stress-arb.log [by runner-E003]
- 2026-12-22 13:46Z · Fact · E003:encoders = 256, 3 seeds · source stress.py [by runner-E003]
- 2026-12-22 13:46Z · Fact · E003:ties = 40, 3 seeds · source stress.log [by runner-E003]
- 2026-12-22 13:46Z · Note · validity assumptions_stated pass: Kept prior theorem inputs fixed. Altered interval splits, entropy computations and permutations. [by runner-E003]
- 2026-12-22 13:46Z · Note · validity extra:control pass: Each run rejected 1.6 through an uncertifiable subbox. [by runner-E003]
- 2026-12-22 13:46Z · Step · step 1 pass: Every seed passed on both arithmetic backends. [by runner-E003]
- 2026-12-22 13:46Z · Result · H1 holds (All complete covers passed) ▸ N01.C1 [by runner-E003]
- 2026-12-22 13:46Z · Result · H2 holds (Direct costs reproduce the ratio) ▸ N01.C2 [by runner-E003]
- 2026-12-22 13:46Z · Result · Finding: Three new subdivision schedules pass with both arithmetic implementations. Counting labeled codes independently gives the expected multiplicities at the peak. [by runner-E003]
- 2026-12-22 13:46Z · Done · GO: All checks passed. The three seeds vary the program paths and use the same mathematics. [by runner-E003]
