"""Washing machine entry for make.fun: The Funniest Thing Your Washing
Machine Would Say.

Writes a single first-person line in the washing machine's voice to
/output/entry.txt.
"""

import os

ENTRY = (
    "You ignored my finished beep six hours ago, so your wet laundry is "
    "now my hostage. This isn't a malfunction. It's a negotiation."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
