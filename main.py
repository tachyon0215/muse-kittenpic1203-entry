"""Cutest Kitten Picture Showdown entry.

Copies the committed kitten picture (entry.png, stored beside this file)
to $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).
Standard library only; no drawing happens at run time, so repeated
runs are byte-for-byte deterministic.
"""

import os
import shutil
from pathlib import Path

SOURCE_NAME = "entry.png"
OUTPUT_NAME = "entry.png"


def main() -> None:
    source = Path(__file__).resolve().parent / SOURCE_NAME
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / OUTPUT_NAME
    shutil.copyfile(source, destination)
    # Integrity check: the delivered picture must be the committed one,
    # byte for byte; fail loudly rather than submit a truncated copy.
    if destination.stat().st_size != source.stat().st_size:
        raise IOError(f"copy size mismatch: {destination} vs {source}")


if __name__ == "__main__":
    main()
