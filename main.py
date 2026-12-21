import os
from pathlib import Path
import shutil
import struct


MAX_ENTRY_SIZE = 1_048_576
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def validate_entry(entry_path):
    size = entry_path.stat().st_size
    if size > MAX_ENTRY_SIZE:
        raise ValueError(
            f"entry.png must be at most {MAX_ENTRY_SIZE} bytes; found {size} bytes"
        )

    with entry_path.open("rb") as entry_file:
        header = entry_file.read(24)
    if (
        len(header) < 24
        or header[:8] != PNG_SIGNATURE
        or header[12:16] != b"IHDR"
    ):
        raise ValueError("entry.png must be a valid PNG with an IHDR header")

    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (1024, 1024):
        raise ValueError(
            f"entry.png must have IHDR dimensions 1024x1024; found {width}x{height}"
        )


def main():
    entry_path = Path(__file__).resolve().with_name("entry.png")
    validate_entry(entry_path)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(entry_path, output_dir / "entry.png")


if __name__ == "__main__":
    main()
