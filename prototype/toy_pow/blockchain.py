#!/usr/bin/env python3
"""
BitMoney — Educational Toy Proof-of-Work Blockchain
===================================================
THIS IS NOT A REAL CRYPTOCURRENCY.
- No privacy features
- No networking
- No wallet security
- For learning only
"""

import hashlib
import json
import time
from dataclasses import dataclass, asdict
from typing import List, Optional


# ---------------------------------------------------------------------------
# Simple parameters (toy values, not the real BitMoney schedule)
# ---------------------------------------------------------------------------
TARGET_BLOCK_TIME = 2          # seconds (very fast for demo)
INITIAL_REWARD = 50.0
HALVING_INTERVAL = 10          # blocks (tiny for demo)
DIFFICULTY_PREFIX = "0000"     # number of leading zero hex digits


@dataclass
class Block:
    height: int
    timestamp: float
    previous_hash: str
    transactions: List[dict]
    nonce: int
    hash: str = ""

    def calculate_hash(self) -> str:
        block_string = json.dumps(
            {
                "height": self.height,
                "timestamp": self.timestamp,
                "previous_hash": self.previous_hash,
                "transactions": self.transactions,
                "nonce": self.nonce,
            },
            sort_keys=True,
        )
        return hashlib.sha256(block_string.encode()).hexdigest()


class ToyBlockchain:
    def __init__(self):
        self.chain: List[Block] = []
        self.create_genesis_block()

    def create_genesis_block(self):
        genesis = Block(
            height=0,
            timestamp=time.time(),
            previous_hash="0" * 64,
            transactions=[{"type": "genesis", "message": "BitMoney toy chain"}],
            nonce=0,
        )
        genesis.hash = genesis.calculate_hash()
        self.chain.append(genesis)
        print(f"[Genesis] {genesis.hash[:16]}...")

    @property
    def last_block(self) -> Block:
        return self.chain[-1]

    def get_reward(self, height: int) -> float:
        halvings = height // HALVING_INTERVAL
        return INITIAL_REWARD / (2 ** halvings)

    def mine_block(self, transactions: Optional[List[dict]] = None) -> Block:
        if transactions is None:
            transactions = []

        height = self.last_block.height + 1
        reward = self.get_reward(height)

        # Add a simple coinbase-like transaction
        coinbase = {
            "type": "coinbase",
            "height": height,
            "reward": reward,
            "note": "Toy miner reward — not real money",
        }
        txs = [coinbase] + transactions

        block = Block(
            height=height,
            timestamp=time.time(),
            previous_hash=self.last_block.hash,
            transactions=txs,
            nonce=0,
        )

        print(f"\nMining block {height} (reward = {reward} BITM toy units)...")
        start = time.time()

        while True:
            block.hash = block.calculate_hash()
            if block.hash.startswith(DIFFICULTY_PREFIX):
                break
            block.nonce += 1

        elapsed = time.time() - start
        print(f"  Found nonce={block.nonce}  hash={block.hash[:16]}...  ({elapsed:.2f}s)")
        self.chain.append(block)
        return block

    def is_valid(self) -> bool:
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i - 1]

            if current.hash != current.calculate_hash():
                print(f"Invalid hash at height {current.height}")
                return False
            if current.previous_hash != previous.hash:
                print(f"Broken chain at height {current.height}")
                return False
            if not current.hash.startswith(DIFFICULTY_PREFIX):
                print(f"Insufficient PoW at height {current.height}")
                return False
        return True

    def print_summary(self):
        print("\n=== Chain summary ===")
        for b in self.chain:
            reward = next((t["reward"] for t in b.transactions if t.get("type") == "coinbase"), 0)
            print(f"  #{b.height:3d}  hash={b.hash[:12]}...  reward={reward}")
        print(f"Valid chain: {self.is_valid()}")


def main():
    print("BitMoney Educational Toy PoW Blockchain")
    print("======================================")
    print("This is a demonstration only. No real value. No privacy.\n")

    bc = ToyBlockchain()

    # Mine a few blocks
    for _ in range(5):
        bc.mine_block()

    bc.print_summary()
    print("\nDemo finished. See the main BitMoney repository docs for the real design.")


if __name__ == "__main__":
    main()
