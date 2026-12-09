# BitMoney Design Overview

## Goals

1. **Mandatory privacy**: Every transaction hides sender, receiver, and amount by default (Monero-style).
2. **Bitcoin-inspired economics**: Predictable emission, hard cap or long-tail emission, no premine preferred.
3. **Decentralized**: Proof-of-work or other Sybil-resistant consensus with no trusted setup for the privacy primitives if possible.
4. **Educational / research focus** in this repository: document trade-offs clearly before any production code.

## Core design choices (open for discussion)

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

### Consensus & monetary policy

- Proof-of-work preferred for simplicity and decentralization (RandomX-style or other ASIC-resistant algorithm is an option).
- Emission: Bitcoin-like halving schedule or smooth emission curve with a hard cap (to be decided in `emission.md`).
- Block time target: 1–2 minutes is common for privacy coins; trade-off against orphan rate and confirmation speed.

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

1. Decide emission schedule and write `docs/emission.md`.
2. Choose and document exact cryptographic primitives in `docs/cryptography.md`.
3. Write a minimal formal or semi-formal transaction format specification under `spec/`.
4. Only after the above: consider reference implementations of individual primitives or a testnet prototype under heavy review.

## Security posture

Any future consensus-critical code must be:

- Open source
- Independently audited by multiple parties experienced in the relevant cryptography
- Tested extensively on testnets
- Free of trusted setups where possible

This repository starts as documentation and design only.
