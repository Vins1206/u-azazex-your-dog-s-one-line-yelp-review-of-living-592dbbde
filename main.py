"""One-line Yelp review of the owner, written by the dog."""

import os

ENTRY = (
    "★★★★☆ Service is slow, the chef eats over the sink, and my bowl "
    "waits under his chair like a tip jar. He always drops something. "
    "I keep booking the same table."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
