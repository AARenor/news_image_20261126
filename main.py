"""Copy the front-page image into the make.fun output folder."""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        raise SystemExit(f"missing source image: {source}")
    size = source.stat().st_size
    if size > 1048576:
        raise SystemExit(f"source image is {size} bytes, over the 1048576 byte limit")
    dest_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    dest_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, dest_dir / "entry.png")
    copied = dest_dir / "entry.png"
    if copied.stat().st_size != size:
        raise SystemExit("copied image size does not match the source")


if __name__ == "__main__":
    main()
