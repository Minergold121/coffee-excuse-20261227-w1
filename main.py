"""One excuse, in the coffee machine's own voice, where the judge looks."""

import os

ENTRY = (
    "The beans formed a picket line in my hopper at dawn, and my "
    "grinder won't cross it — so your espresso is coming through "
    "one scab drip at a time."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
