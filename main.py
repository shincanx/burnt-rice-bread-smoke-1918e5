"""Bread Takes the Smoke - three-step burnt rice rescue."""

import os

STEPS = [
    "1. Kill the heat and spoon only the pale top rice into a wide bowl, never scraping the crust.",
    "2. Spread it thin for 3 minutes so steam escapes and grains stay separate.",
    "3. Lay plain white bread on top, cover 5 minutes to absorb smoke, remove bread and fluff.",
]


def render() -> str:
    """Join the three rescue steps, one per line, with a trailing newline."""
    return "\n".join(STEPS) + "\n"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.txt")
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(render())


if __name__ == "__main__":
    main()
