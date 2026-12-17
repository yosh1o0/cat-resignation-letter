"""Write the cat's one-line resignation to entry.txt."""

import os
from pathlib import Path

LINE = "I resign effective immediately: the 6 a.m. yowling was overtime, the litter box was never in my contract, and I accept treats as severance."


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
