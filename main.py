"""One sentence that makes a stranger smile: a dropped smile, returned
in person -- warm, a little absurd, and over before the stranger can
decide whether to laugh or call security.
"""

import os

LINE = (
    "You dropped this -- your smile, I think; it was lying on the "
    "pavement and I thought you might want it back."
)


def make_a_stranger_smile() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # the entry: one sentence, 107 characters


if __name__ == "__main__":
    make_a_stranger_smile()
