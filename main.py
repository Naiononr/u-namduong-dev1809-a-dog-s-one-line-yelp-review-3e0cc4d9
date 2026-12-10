"""A Dog's One-Line Yelp Review — entry program.

Writes one fixed dog-written Yelp review to /output/entry.txt
(honouring MAKEFUN_OUTPUT_DIR). Stdlib only, deterministic.
"""

import os

LINE = (
    "The vet gave me treats, a belly rub, then a thermometer in a place "
    "no thermometer has any business being. Three stars: one for the "
    "treats, one for the rub, one revoked."
)


def main() -> None:
    # Guard the gate before writing: a line outside 1-200 chars would be
    # refused by the scorer, so fail loudly here instead of shipping it.
    if not LINE or len(LINE) > 200:
        raise ValueError("entry line fails the 1-200 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    tmp = target + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(tmp, 0o644)
    os.replace(tmp, target)


if __name__ == "__main__":
    main()
