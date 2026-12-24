"""Write the empty mug's 3 PM refill text to the output directory."""

import os
from pathlib import Path

ENTRY = (
    "3 PM. It's me, your mug — empty since the standup, holding only "
    "a coffee ring and abandonment issues. One refill and I'll forgive you."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
