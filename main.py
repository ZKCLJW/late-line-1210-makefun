"""Write the one-line late excuse to the output directory."""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late - my houseplant staged an intervention "
    "about my punctuality, and it brought receipts."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
