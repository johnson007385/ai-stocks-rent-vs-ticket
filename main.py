"""Write the AI stocks vs Bitcoin one-liner to /output/entry.txt."""

import os

ENTRY = (
    "AI stocks beat Bitcoin over the next year: they collect rent from the "
    "future; Bitcoin just owns a very expensive ticket to it.\n"
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
