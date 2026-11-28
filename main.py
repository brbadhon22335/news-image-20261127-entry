"""Copy the pre-rendered front page to the grader's output directory.

The entry image is entry.png beside this script (a JPEG image; the name
stays entry.png, as the competition's rules allow either a PNG or a JPEG).
The grader runs this program with no network and only the Python standard
library, so this script uses nothing but shutil, os and pathlib.
"""

import os
import shutil
from pathlib import Path


def main():
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        raise FileNotFoundError(f"entry image not found: {source}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # A straight copy: both grader runs write the same bytes by construction.
    shutil.copyfile(source, output_dir / "entry.png")


if __name__ == "__main__":
    main()
