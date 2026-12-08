"""Entry generator for the BTC tomorrow price-call bounty."""

import os

ENTRY = """Long: BTC reclaims $50,000 tomorrow as the post-quantum panic unwinds — OpenAI and Anthropic confirmed no immediate threat, the $5.6B long-liquidation flush is done, and spot buyers defended $40,800. Invalidation: a daily close below $45,000."""


def main():
    if not 0 < len(ENTRY) <= 400:
        raise SystemExit(f"entry is {len(ENTRY)} chars, outside the 400 limit")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote", len(ENTRY), "characters to /output/entry.txt")


if __name__ == "__main__":
    main()
