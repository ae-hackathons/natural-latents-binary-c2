#!/bin/zsh
# From-scratch replay of the Lean lower bound in this directory. Writes REPLAY.log.
#   ./replay.sh     delete this project's own build output, rebuild, check axioms
# Needs elan (Lean 4.33.0-rc2), the pinned packages, and Mathlib's prebuilt files: run `lake exe cache get` once first.
# Olson's library is built once by `lake build` (about 3 minutes) and is not deleted here.
set -u
cd ${0:A:h}
export PATH=$HOME/.elan/bin:$PATH
L=REPLAY.log
{
echo "Replay of the BinaryLatents Lean results"
echo "date: $(date -u +%Y-%m-%dT%H:%MZ)"
echo "toolchain: $(cat lean-toolchain)   $(lean --version)"
echo "dependencies (lake-manifest.json):"
python3 -c "import json;[print('  ',p['name'],p['rev']) for p in json.load(open('lake-manifest.json'))['packages']]"
echo "dependency sources modified: $(for d in .lake/packages/*/; do git -C $d status --porcelain --untracked-files=no; done | wc -l | tr -d ' ') files"
echo; echo "line counts:"; wc -l BinaryLatents/*.lean | sed 's/^/  /'
echo; echo "lines using sorry/admit/axiom/native_decide/ofReduceBool in .lean files: $(grep -rnE --include='*.lean' '\b(sorry|admit)\b|^\s*axiom\b|native_decide|ofReduceBool' BinaryLatents BinaryLatents.lean | grep -v 'no `native_decide`' | wc -l | tr -d ' ')"
echo; echo "\$ rm -rf .lake/build && lake build BinaryLatents"
rm -rf .lake/build
start=$(date +%s)
lake build BinaryLatents 2>&1 | grep -vE "^✔ \[[0-9]+/[0-9]+\] (Replayed|Built) (Mathlib|Batteries|Aesop|Qq|Plausible|ProofWidgets|ImportGraph|LeanSearchClient|Cli|stoch_to_det|StochasticToDeterministicLatents)"
echo "build seconds: $(( $(date +%s) - start ))"
echo; echo "\$ lake env lean AxiomsCheck.lean"
lake env lean AxiomsCheck.lean
} > $L 2>&1
sed -i '' "s#${PWD}/##g; s#$HOME#~#g" $L
tail -8 $L
