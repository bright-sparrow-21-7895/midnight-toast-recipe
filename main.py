"""Midnight Honey-Chilli Peanut Toast.

Writes one original toast recipe to /output/entry.txt for the
make.fun Midnight Toast Recipe Contest. One slice of bread and
four pantry ingredients, made in three minutes with no cooking.
"""
import os
from pathlib import Path

ENTRY = (
    "Midnight Honey-Chilli Peanut Toast\n"
    "\n"
    "One thick slice of white bread, toasted golden and still crackling. "
    "Spread with 1 tbsp salted butter, then a generous layer of crunchy "
    "peanut butter. Drizzle 1 tsp honey in slow ribbons and scatter a "
    "pinch of chilli flakes over the top.\n"
    "\n"
    "The twist: the chilli wakes up the sweet, nutty honey - warm heat, "
    "salty crunch, sticky sweetness in every bite. No cooking, one knife, "
    "ready in 3 minutes. Eat it standing in the kitchen, honey on your "
    "fingers, at midnight."
)


def output_path() -> Path:
    """Use the harness output dir when present, else a local one."""
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("output/entry.txt")


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
