# Emission Schedule — BitMoney (Proposed)

**Consensus**: Proof-of-Work  
**Premine**: None (fair launch)  
**Founder / developer allocation**: 0%

## Parameters (proposed)

| Parameter              | Value                          | Rationale |
|------------------------|--------------------------------|-----------|
| Target block time      | 120 seconds (2 minutes)        | Faster confirmations than Bitcoin, still manageable orphan rate |
| Initial block reward   | 50 BITM                        | Familiar starting point |
| Halving interval       | 1 051 200 blocks (~4 years)    | 2 min * 1 051 200 ≈ 4 years |
| Maximum supply         | 210 000 000 BITM               | 10× Bitcoin for more granular units |
| Decimals               | 8                              | Compatible with common wallet conventions |
| Tail emission          | None (hard cap)                | Pure scarcity preference |

### Emission formula

```
reward(height) = 50 * (1/2)^floor(height / 1_051_200)
```

After the final halving that would reduce the reward below the smallest unit, the reward becomes 0 and the supply is capped.

### Approximate supply over time

- Year 0–4:  ~105 120 000 BITM
- Year 4–8:  ~52 560 000 BITM
- Year 8–12: ~26 280 000 BITM
- … approaching 210 000 000 BITM

## Implementation notes

- Reward is calculated deterministically from block height only.
- Coinbase transaction must pay exactly the calculated reward (plus any fees) to a single output or according to the chosen privacy rules.
- Difficulty adjustment should target the 120-second block time (see `docs/pow.md`).

These numbers are a concrete starting proposal and can still be adjusted before any mainnet.
