"""Write the cold brew concentrate recipe to /output/entry.txt."""

import os
from pathlib import Path

RECIPE = (
    "100g coarse sea-salt coffee + 800g cold filtered water (1:8) in jar: "
    "stir 10s, lid, fridge 16h. Paper-filter, never squeeze. "
    "Dilute 1:1 water/milk. Pinch salt cuts bitterness."
)


def main() -> None:
    # The two anti-bitterness moves are the whole trick here: let the paper
    # filter drain on its own instead of squeezing the grounds, then finish
    # the diluted cup with a pinch of salt.
    assert 1 <= len(RECIPE) <= 180, len(RECIPE)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
