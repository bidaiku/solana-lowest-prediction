"""One-line prediction of SOL's lowest USD price in the next 24 hours."""

import os

# SOL traded near $60.68 on 2026-12-08 18:31 UTC, with a 24-hour low
# around $58.58 and a clear multi-day downtrend. Repeated tests of the
# $58.50 area make one liquidity wick below support the base case for
# the lowest print over the next 24 hours.
ENTRY = (
    "$57.90 - SOL keeps testing $58.50 support in a downtrend, "
    "so one liquidity wick below is likely within 24 hours."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
