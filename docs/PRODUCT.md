# Product

## Goal
Build a native Blood implementation of Nuthatch that matches or beats the Rust core on local onchain indexing speed, memory footprint, and single-binary ergonomics, without disrupting production Rust Nuthatch users.

## Positioning
Any onchain data you need, ultrafast local indexing and ready to query by you and your agents.

## Milestones & Exit Criteria
1. **M1 (EVM types, ABI & log decoder):**
   - Pure-compute `U256`, `Address`, `B256`, hex, and ABI/log decoding for Polymarket `OrderFilled` and Uniswap v3 `Swap` events.
   - 100% byte-for-byte differential parity against Rust Nuthatch on real mainnet/Polygon/Base logs, plus fuzz/property coverage on malformed inputs.
   - Reproducible benchmark (release medians `n=10`, cold + warm, peak RAM and allocation counts) comparing Blood vs Rust Nuthatch, with an honest "what is not proven" section.
2. **M2 (RPC & block ingestion):**
   - Multi-endpoint JSON-RPC log/block fetcher with retry, rate-limit backoff, stale-head rejection, and reorg safety.
3. **M3 (Storage & CLI):**
   - Local storage backed by `burrmill` / `burrmill-blood` and parity CLI verbs (`init`, `dev`, `sql`, `mcp`).
