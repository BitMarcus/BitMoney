# BitMoney

**Experimental privacy-focused cryptocurrency concept**  
Bitcoin-inspired monetary policy + Monero-style mandatory transaction privacy + **Proof-of-Work** consensus.

> ⚠️ **This is an educational / research scaffold only.**  
> It is **not** a production-ready, audited, or secure cryptocurrency.  
> Do not use it with real value. Launching a real chain requires expert cryptography, extensive audits, and significant engineering effort.

## Key decisions (current)

| Topic              | Decision                                      |
|--------------------|-----------------------------------------------|
| Consensus          | **Proof-of-Work**                             |
| Recommended PoW    | RandomX (CPU-friendly, Monero heritage)       |
| Block time target  | 120 seconds                                   |
| Emission           | 50 BITM initial, halving ~every 4 years, hard cap 210 000 000 BITM |
| Premine            | None                                          |
| Privacy            | Mandatory (Monero-style) — design still in progress |

See `docs/emission.md` and `docs/pow.md` for details.

## Vision

- **Name / Ticker**: BitMoney / BITM
- **Goal**: Combine a Bitcoin-like fixed-supply, predictable emission model with **mandatory** privacy (sender, receiver, and amount hidden by default), secured by Proof-of-Work.
- **Cryptography note**: True Monero-level privacy requires different primitives (ring signatures / CLSAG or successors, stealth addresses, Pedersen commitments + range proofs) than Bitcoin’s secp256k1 + transparent UTXOs. This project prioritizes privacy features while documenting the trade-offs.

## Why full privacy + PoW is hard

| Component              | Bitcoin                          | Monero-style privacy                     | Implication for a hybrid |
|------------------------|----------------------------------|------------------------------------------|--------------------------|
| Transaction model      | Transparent UTXO                 | Stealth outputs + rings + key images     | Major consensus change   |
| Amounts                | Plaintext                        | Confidential (RingCT)                    | New commitment scheme    |
| Sender privacy         | None                             | Linkable ring signatures                 | New signature scheme     |
| Receiver privacy       | Address reuse visible            | One-time stealth addresses               | New address derivation   |
| Curve                  | secp256k1                        | Primarily ed25519                        | Crypto library changes   |
| Validation rules       | Simple script + signatures       | Complex ring + range proof verification  | Heavy performance cost   |
| Consensus              | SHA-256d PoW                     | RandomX PoW                              | Algorithm choice         |

Simply forking Bitcoin Core and renaming things does **not** give Monero-like privacy.

## Repository contents

```
BitMoney/
├── docs/
│   ├── design.md
│   ├── cryptography.md
│   ├── emission.md          ← concrete schedule
│   ├── pow.md               ← Proof-of-Work design
│   └── roadmap.md
├── prototype/
│   └── toy_pow/             ← educational SHA-256 PoW demo (transparent, no privacy)
├── DISCLAIMER.md
├── LICENSE
└── README.md
```

### Educational prototype

`prototype/toy_pow/` contains a tiny Python script that mines a few blocks with SHA-256 Proof-of-Work.  
It exists only to illustrate the *idea* of mining. It has **no privacy**, **no networking**, and **no real value**. Run it with:

```bash
python3 prototype/toy_pow/blockchain.py
```

## Realistic development path

1. **Design & specification** (current phase) — lock emission, PoW algorithm, privacy primitives, transaction format.
2. **Independent design review** by people experienced in the relevant cryptography.
3. **Prototype / private testnet** of the consensus-critical code.
4. **Multiple professional audits**.
5. **Public testnet** and only then any discussion of mainnet.

The most practical route for strong mandatory privacy remains starting from the Monero codebase (or its research successors) and adapting the emission + branding + network parameters, while keeping the privacy stack.

## Getting involved

Open issues for discussion of emission numbers, PoW algorithm choice, privacy primitive selection, or specification details.  
Pull requests that improve documentation or carefully reviewed reference code are welcome.

**Do not** treat any code in this repository as ready for mainnet use without independent professional audits.

## Legal & ethical note

Privacy-preserving cryptocurrencies face regulatory scrutiny in many jurisdictions. Anyone building or operating such a system should understand the legal environment in relevant countries.

## Links

- [Bitcoin Core](https://github.com/bitcoin/bitcoin)
- [Monero](https://github.com/monero-project/monero)
- [Elements Project](https://github.com/ElementsProject/elements)
- Research on RingCT, Bulletproofs, CLSAG, FCMP++, Seraphis, RandomX, etc.

---

**Status**: Design + educational PoW prototype  
**Created**: 2026-12-09  
**Owner**: [Marcus-Apostol](https://github.com/Marcus-Apostol)
