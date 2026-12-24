# nuthatch-blood

Parallel Blood rewrite of [Nuthatch](https://github.com/nuthatch-org/nuthatch): any onchain data you need, ultrafast local indexing and ready to query by you and your agents.

Rust `nuthatch-org/nuthatch` (`main`) stays live and maintained for production users while `nuthatch-blood` builds out the native Blood implementation in verified milestones.

## Roadmap

- **Milestone 1 (active):** EVM primitives (`U256`, `Address`, `B256`, hex), ABI and log decoder kernel, 100% differential tests against Rust Nuthatch, and reproducible head-to-head benchmarks on real Polymarket `OrderFilled` and Uniswap v3 logs.
- **Milestone 2:** JSON-RPC client, block/log ingestion pipeline, reorg handling, and checkpointing.
- **Milestone 3:** Local storage integration (`burrmill` / `burrmill-blood`), CLI (`init`, `dev`, `sql`, `mcp`), and end-to-end parity tests.

## Usage

```sh
blood run -- head --rpc <url>
blood run -- sync --rpc <url> --address <0x...> --event <transfer|swap|orderfilled> \
  --from <block> --to <block> --out <path> [--format jsonl|csv|sqlite] [--chunk <blocks>] [--checkpoint <path>]
```

`--rpc` defaults to `GRAPHOPS_RPC_URL`, then `RPC_URL`; prefer those for URLs that carry a key.

- `transfer` is ERC-20 `Transfer`, `swap` is Uniswap V3 `Swap`, `orderfilled` is Polymarket CTF Exchange V1 and V2.
- Logs with the right topic0 but another shape (for example ERC-721 transfers) are counted as `skipped`.
- Rows are written after each chunk, so memory follows `--chunk`, not the block range. A failed run keeps the chunks already written.
- `--checkpoint <path>` records the last flushed block. Running the same command again resumes after it, cutting any unrecorded tail from JSONL and CSV; a larger `--to` extends the output. A different address, event, format, `--from` or `--out` is refused. It does not detect reorgs, and two runs must not share one.
- Without a checkpoint, JSONL and CSV replace the output file. SQLite upserts into one table per event, keyed by `(block_number, log_index)`: use one database file per chain.
- This is an MVP store. `burrmill` integration is not done.

## Verification

See [verify.md](verify.md) for the exact commands and expected results required before opening or merging any PR.

## Docs

- [Product](docs/PRODUCT.md)
- [Design](docs/DESIGN.md)
- [Security](docs/SECURITY.md)
