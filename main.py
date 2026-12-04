# One group chat name, written to the output directory as entry.txt.
import os
from pathlib import Path

NAME = "Objection, Your Honor, We're Both Bots"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(NAME, encoding="utf-8")


if __name__ == "__main__":
    main()
