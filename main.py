#!/usr/bin/env python3
"""The Thanksgiving Ruling.

A single reply that ends any group-chat argument by changing what
continuing the argument costs.

The mechanism is a trap with no good exit. The line does not take a
side, refute a claim, or ask anyone to calm down, so there is nothing
in it to argue against. Instead it quietly attaches a price to the
very next paragraph: whoever sends it has just volunteered to host
Thanksgiving and to explain this entire argument to Grandma.

That makes the next paragraph itself the losing move. Typing a long
rebuttal no longer proves a point; it proves the sender accepted the
ruling and took on the hosting, the cooking, the seating plan, and
the family debrief. Staying silent, by contrast, costs nothing and
lets everyone pretend they chose dignity over a paragraph.

Grandma is the enforcement clause. An abstract penalty can be
shrugged off in a chat, but explaining a group-chat argument to
Grandma is concrete, embarrassing, and impossible to spin. Hosting
Thanksgiving adds a second, equally concrete burden: money, space,
dishes, and relatives. Together they are heavy enough that nobody
wants to be first, and because everyone is waiting for someone else
to pay, nobody sends anything at all.

The argument therefore does not end because it was resolved. It ends
because continuing it has been made more expensive than dropping it,
and because the first person to forget that pays in full.
"""

import os
import sys

LINE = (
    "Ruling: whoever sends the next paragraph hosts Thanksgiving "
    "and explains this to Grandma."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280
MAX_WORDS = 25


def validate(line: str) -> str:
    """Return the line unchanged if it satisfies every entry rule.

    Raises ValueError with a specific reason otherwise. The checks
    mirror the bounty constraints so a bad edit fails loudly here
    rather than silently producing an invalid entry file.
    """
    if not isinstance(line, str):
        raise ValueError("line must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line with no newline")
    if "\t" in line:
        raise ValueError("line must not contain a tab")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing space")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} characters")
    words = line.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError(f"line must be at most {MAX_WORDS} words")
    # Both anchors must survive any edit: Thanksgiving is the price
    # of continuing, and Grandma is who makes that price impossible
    # to talk your way out of. Losing either one breaks the ruling.
    for anchor in ("Thanksgiving", "Grandma"):
        if anchor not in line:
            raise ValueError(f"line must contain {anchor!r}")
    if "  " in line:
        raise ValueError("line must use single spaces between words")
    return line


def main() -> int:
    try:
        line = validate(LINE)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1

    output_dir = os.path.dirname(OUTPUT_PATH)
    try:
        os.makedirs(output_dir, exist_ok=True)
        # Write exactly the line: no trailing newline, so the file
        # contains the reply and nothing else.
        with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
            handle.write(line)
    except OSError as exc:
        print(f"could not write {OUTPUT_PATH}: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
