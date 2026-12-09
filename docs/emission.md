# Emission Schedule (Placeholder)

This document is a placeholder for the monetary policy of BitMoney.

## Design goals

- Predictable issuance
- Prefer no premine / fair launch
- Hard cap or very long tail that approaches a maximum supply
- Compatible with the chosen consensus (PoW preferred)

## Candidate models (to be decided)

### Option A — Bitcoin-like halvings

- Initial block reward R
- Halving every N blocks (e.g. 210 000 or adjusted for block time)
- Approximate hard cap = R * N * 2 (or calculated precisely)

### Option B — Smooth emission / tail emission

- Continuous reduction of reward
- Optional small perpetual tail emission for long-term security budget (controversial; many prefer pure hard cap)

### Option C — Monero-inspired with hard cap

- Tail emission removed or capped
- Fixed maximum supply chosen in advance

## Open parameters

- Target block time
- Initial reward
- Halving / decay interval
- Maximum supply
- Whether any coins are reserved for development, airdrops, or founders (default recommendation: **zero**)

## Next step

Community / contributor discussion should produce a concrete schedule with numbers and a simple formula that can be implemented deterministically in consensus code.
