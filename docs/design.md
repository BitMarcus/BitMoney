# BitMoney Design Overview

## Goals

1. **Mandatory privacy**: Every transaction hides sender, receiver, and amount by default (Monero-style).
2. **Bitcoin-inspired economics**: Predictable emission, hard cap, no premine.
3. **Decentralized**: **Proof-of-Work** consensus with no trusted setup for the privacy primitives if possible.
4. **Educational / research focus** in this repository: document trade-offs clearly before any production code.

## Locked decisions

| Topic            | Choice                                      | Document              |
|------------------|---------------------------------------------|-----------------------|
| Consensus        | Proof-of-Work                               | `docs/pow.md`         |
| Recommended algo | RandomX (CPU-friendly)                      | `docs/pow.md`         |
| Block time       | 120 seconds                                 | `docs/emission.md`    |
| Emission         | 50 BITM → halvings every ~4 years, hard cap 210M | `docs/emission.md` |
| Premine          | None                                        | `docs/emission.md`    |

## Core design choices still open

### Privacy layer

Preferred starting point for strong privacy: adopt or adapt Monero’s current stack (or its successors such as Seraphis / Jamtis / FCMP++ when mature):

- Stealth addresses / one-time output keys
- Linkable ring signatures (or full-chain membership proofs)
- Pedersen commitments for amounts + efficient range proofs (Bulletproofs+ or better)
- Key images to prevent double-spends

Alternative lighter path (weaker privacy):

- Confidential Transactions only (amounts hidden)
- Silent payments / stealth addresses for receiver privacy
- Optional CoinJoin-style or mix protocols for sender privacy

### Address & wallet model

- Dual-key or multi-key addresses (view key + spend key) so that view-only wallets and selective disclosure are possible.
- Subaddresses / integrated addresses for better UX and privacy.

### Compatibility goals

- Do **not** claim binary compatibility with Bitcoin or Monero wallets/nodes.
- Provide clear migration / bridge discussion only after the base layer is solid.

## Non-goals (for now)

- Smart contracts / Turing-complete scripting
- Governance tokens or on-chain DAO
- Instant finality or high TPS claims
- Claiming production readiness

## Next concrete steps for contributors

1. Choose and document exact cryptographic primitives in `docs/cryptography.md`.
2. Write a minimal formal or semi-formal transaction format specification under `spec/`.
3. Define exact block header and difficulty adjustment parameters.
4. Only after the above: consider reference implementations of individual primitives or a testnet prototype under heavy review.

## Security posture

Any future consensus-critical code must be:

- Open source
- Independently audited by multiple parties experienced in the relevant cryptography
- Tested extensively on testnets
- Free of trusted setups where possible

This repository currently contains design documentation plus a small educational (transparent) PoW toy under `prototype/toy_pow/`.
