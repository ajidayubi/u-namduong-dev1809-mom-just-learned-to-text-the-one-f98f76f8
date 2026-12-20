# SPDX-License-Identifier: MIT
"""Typing Quietly: pick Mom's funniest first text and write it out.

Several candidate one-liners are scored on three things a brand-new
texter gives away: shouting in caps, leaking a private aside to the
whole family group chat, and saying it without padding. The best
scoring line is written to entry.txt in the output directory.
"""

import os
import re

CANDIDATES = [
    "HI FAMILY IT IS MOM. TYPING QUIETLY SO ONLY YOUR SISTER SEES THIS: "
    "your brother still owes me $40. Love, Mom",
    "HELLO FAMILY THIS IS MOM I AM TEXTING NOW HOW ARE YOU ALL TODAY",
    "hi sweetie don't tell your brother but he still owes me money ok",
    "MOM HERE. WHY IS EVERYONE SHOUTING. I AM NOT SHOUTING. LOVE MOM",
    "Dear family, I have learned to text and I am very proud. Mother",
    "ITS MOM!! I PRESSED SEND BY ACCIDENT. IGNORE THIS. AND THE LAST ONE",
    "psst only you can see this right? your sister borrowed my card",
    "GOOD MORNING FAMILY. THIS IS MOM. PLEASE REPLY SO I KNOW IT WORKED",
]

LEAK_WORDS = ("quietly", "only", "sees this", "don't tell", "psst")
DEBT_WORDS = ("owes", "borrowed", "$")


def caps_score(line):
    """Reward a shouty opening that settles down, like real Mom typing."""
    letters = [ch for ch in line if ch.isalpha()]
    if not letters:
        return 0.0
    upper = sum(1 for ch in letters if ch.isupper())
    ratio = upper / len(letters)
    # All caps is loud but flat; a caps start with a normal tail reads
    # like someone who found the caps lock halfway through.
    if ratio >= 0.95:
        return 1.0
    if 0.35 <= ratio <= 0.75:
        return 3.0
    return ratio * 2.0


def leak_score(line):
    """Reward a private aside accidentally sent to everyone."""
    low = line.lower()
    score = 0.0
    for word in LEAK_WORDS:
        if word in low:
            score += 1.5
    for word in DEBT_WORDS:
        if word in low:
            score += 1.0
    if "sister" in low and "brother" in low:
        score += 2.0  # naming both kids makes the leak land harder
    if re.search(r"\$\d+", line):
        score += 1.5  # a specific amount is funnier than vague money
    return score


def economy_score(line):
    """Reward lines that use the space without padding or trailing off."""
    length = len(line)
    if length < 40:
        return length / 40.0
    if length <= 115:
        return 2.0 + (length - 40) / 75.0
    return 1.0


def total_score(line):
    return caps_score(line) + leak_score(line) + economy_score(line)


def is_valid(line):
    """The gate: one UTF-8 line of 1 to 120 characters, not just space."""
    return 1 <= len(line) <= 120 and bool(line.strip()) and "\n" not in line


def pick_winner(candidates):
    valid = [line for line in candidates if is_valid(line)]
    if not valid:
        raise ValueError("no candidate passes the 1-120 character gate")
    # Highest score wins; ties break toward the shorter, punchier line
    # and then alphabetically, so every run picks the same winner.
    return max(valid, key=lambda line: (total_score(line), -len(line), line))


def main():
    winner = pick_winner(CANDIDATES)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(winner + "\n")


if __name__ == "__main__":
    main()
