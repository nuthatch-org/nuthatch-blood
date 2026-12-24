# nuthatch-blood

Parallel Blood rewrite of [Nuthatch](https://github.com/nuthatch-org/nuthatch): any onchain data you need, ultrafast local indexing and ready to query by you and your agents.

Rust `nuthatch-org/nuthatch` (`main`) stays live and maintained for production users while `nuthatch-blood` builds out the native Blood implementation in verified milestones.

## Roadmap

- **Milestone 1 (active):** EVM primitives (`U256`, `Address`, `B256`, hex), ABI and log decoder kernel, 100% differential tests against Rust Nuthatch, and reproducible head-to-head benchmarks on real Polymarket `OrderFilled` and Uniswap v3 logs.
- **Milestone 2:** JSON-RPC client, block/log ingestion pipeline, reorg handling, and checkpointing.
- **Milestone 3:** Local storage integration (`burrmill` / `burrmill-blood`), CLI (`init`, `dev`, `sql`, `mcp`), and end-to-end parity tests.

## Verification

See [verify.md](verify.md) for the exact commands and expected results required before opening or merging any PR.

## Docs

- [Product](docs/PRODUCT.md)
- [Design](docs/DESIGN.md)
- [Security](docs/SECURITY.md)
