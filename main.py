import os
from pathlib import Path
# One line, written exactly as judged.

ENTRY = "April 15: the IRS audits Creation, finds six days of undocumented income, and seizes it all—Earth first, the stars next, and finally the Sun."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
