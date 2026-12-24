# nuthatch-blood

Parallel Blood rewrite of Nuthatch. Rust `nuthatch-org/nuthatch` stays live and maintained; this repo owns the native Blood implementation.

## Core Invariants
- Target the pinned Blood toolchain (`blood 0.0.22` unless bumped in `verify.md`).
- Every EVM decoder, ABI parser, and numeric primitive must pass 100% differential tests against Rust Nuthatch on real mainnet/Polygon/Base logs before a milestone is called done.
- Storage and SQL reads go through `burrmill` (or `burrmill-blood`).
- Keep zero em dashes in docs, copy, comments, and commit messages.
- Run every command in `verify.md` end to end before opening or updating a PR and paste verbatim outputs in the PR body. No skipping, weakening, or deleting tests.
- Whenever a real Blood compiler or stdlib bug blocks work here, minimize a clean repro and file it as a candidate upstream fix for `anomalyco/blood`.

## Docs
- `docs/PRODUCT.md`: scope, users, and milestone exit criteria.
- `docs/DESIGN.md`: module boundaries, memory/allocation targets, and differential test oracle setup.
- `docs/SECURITY.md`: trust boundaries (especially Blood pre-alpha TLS/networking posture).
- `verify.md`: exact verification commands and expected results.
