# Verification

Run these commands from the repository root before opening or updating any PR, and paste the verbatim outputs in the PR body.

The toolchain installs to `~/.blood/bin`; put it on `PATH`. Section 3 needs `python3` and foundry `cast`.

## 1. Repository hygiene
```sh
rg '\x{2014}' README.md CLAUDE.md verify.md docs/ src/ tests/ 2>/dev/null || true
```
Expected: zero matches (no em dashes).

`EM_DASH_COUNT`, over tracked files (this is the number to report):
```sh
git ls-files -z | xargs -0 cat | grep -c $'\xe2\x80\x94'
```
Expected: `0`.

## 2. Blood toolchain checks
```sh
blood --version
blood load .
blood test
blood check
blood lint
```
Expected: `blood 0.0.22`; `test`, `check` and `lint` exit 0; `test` reports `passed=75 failed=0 refused=0`.
One `test` command covers M1 (types, hex, ABI), M2 (RPC, ingestion) and M3 (storage, CLI, offline sync) and M4 (chunked writes, checkpoint resume). No test needs the network; the live M2 test skips unless `GRAPHOPS_RPC_URL` or `RPC_URL` is set.

`lint` prints advice-level findings from dependencies. `blood-lint.json` turns off `unwired_export`: with a program entry it flags library functions that only tests call, and 0.0.22 cannot scope the allowance to one function.

Wider property sweep:
```sh
blood test -k "never trap" --seeds 3000
blood test -k "round trip" --seeds 3000
```
Expected: `pass cases=3000` for each.

## 3. Differential parity check
The Blood tests assert the values in `tests/real_vectors_tests.blood`. This checks those values against an independent decoder (alloy, via foundry `cast`):
```sh
python3 -I tests/cross_check.py
```
Expected: `rows=7` and `mismatches=0`.

## 4. Live end-to-end smoke test
Needs network access to a public RPC. Uses a 20 block window, 64 blocks behind the head.
```sh
RPC=https://base.gateway.tenderly.co
USDC=0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913
HEAD=$(blood run -- head --rpc $RPC)
OUT=$(mktemp -d)
for f in jsonl csv sqlite; do
  blood run -- sync --rpc $RPC --address $USDC --event transfer \
    --from $((HEAD - 83)) --to $((HEAD - 64)) --format $f --out $OUT/usdc.$f
done
head -3 $OUT/usdc.jsonl
```
Expected: each run exits 0 and prints `blocks=20 logs=N rows=N skipped=0 elapsed_ms=... rows_per_sec=...` with the same non-zero `N`.

Then resume. The first run stops halfway, the second finishes it, and the third has nothing left:
```sh
for to in $((HEAD - 74)) $((HEAD - 64)) $((HEAD - 64)); do
  blood run -- sync --rpc $RPC --address $USDC --event transfer --chunk 10 \
    --from $((HEAD - 83)) --to $to --out $OUT/resumed.jsonl --checkpoint $OUT/mark
done
cmp $OUT/usdc.jsonl $OUT/resumed.jsonl
```
Expected: the last run prints `blocks=0 ... rows=0` and `cmp` exits 0.

For a `kill -9` check, background the built binary itself. Backgrounding a shell function makes `$!` the wrapper shell, so the sync survives the kill and writes alongside the resumed run.

Not proven by the sections above:
- Parity with the Rust Nuthatch decoder itself; no Rust oracle run exists yet.
- A real V1 `OrderFilled` log. That vector is synthetic. The two V2 vectors are real Polygon logs.
- Speed or memory against Rust; there is no benchmark yet.

Known divergence: this decoder rejects dirty high bytes in narrow types and data of the wrong length. `cast` accepts both, and Rust Nuthatch may too.
