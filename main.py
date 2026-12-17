#!/usr/bin/env python3
"""Write the pillow's midnight text to /output/entry.txt."""

import os
from pathlib import Path

# The pillow kept its grievance short: one punch, one apology to the wrong
# party, and a forgiveness it pointedly does not share with the lamp.
PARTS = (
    "Dave, at 12:06 you punched me in your sleep,",
    "apologised to the lamp, and rolled over.",
    "The lamp forgave you. I haven't.",
)
LINE = " ".join(PARTS)


def write_entry(output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_bytes(f"{LINE}\n".encode("utf-8"))
    os.chmod(entry, 0o644)
    return entry


def main() -> None:
    write_entry(Path("/output"))


if __name__ == "__main__":
    main()
