#!/bin/zsh
# From-scratch replay of the Lean lower bound in this directory. Writes REPLAY.log.
#   ./replay.sh     delete this project's own build output, rebuild, check axioms
# Needs elan (Lean 4.37.1), the pinned packages, and Mathlib's prebuilt files: run `lake exe cache get` once first.
# Reuse any built dependencies. Lake builds the required upstream modules on the first run.
set -eu
setopt pipefail
cd ${0:A:h}
export PATH=$HOME/.elan/bin:$PATH
L=REPLAY.log
{
echo "Replay of the BinaryLatents Lean results"
echo "date: $(date -u +%Y-%m-%dT%H:%MZ)"
echo "toolchain: $(cat lean-toolchain)   $(lean --version)"
echo "dependencies (lake-manifest.json):"
python3 -I -c "import json;[print('  ',p['name'],p['rev']) for p in json.load(open('lake-manifest.json'))['packages']]"
echo "dependency sources modified: $(for d in .lake/packages/*/; do git -C $d status --porcelain --untracked-files=no; done | wc -l | tr -d ' ') files"
echo; echo "line counts:"; wc -l BinaryLatents/*.lean | sed 's/^/  /'
echo; echo "lines using sorry/admit/axiom/native_decide/ofReduceBool in .lean files: $(grep -rnE --include='*.lean' '\b(sorry|admit)\b|^\s*axiom\b|native_decide|ofReduceBool' BinaryLatents BinaryLatents.lean | grep -v 'no `native_decide`' | wc -l | tr -d ' ')"
echo; echo "\$ rm -rf .lake/build && lake build BinaryLatents"
rm -rf .lake/build
start=$(date +%s)
# Lake repeats the same Mathlib import warning for multiple importers.
lake build BinaryLatents 2>&1 | awk '
  /^✔ \[[0-9]+\/[0-9]+\] (Replayed|Built) (Mathlib|Batteries|Aesop|Qq|Plausible|ProofWidgets|ImportGraph|LeanSearchClient|Cli)/ {next}
  /^warning: .*imports .Mathlib.* from package/ && seen[$0]++ {next}
  {print}
'
echo "build seconds: $(( $(date +%s) - start ))"
echo; echo "\$ lake env lean AxiomsCheck.lean"
checks=$(lake env lean AxiomsCheck.lean) || { print -r -- "$checks"; exit 1; }
print -r -- "$checks"
for theorem in exists_law_ratio_gt not_T_le_mul_tau; do
    grep -Fxq "'BinaryLatents.$theorem' depends on axioms: [propext, Classical.choice, Quot.sound]" <<< "$checks" ||
        { echo "Missing theorem or unexpected axioms for BinaryLatents.$theorem" >&2; exit 1; }
done
} > $L 2>&1
python3 -I - "$L" <<'PY'
from pathlib import Path
import sys
p = Path(sys.argv[1])
log = p.read_text().replace(str(Path.cwd()) + '/', '').replace(str(Path.home()), '~')
p.write_text(''.join(line.rstrip() + '\n' for line in log.splitlines()))
PY
grep 'depends on axioms:' "$L"
