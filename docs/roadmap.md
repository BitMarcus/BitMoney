# Roadmap (High Level)

This is an aspirational research roadmap. Dates are not commitments.

## Phase 0 — Design & documentation (current)

- [x] Public repository created
- [x] High-level vision and disclaimers
- [ ] Concrete cryptographic primitive choices
- [ ] Emission schedule finalized
- [ ] Transaction format specification (draft)
- [ ] Threat model and security goals document

## Phase 1 — Specification & review

- Formal or semi-formal protocol specification
- Independent cryptographic review of the design (before code)
- Test vectors for all core primitives

## Phase 2 — Prototype / testnet (only after Phase 1)

- Minimal consensus-critical implementation of privacy primitives
- Reference node that can run a private testnet
- Basic wallet (CLI) that can create and receive private transactions
- Multiple independent audits of the critical code paths

## Phase 3 — Public testnet & iteration

- Longer-running public testnet
- Performance measurements (verification time, proof sizes, bandwidth)
- Wallet UX improvements, explorers, mining software
- Additional audits and bug bounty if resources allow

## Phase 4 — Mainnet consideration

Only after extensive real-world testing, multiple audits, and clear community understanding of the remaining risks. Many projects never responsibly reach this stage.

---

**Reminder**: Skipping straight to “working code” without the design and review phases is how insecure cryptocurrencies are created. This repository prioritizes the correct order.
