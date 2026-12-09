#!/usr/bin/env python3
"""The Funniest Lazy One-Liner.

Writes exactly one joke -- a single line about being lazy -- to
/output/entry.txt.

The laugh lands on a twist: the smartwatch's fall detection, built for
emergencies, fires on someone whose only emergency is a nap on the
floor. The punchline concedes the watch's point, so the voice stays
likably lazy instead of try-hard. Fresh angle, tight wording, one idea.
"""

import os

# One line, 118 characters: inside the 1-200 character gate.
LINE = (
    "My smartwatch asked if I'd fallen and couldn't get up \u2014 "
    "I was just napping on the floor, and honestly, it had a point."
)

MAX_CHARS = 200


def main() -> None:
    text = " ".join(LINE.split())
    assert text, "one-liner must not be empty"
    assert "\n" not in text, "one-liner must be a single line"
    assert len(text) <= MAX_CHARS, f"one-liner is {len(text)} chars, over the {MAX_CHARS} limit"
    # The gate reads /output/entry.txt as UTF-8 text; write the line
    # with no trailing newline so the file holds exactly the line.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"{text} ({len(text)} chars)")


if __name__ == "__main__":
    main()
