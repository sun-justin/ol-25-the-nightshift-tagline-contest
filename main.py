"""Nightshift tagline entry: writes one tagline to /output/entry.txt."""

import os

ENTRY = "Nightshift counts real x402 agent payments on-chain, and publishes corrections when wrong."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
