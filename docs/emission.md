# Emission Schedule — BitMoney

**Consensus**: Proof-of-Work (RandomX via Monero fork)  
**Premine**: None (fair launch)

## Parameters (as requested)

| Parameter              | Value                          |
|------------------------|--------------------------------|
| Block reward           | **50 BITM** per block          |
| Maximum supply         | **33,333,333 BITM**            |
| Decimals               | 12 (same as Monero atomic units) |
| Tail emission          | None (hard stop at max supply) |
| Premine / founder allocation | 0%                        |

### Notes on the max supply figure

The request “33 333 333 million coins max” was interpreted as a hard cap of **33,333,333 BITM**.  
If you instead meant 33,333,333 million (i.e. 33,333,333,000,000), say so and the constant will be updated.

### Atomic units

1 BITM = 10¹² atomic units (Monero convention).  
- 50 BITM = 50_000_000_000_000 atomic units  
- Max supply = 33_333_333 * 10¹² atomic units

### Implementation status

These numbers are recorded as the project target.  
Turning the Monero fork into a chain that actually pays exactly 50 BITM per block until the hard cap requires editing `get_block_reward` in the Monero source (see the `BITMONEY.md` file in the monero fork). That change is not yet applied in the compiled sense; it must be done carefully and tested on a private chain.

See: https://github.com/BitMarcus/monero/blob/master/BITMONEY.md
