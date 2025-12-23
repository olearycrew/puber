#!/usr/bin/env python3
"""
Bitcoin Mining Simulation Script

This script demonstrates the concept of Bitcoin mining but does NOT actually mine Bitcoin.
Real Bitcoin mining requires specialized hardware (ASICs) and is not feasible with Python
due to computational requirements.

This script simulates the proof-of-work algorithm used in Bitcoin mining.
"""

import hashlib
import time
import random

def sha256(data):
    """Compute SHA-256 hash of data."""
    return hashlib.sha256(data.encode('utf-8')).hexdigest()

def mine_block(previous_hash, difficulty):
    """
    Simulate mining a block with given difficulty.
    In real Bitcoin, difficulty adjusts to maintain ~10-minute block times.
    """
    nonce = 0
    target = '0' * difficulty  # Simplified target (real Bitcoin uses a numerical target)

    print(f"Starting mining with difficulty {difficulty}...")
    print(f"Target prefix: {target}")

    start_time = time.time()

    while True:
        # Create block header (simplified)
        block_header = f"{previous_hash}{nonce}"
        hash_result = sha256(block_header)

        if hash_result.startswith(target):
            end_time = time.time()
            print(f"Block mined! Nonce: {nonce}")
            print(f"Hash: {hash_result}")
            print(".2f")
            return nonce, hash_result

        nonce += 1

        # Prevent infinite loop in simulation - limit to reasonable attempts
        if nonce > 1000000:
            print("Mining simulation stopped after 1,000,000 attempts.")
            return None, None

def main():
    # Simulate mining a block
    previous_hash = "0000000000000000000000000000000000000000000000000000000000000000"  # Genesis-like
    difficulty = 4  # Very low difficulty for demonstration (Bitcoin's difficulty is much higher)

    print("Bitcoin Mining Simulation")
    print("=" * 30)
    print("Note: This is for educational purposes only.")
    print("Real Bitcoin mining requires specialized hardware and consumes significant electricity.")
    print()

    nonce, block_hash = mine_block(previous_hash, difficulty)

    if nonce is not None:
        print(f"Successfully 'mined' a block with nonce {nonce}")
    else:
        print("Failed to mine block within attempt limit.")

if __name__ == "__main__":
    main()