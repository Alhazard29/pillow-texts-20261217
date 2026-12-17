"""Your Pillow Texts You at Midnight: one deadpan line, written to /output/entry.txt."""

import os

LINE = (
    "Dave, at 12:06 you punched me in your sleep, apologised to the lamp, "
    "and rolled over. The lamp forgave you. I haven't."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
