# Design

## Architecture
- `src/types.blood`, `src/hex.blood`, `src/abi.blood` (namespace `evm`): fixed-width types, strict hex codec, ABI word and event log decoders. A successful log decode does not heap-allocate.
- `src/rpc/` (M2): JSON-RPC client, batching, endpoint health scoring, and reorg detection.
- `src/store/` (M3): columnar storage bridge to `burrmill` / `burrmill-blood`.
- `bench/`: reproducible corpus benchmarks (`n=10` release medians, cold + warm, peak RSS).
- `tests/`: unit tests, malformed-input tests, and differential test harness comparing Blood output against Rust Nuthatch fixtures.

## Differential Verification
Rust Nuthatch (`nuthatch-org/nuthatch`) is the behavioral oracle for M1-M3. Every decoded field, signed/unsigned integer conversion, and edge case (truncated payloads, odd-length hex, max `U256`, negative `int256`) must match the Rust oracle identically.

## Upstream Feedback Loop
When a Blood compiler, linter, or stdlib bug blocks an idiom or optimization, reduce it to a minimal package repro and hand it off as an upstream contribution to `anomalyco/blood` rather than working around it silently.
