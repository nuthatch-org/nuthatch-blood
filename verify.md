# Verification

Run these commands from the repository root before opening or updating any PR, and paste the verbatim outputs in the PR body.

## 1. Repository hygiene
```sh
rg '\x{2014}' README.md CLAUDE.md verify.md docs/ src/ tests/ 2>/dev/null || true
```
Expected: zero matches (no em dashes).

## 2. Blood toolchain checks (once `package.blood` is added in M1)
```sh
blood --version
blood load .
blood test
blood check
blood lint
```
Expected: `blood test`, `blood check`, and `blood lint` exit 0 with zero failures.

## 3. Differential parity check (M1+)
Run the differential suite against the Rust Nuthatch oracle corpus (exact command added by M1 PR):
Expected: 100% row-for-row and field-for-field match, zero mismatches.
