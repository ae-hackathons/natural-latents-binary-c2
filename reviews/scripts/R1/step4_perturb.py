"""Step 4: mutate verify.py textually and check that the certificate fails when it should.

Usage: python -I step4_perturb.py [--arb]   (Arb needs python-flint 0.9.0)
The draft directory is found relative to this file (../../../experiments/E002-price) or
via the environment variable DRAFT_DIR.
"""

import os, sys, types, io, contextlib, time
from pathlib import Path

here = Path(__file__).resolve().parent
draft = Path(os.environ.get("DRAFT_DIR", here.parent.parent.parent / "experiments" / "E002-price"))
sys.path.insert(0, str(draft))
SRC = (draft / "verify.py").read_text()
MAIN = SRC.index('if __name__ == "__main__":')
BODY = SRC[:MAIN]


def load(repls):
    src = BODY
    for old, new in repls:
        assert src.count(old) == 1, ("pattern not unique", old)
        src = src.replace(old, new)
    mod = types.ModuleType("verify_mut")
    exec(compile(src, "verify_mut", "exec"), mod.__dict__)
    return mod


def run(name, repls, steps, expect):
    t = time.time()
    try:
        m = load(repls)
        with contextlib.redirect_stdout(io.StringIO()):
            K = m.peak()
            for s in steps:
                s(m, K)
        got = "pass"
        detail = ""
    except (AssertionError, ValueError, ZeroDivisionError) as e:
        got = "FAIL"
        detail = type(e).__name__ + (": " + str(e.args[0])[:70] if e.args else "")
    ok = "as expected" if got == expect else "UNEXPECTED"
    print(f"{name:58s} {got:4s} ({ok}, {time.time() - t:.1f}s) {detail}")
    return got == expect


loc = lambda m, K: m.localbox(K)
seam = lambda m, K: m.seam()
cert = lambda K0: (lambda m, K: m.certify(m.dec(K0)))
results = []
R = lambda *a: results.append(run(*a))

R("baseline (unchanged)", [], [loc, seam, cert("1.816")], "pass")
R("PM rectangle: x centre shifted by +1e-19 (2.5 radii)", [('R("0.02471729886845020080556373", "4e-20")', 'R("0.02471729886845020090556373", "4e-20")')], [], "FAIL")
R("PM rectangle: v centre shifted by +3e-21 (3 radii)", [('R("0.10980780979351126267732400", "1e-21")', 'R("0.10980780979351126268032400", "1e-21")')], [], "FAIL")
R("claimed lower decimal raised to 1.81837620155245", [('dec("1.8183762015524") < K', 'dec("1.81837620155245") < K')], [], "FAIL")
R("15-partition margin raised from .012 to .0122", [('i + dec(".012")', 'i + dec(".0122")')], [], "FAIL")
R("15-partition margin .0121 (true gap .012112)", [('i + dec(".012")', 'i + dec(".0121")')], [], "pass")
R("local: slope constant 0.37 -> 0.30", [("Mx < rat(37, 100) * Mv", "Mx < rat(30, 100) * Mv"), ("Cx < rat(37, 100) * Cv", "Cx < rat(30, 100) * Cv")], [loc], "FAIL")
R("local: Y-constant -2 -> -1", [("My > -2 * Mv", "My > -1 * Mv"), ("Cy > -2 * Cv", "Cy > -1 * Cv"), ("Sy > -2 * Sv", "Sy > -1 * Sv")], [loc], "FAIL")
R("local box enlarged to v in [.09,.13]", [("check([(107000, 113000), (0, 50000), (0, 20000)])", "check([(90000, 130000), (0, 50000), (0, 20000)])")], [loc], "pass")  # informative: section 4's inequalities hold on a larger box
R("certify: referral narrowed to v >= .110 (excludes p*)", [("vl >= 107000000", "vl >= 110000000")], [cert("1.816")], "FAIL")
R("certify: referral narrowed to y <= .002", [("vh * zh <= 20000000 * UNIT", "vh * zh <= 2000000 * UNIT")], [cert("1.816")], "FAIL")
R("certify: referral removed entirely", [("vl >= 107000000\n", "False and vl >= 107000000\n")], [cert("1.816")], "FAIL")
R("certify: slab (5,10) added, i.e. v down to .005", [("for l, h in ((10, 50),", "for l, h in ((5, 10), (10, 50),")], [cert("1.816")], "pass")  # informative: section 5 also reaches v = .005
R("certify: slab (140,160) added, i.e. v up to .16", [("(113, 140)):", "(113, 140), (140, 160)):")], [cert("1.816")], "pass")
R("certify with K0 = 1.6 (stress.py's negative control)", [], [cert("1.6")], "FAIL")
R("certify with K0 = 1.81", [], [cert("1.81")], "FAIL")
R("certify with K0 = 1.8165", [], [cert("1.8165")], "pass")  # informative: slack outside the local box
R("seam with multiplier 3/2", [("rat(9, 5)))", "rat(3, 2)))")], [seam], "FAIL")
R("constant test disabled", [("stats[\"constant\"] += 1\n            return", "pass")], [cert("1.816")], "FAIL")
R("mixture test disabled", [("if combo(rows, 1) or combo(rows, 2):", "if False:")], [cert("1.816")], "pass")
R("bound 0 corrupted: drop +J", [("yield (m + J - s", "yield (m - s")], [cert("1.816")], "FAIL")

print("all outcomes as expected" if all(results) else "SOME OUTCOMES UNEXPECTED")
