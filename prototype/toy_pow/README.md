# Toy Proof-of-Work Prototype (Educational Only)

> ⚠️ **This is a minimal teaching demonstration.**  
> It is **not** BitMoney.  
> It has **no privacy**.  
> It has **no networking**.  
> It is **not secure** and must **never** be used with real value.

This small Python script shows the basic ideas of:

- Blocks linked by hashes
- Proof-of-Work (finding a nonce so the block hash meets a difficulty target)
- Simple coinbase-style reward
- A tiny in-memory chain

It deliberately uses only the Python standard library and a simple SHA-256 PoW so anyone can run it and see mining happen.

## How to run

```bash
python3 blockchain.py
```

You will see a few blocks being mined with increasing height and a decreasing remaining supply illustration.

## What is intentionally missing

- Peer-to-peer networking
- Persistent storage
- Real wallets / key management
- Any privacy (stealth addresses, rings, confidential amounts)
- Proper difficulty adjustment
- Transaction fees, mempool, etc.
- Consensus rules beyond “longest valid PoW chain”

## Purpose

To give contributors a concrete, runnable example of the *idea* of Proof-of-Work before the much harder privacy and full-node work begins.

See the main repository docs for the real design direction of BitMoney.
