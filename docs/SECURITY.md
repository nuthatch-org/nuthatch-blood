# Security

## Trust Boundaries
- **Blood v0.0.22 is pre-alpha:** its TLS and cryptography libraries are unaudited. During M1, `nuthatch-blood` is strictly pure-compute (offline decoding, local benchmarks, differential tests). Do not expose unaudited Blood TLS/networking directly to untrusted production traffic until audited or bridged through a hardened transport boundary.
- **Untrusted onchain data:** RPC responses, ABI payloads, and event log bytes are untrusted inputs. Decoders must reject truncated, oversized, or malformed hex/ABI inputs without panicking or reading out of bounds.
- **No secrets in repo or logs:** RPC API keys and tokens come only from environment variables and must never be committed or printed.
