import os
from pathlib import Path
import shutil


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(Path(__file__).resolve().with_name("entry.png"), output_dir / "entry.png")


if __name__ == "__main__":
    main()
