# Verification

Run these commands from the repository root before opening or updating any PR, and paste the verbatim outputs in the PR body.

The toolchain installs to `~/.blood/bin`; put it on `PATH`. Section 3 needs `python3` and foundry `cast`.

## 1. Repository hygiene
```sh
rg '\x{2014}' README.md CLAUDE.md verify.md docs/ src/ tests/ 2>/dev/null || true
```
Expected: zero matches (no em dashes).

## 2. Blood toolchain checks
```sh
blood --version
blood load .
blood test
blood check
blood lint
```
Expected: `blood 0.0.22`; `test`, `check` and `lint` exit 0; `test` reports `failed=0 refused=0`.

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
Expected: `rows=5` and `mismatches=0`.

Not proven by this:
- Parity with the Rust Nuthatch decoder itself; no Rust oracle run exists yet.
- Any Base log, or any real `OrderFilled` log. The `OrderFilled` vector is synthetic.
- Speed or memory against Rust; there is no benchmark yet.

Known divergence: this decoder rejects dirty high bytes in narrow types and data of the wrong length. `cast` accepts both, and Rust Nuthatch may too.
