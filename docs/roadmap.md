# Roadmap (High Level)

## Phase 0 — Design & documentation (largely complete)

- [x] Public repository created
- [x] High-level vision and strong disclaimers
- [x] Consensus: Proof-of-Work
- [x] Emission schedule proposed (50 BITM → 210 M hard cap)
- [x] PoW design notes (RandomX recommended)
- [x] Educational transparent PoW toy
- [x] Practical guide: how to create a real chain by forking Monero (`docs/getting-to-reality.md`)

## Phase 1 — Private implementation (owner / contributors)

This phase happens **outside** this documentation repository, in a private or public fork of Monero:

- [ ] Clone Monero and change network magic, ports, address prefixes, genesis, seeds
- [ ] Implement the BitMoney emission curve
- [ ] Build and run a private testnet with multiple nodes
- [ ] Verify private transactions, mining, and supply schedule
- [ ] Document every consensus change back into this repo’s `docs/` or `spec/`

## Phase 2 — Review & public testnet

- [ ] Independent review / audit of the modifications
- [ ] Public testnet with explorers and basic wallets
- [ ] Longer run-time, performance and privacy testing

## Phase 3 — Mainnet consideration

Only after audits, sustained public testnet operation, and clear understanding of remaining risks. Many projects never responsibly reach this stage.

---

**Reality check**: This repository will never contain a finished, audited, mainnet-ready currency by itself. The path to a real working chain is the Monero fork process described in `docs/getting-to-reality.md`.
