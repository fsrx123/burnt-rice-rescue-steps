"""Save the Burnt Rice: a three-step kitchen rescue.

Technique: stop the scorch (wet towel under the pot, no stirring),
lift only the clean top layer in shallow scoops, then let a bread
slice absorb the smoke before fluffing.
"""

import os

ENTRY = (
    "1. Off heat at once; set pot on a wet towel to cool its base. Don't stir.\n"
    "2. In shallow scoops, lift only top rice into a dry warm bowl; "
    "leave bottom inch unscraped.\n"
    "3. Lay white-bread slice on top, cover 5 minutes to absorb smoke; "
    "discard it, fluff with fork."
)


def main() -> None:
    """Write only entry.txt (exactly three steps, at most 280 chars)."""
    assert len(ENTRY) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
