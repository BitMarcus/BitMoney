# Cryptography Notes for BitMoney

## Tension between "BTC cryptography" and Monero-style privacy

Bitcoin uses:

- Elliptic curve: secp256k1
- Signatures: ECDSA (legacy) / Schnorr (Taproot)
- Hashing: SHA-256, RIPEMD-160, etc.
- Transparent amounts and most address information

Monero-style privacy uses:

- Primarily ed25519 / Curve25519
- Linkable ring signatures (MLSAG → CLSAG, with research into full-chain membership proofs)
- Stealth addresses (Diffie-Hellman style one-time keys)
- Pedersen commitments for amounts
- Range proofs (originally Borromean, then Bulletproofs / Bulletproofs+)
- Key images derived from the private key to prevent double-spending while preserving anonymity

These systems are not drop-in compatible. Implementing full mandatory privacy on a Bitcoin-like base requires either:

1. Porting / re-implementing the Monero privacy primitives (changing curves, transaction format, and validation), or
2. Accepting weaker privacy (Confidential Transactions + silent payments) while staying closer to Bitcoin tooling.

## Recommended direction for this project

Prioritize privacy features. Document clearly that the resulting system will **not** use exactly the same cryptography as Bitcoin.

### Candidate primitives (to be decided)

- **Addresses / keys**: Dual-key system (view + spend) with stealth address derivation.
- **Amounts**: Pedersen commitments + Bulletproofs+ (or newer range proofs).
- **Spend authorization & sender privacy**: CLSAG or a successor (Seraphis-style, FCMP++, etc.).
- **Double-spend prevention**: Key images (or equivalent linkable tags).
- **Hashing / PoW**: Separate from the signature scheme; can be SHA-256d, RandomX, or another function.

## Implementation guidance

- Prefer well-reviewed libraries (libsodium, dalek, etc.) over hand-rolled crypto.
- Never invent new signature schemes without formal analysis and multiple independent reviews.
- Keep the consensus-critical verification path as simple and constant-time as practical.
- Plan for future upgrades (hard forks) as privacy research advances (e.g., larger anonymity sets via membership proofs).

## References (starting points)

- Monero Research Lab papers
- Bulletproofs / Bulletproofs+ papers
- CLSAG paper
- Seraphis / Jamtis design documents
- Elements Project Confidential Transactions documentation
- BIP 352 (Silent Payments) for Bitcoin-side receiver privacy ideas

This file should be expanded into a concrete choice of primitives before any consensus code is written.
