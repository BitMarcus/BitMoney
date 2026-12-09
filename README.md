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
| Privacy            | Mandatory (Monero-style)                      |
| Implementation path| **Fork Monero** (see below)                   |

## How to actually make it real

A secure privacy coin is not created by generating a few files in a repository.  
The practical route is documented here:

**→ [`docs/getting-to-reality.md`](docs/getting-to-reality.md)**

Summary of that guide:

1. Fork the official Monero codebase (it already has the privacy + RandomX PoW you want).
2. Change network magic, ports, address prefixes, genesis, seed nodes, and branding so it is a separate chain.
3. Adjust the emission curve to the BitMoney schedule (50 BITM → 210 M hard cap, no premine).
4. Run a private testnet, then a public testnet.
5. Obtain multiple independent audits before any mainnet that holds real value.

This repository exists to capture the *design decisions* and to give a clear, honest path. It does not contain a finished daemon or wallet.

## Repository contents

```
BitMoney/
├── docs/
│   ├── design.md
│   ├── cryptography.md
│   ├── emission.md
│   ├── pow.md
│   ├── getting-to-reality.md   ← practical implementation guide
│   └── roadmap.md
├── prototype/
│   └── toy_pow/               ← educational transparent PoW demo only
├── DISCLAIMER.md
├── LICENSE
└── README.md
```

### Educational prototype

`prototype/toy_pow/` is a tiny Python script that demonstrates the *idea* of Proof-of-Work mining. It has no privacy and no network. It is not BitMoney.

```bash
python3 prototype/toy_pow/blockchain.py
```

## Vision (short)

- Name / Ticker: BitMoney / BITM
- Mandatory privacy (sender, receiver, amount hidden)
- Proof-of-Work, fair launch, hard-capped supply
- No claim of being production-ready until audits exist

## Legal & ethical note

Privacy-preserving cryptocurrencies face regulatory scrutiny in many jurisdictions. Anyone building or operating such a system is solely responsible for compliance and for the security of funds.

## Links

- [Monero](https://github.com/monero-project/monero) — recommended starting codebase
- [Bitcoin Core](https://github.com/bitcoin/bitcoin)
- [Elements Project](https://github.com/ElementsProject/elements)

---

**Status**: Design decisions + practical fork guide + educational toy  
**Created**: 2026-12-09  
**Owner**: [Marcus-Apostol](https://github.com/Marcus-Apostol)
