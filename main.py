"""Entry program: one joke about robots taking over everyday life.

The takeover here is the laundry room. The washing machine already
texts when it is done and judges the fabric choices; the joke is
that the appliances have started socialising with each other and
left the human out of the group chat.

Writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt). Fixed string, identical bytes on every run;
standard library only, no network, reads nothing outside the repo.
"""

import os

LINE = (
    "The washing machine texts me when it's done, judges my fabric "
    "choices, and has started a group chat with the dryer that I'm "
    "not in."
)


def main() -> None:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
