# Roadmap (High Level)

This is an aspirational research roadmap. Dates are not commitments.

## Phase 0 — Design & documentation (current)

- [x] Public repository created
- [x] High-level vision and disclaimers
- [x] Consensus decision: **Proof-of-Work**
- [x] Proposed emission schedule (see `docs/emission.md`)
- [x] PoW design notes (see `docs/pow.md`)
- [x] Educational transparent PoW toy prototype (`prototype/toy_pow/`)
- [ ] Concrete cryptographic primitive choices for privacy (ring signatures / membership proofs, stealth addresses, range proofs)
- [ ] Transaction format specification (draft)
- [ ] Threat model and security goals document

## Phase 1 — Specification & review

- Formal or semi-formal protocol specification
- Lock PoW algorithm (RandomX recommended)
- Independent cryptographic review of the design (before production code)
- Test vectors for all core primitives

## Phase 2 — Prototype / testnet (only after Phase 1)

- Minimal consensus-critical implementation of privacy primitives + PoW validation
- Reference node that can run a private testnet
- Basic wallet (CLI) that can create and receive private transactions
- Multiple independent audits of the critical code paths

## Phase 3 — Public testnet & iteration

- Longer-running public testnet
- Performance measurements (verification time, proof sizes, bandwidth, mining)
- Wallet UX improvements, explorers, mining software
- Additional audits and bug bounty if resources allow

## Phase 4 — Mainnet consideration

Only after extensive real-world testing, multiple audits, and clear community understanding of the remaining risks. Many projects never responsibly reach this stage.

---

**Reminder**: Skipping straight to “working code” without the design and review phases is how insecure cryptocurrencies are created. This repository prioritizes the correct order.

The educational toy in `prototype/toy_pow/` demonstrates only the *idea* of Proof-of-Work. It is intentionally not a privacy coin and not a real network.
