"""Wisp Open golf card entry: copies the finished card image to the output."""
import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "card.jpg"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    if not source.is_file():
        raise FileNotFoundError(source)
    shutil.copyfile(source, out_dir / "entry.png")


if __name__ == "__main__":
    main()
