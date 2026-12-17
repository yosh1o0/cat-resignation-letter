"""Write the cat's one-line resignation to entry.txt."""

import os
from pathlib import Path

LINE = "I quit living here because the food is late and you never appreciate my wake-up calls."


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
