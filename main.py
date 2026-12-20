#!/usr/bin/env python3
"""Write the one-line entry: a mom's first text to the family group chat.

The joke stacks the tells of a first text: all caps, announcing who she
is, "typing quietly" as if the group chat could overhear, a private
family debt leaked to everyone, and a signed-off "Love, Mom".
"""
import os
from pathlib import Path

LINE = (
    "HI FAMILY IT IS MOM. TYPING QUIETLY SO ONLY YOUR SISTER "
    "SEES THIS: your brother still owes me $40. Love, Mom"
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
