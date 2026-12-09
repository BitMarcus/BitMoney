# Getting BitMoney to Reality

> This document explains the **only realistic short-term path** to a working Proof-of-Work privacy coin with Monero-style mandatory privacy.

Building a secure privacy coin from a pure Bitcoin Core fork (or from zero) while matching Monero’s privacy guarantees is a multi-year research + engineering effort. The practical route used by almost every serious privacy coin is:

**Fork Monero → change network identity, emission, branding, and genesis → run a private/public testnet → audit → only then consider mainnet.**

## Why fork Monero?

- Already has mandatory stealth addresses, ring signatures (CLSAG), RingCT / Bulletproofs+, key images, RandomX PoW, dual-key wallets, etc.
- Battle-tested codebase with ongoing research (FCMP++, Seraphis/Jamtis, etc.).
- You inherit the privacy properties instead of re-implementing them (and almost certainly introducing critical bugs).

Bitcoin Core + “add Monero privacy” is the hard way. Monero + “change economics and branding” is the realistic way.

## High-level steps to a private testnet

### 1. Prerequisites
- Strong C++ experience
- Familiarity with Monero’s build system and basic cryptography
- Ability to run Linux servers / nodes
- Understanding that you are responsible for security and legal compliance

### 2. Obtain the Monero source
```bash
git clone --recursive https://github.com/monero-project/monero.git bitmoney
cd bitmoney
```

(Use a recent release tag or master, understanding that master moves.)

### 3. Change network identity (minimum required changes)

You must change enough so the new chain cannot accidentally talk to the real Monero network or reuse its addresses.

Typical places (exact files change over time — search the codebase):

- Network magic bytes / message start strings
- P2P and RPC default ports
- Address prefixes (mainnet, testnet, stagenet)
- Genesis block / genesis transaction
- Seed nodes (clear them or point to your own)
- Currency name / ticker strings in the UI and RPC
- Checkpoints (remove or replace)

Search for constants such as:
- `CRYPTONOTE_PUBLIC_ADDRESS_BASE58_PREFIX`
- `P2P_DEFAULT_PORT`
- `RPC_DEFAULT_PORT`
- `NETWORK_ID` / magic bytes
- Genesis tx / block code

### 4. Apply BitMoney emission parameters

From `docs/emission.md` (proposed):

- Target block time: 120 seconds (Monero currently uses 120 s — good match)
- Initial reward: 50 (adjust the emission curve code)
- Halving-style or smooth emission leading to a hard cap of 210 000 000
- Zero premine / zero developer allocation

Monero’s emission is implemented in the cryptonote core. You will need to modify the reward calculation function and any related constants so the supply follows the schedule you want. Test thoroughly on a private chain first.

### 5. Genesis block

Generate a new genesis block that matches your emission rules and network ID. This is a common point of failure — do it carefully and document the exact genesis transaction and block hash.

### 6. Build and run a private testnet

```bash
# Follow Monero’s build instructions (depends + make)
# Then start nodes with --testnet or a custom --data-dir and network flags
```

Run at least two nodes, mine a few hundred blocks, send private transactions, verify that amounts, senders and receivers stay hidden, and that the emission matches expectations.

### 7. Mining

RandomX is already in Monero. Existing RandomX miners can usually be pointed at a new daemon with modest changes (or use the built-in solo mining for testing).

### 8. Wallets

The official Monero CLI/GUI wallets can be rebuilt against your modified codebase. Address prefixes must match what you set in the daemon.

### 9. Before any public testnet or mainnet

- Multiple independent audits of every consensus-critical change you made
- Clear documentation of differences from upstream Monero
- Responsible disclosure / bug bounty if you have resources
- Legal review in relevant jurisdictions
- Understanding that privacy coins face exchange and regulatory pressure

## What this repository is (and is not)

This GitHub repository (`Marcus-Apostol/BitMoney`) contains:

- Design decisions (PoW, emission, privacy goals)
- Documentation
- An educational transparent PoW toy (`prototype/toy_pow/`)

It does **not** contain a production daemon, wallet, or audited consensus implementation. The path above is how you turn the *design* into running software.

## Recommended immediate actions for the project owner

1. Decide whether you accept “fork Monero” as the implementation strategy (strongly recommended).
2. Create a private fork of Monero under your control and start the parameter changes listed above.
3. Document every consensus change in this repository’s `docs/` or `spec/`.
4. Do not announce a “mainnet” until audits exist and the chain has run as a public testnet for a meaningful period.

## Final warning

Launching a cryptocurrency that holds real value creates real responsibilities (security, potential loss of funds, legal exposure). The educational material in this repository is not a substitute for expertise or professional review.

If you are not prepared to maintain a high-security C++ consensus codebase and respond to vulnerabilities, do not launch a mainnet.
