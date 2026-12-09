# Proof-of-Work Design — BitMoney

## Decision

BitMoney uses **Proof-of-Work** as its consensus mechanism.

This matches the original request and provides a simple, well-understood Sybil-resistance mechanism without requiring stake distribution or trusted parties.

## Goals for the PoW algorithm

1. **Fair launch friendly** — preferably resistant to immediate ASIC domination so early CPU/GPU miners can participate.
2. **Secure** — computationally expensive to produce a valid block, cheap to verify.
3. **Adjustable difficulty** — keeps block times close to the 120-second target.
4. **Compatible with privacy features** — the PoW is independent of the transaction privacy layer.

## Algorithm options

| Algorithm     | Type          | Pros                              | Cons                              | Recommendation |
|---------------|---------------|-----------------------------------|-----------------------------------|----------------|
| SHA-256d      | ASIC-friendly | Extremely simple, battle-tested   | ASICs dominate quickly            | Only if pure Bitcoin-style is desired |
| RandomX       | CPU-friendly  | Used by Monero, good ASIC resistance | More complex implementation     | **Strong candidate** |
| KawPow / ProgPoW variants | GPU-oriented | Better than SHA-256 for hobbyists | Still eventually ASIC-able      | Possible middle ground |
| Custom        | -             | Can be tuned                      | Needs serious cryptanalysis       | Avoid for v1 |

**Current recommendation**: Start with **RandomX** (or a close derivative) so the project can lean on existing Monero research and mining software. If the team later prefers closer Bitcoin compatibility, SHA-256d can be considered, accepting ASIC centralization.

## Difficulty adjustment

- Target: 120 seconds per block.
- Window: adjust every 2016 blocks (same spirit as Bitcoin) or a shorter window (e.g. 144 blocks) for faster response given the shorter block time.
- Formula (classic):

```
new_difficulty = old_difficulty * (actual_timespan / expected_timespan)
```

with clamps (e.g. factor of 4) to prevent extreme swings.

## Block header (high-level)

A minimal PoW block header should contain at least:

- Version
- Previous block hash
- Merkle root (or privacy-aware commitment root) of transactions
- Timestamp
- Difficulty / target
- Nonce (and extra nonce if needed)
- (Possibly) a randomX or algorithm-specific seed/epoch field

The exact serialization must be defined in the protocol specification before implementation.

## Mining & verification

- Miners search for a nonce such that `H(header) < target`.
- Full nodes recompute the hash and check the target; this must remain fast.
- Light clients can verify headers with the same PoW check.

## Security notes

- 51% attacks remain possible under PoW; the defense is economic (cost of hash power).
- Because privacy features hide transaction graphs, chain analysis is harder, but the PoW layer itself is still public.
- Checkpointing or other weak subjectivity measures may be discussed later for very deep reorg protection, but are not required for a basic design.

## Next steps

1. Lock the PoW algorithm choice (RandomX recommended).
2. Define exact header format and serialization.
3. Specify difficulty adjustment parameters precisely.
4. Only then implement mining and validation code under heavy testing.
