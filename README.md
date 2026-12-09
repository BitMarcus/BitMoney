# BitMoney

**Experimental privacy-focused cryptocurrency concept**  
Bitcoin-inspired monetary policy + Monero-style mandatory transaction privacy.

> ⚠️ **This is an educational / research scaffold only.**  
> It is **not** a production-ready, audited, or secure cryptocurrency.  
> Do not use it with real value. Launching a real chain requires expert cryptography, extensive audits, and significant engineering effort.

## Vision

- **Name / Ticker**: BitMoney / BITM (or BIT)
- **Goal**: Combine a Bitcoin-like fixed-supply, predictable emission model with **mandatory** privacy (sender, receiver, and amount hidden by default), similar to Monero.
- **Cryptography note**: True Monero-level privacy requires different primitives (ring signatures / CLSAG or successors, stealth addresses, Pedersen commitments + Bulletproofs+/range proofs) than Bitcoin’s secp256k1 + transparent UTXOs. “Same cryptography as BTC” and “Monero-level privacy” are in tension; this project prioritizes privacy features while documenting the trade-offs.

## Why this is hard

| Component              | Bitcoin                          | Monero-style privacy                     | Implication for a hybrid |
|------------------------|----------------------------------|------------------------------------------|--------------------------|
| Transaction model      | Transparent UTXO                 | Stealth outputs + rings + key images     | Major consensus change   |
| Amounts                | Plaintext                        | Confidential (RingCT)                    | New commitment scheme    |
| Sender privacy         | None                             | Linkable ring signatures                 | New signature scheme     |
| Receiver privacy       | Address reuse visible            | One-time stealth addresses               | New address derivation   |
| Curve                  | secp256k1                        | Primarily ed25519                        | Crypto library changes   |
| Validation rules       | Simple script + signatures       | Complex ring + range proof verification  | Heavy performance cost   |

Simply forking Bitcoin Core and renaming things does **not** give Monero-like privacy. Projects such as Particl have adapted RingCT-style features onto Bitcoin-derived codebases, but it remains non-trivial work.

## Recommended realistic approaches

1. **Fork Monero** (practical path for strong mandatory privacy)  
   Keep the battle-tested privacy stack, change network parameters, genesis, emission, branding, and optionally PoW.

2. **Bitcoin / Elements base + Confidential Transactions**  
   Start closer to Bitcoin tooling and add amount privacy (already present in Elements/Liquid). Full ring + stealth privacy still requires deep changes.

3. **Clean-slate design**  
   Specify a new transaction format that combines desired economics with modern privacy primitives, then implement carefully with audits.

## Repository status

This repository currently contains:

- Design notes and high-level architecture
- Placeholder structure for future implementation
- Clear disclaimers

It does **not** contain a working node, wallet, or consensus implementation.

### Planned / suggested structure (to be filled by contributors)

```
BitMoney/
├── docs/
│   ├── design.md              # Detailed design decisions
│   ├── cryptography.md        # Chosen primitives and rationale
│   ├── emission.md            # Supply schedule
│   └── roadmap.md
├── spec/                      # Formal or semi-formal protocol spec
├── reference/                 # Links or minimal reference implementations of primitives
├── LICENSE
└── README.md
```

## Getting involved

This is intended as a public starting point for discussion and research.  
If you have cryptography or consensus-engineering experience and want to contribute design documents, formal specs, or (eventually) carefully reviewed code, open issues or pull requests.

**Do not** treat any code that appears here in the future as ready for mainnet use without independent professional audits.

## Legal & ethical note

Privacy-preserving cryptocurrencies face regulatory scrutiny in many jurisdictions. Anyone building or operating such a system should understand the legal environment in relevant countries and the responsibilities that come with handling financial infrastructure.

## Links (starting points)

- [Bitcoin Core](https://github.com/bitcoin/bitcoin)
- [Monero](https://github.com/monero-project/monero)
- [Elements Project](https://github.com/ElementsProject/elements) (Confidential Transactions)
- Research on RingCT, Bulletproofs, CLSAG, FCMP++, Seraphis, etc.

---

**Status**: Scaffold / design repository  
**Created**: 2026-12-09  
**Owner**: Marcus-Apostol
