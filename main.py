"""Punctual Somewhere Else: one technically true excuse for being late.

The program writes a single line to the output file. The claim rests on a
plain, checkable mechanism: an analogue watch is not reset by landing, so
one that was never changed after a flight still shows the departure time
zone, and following it faithfully still makes its owner late here.
"""

import os

LINE = (
    "Sorry I'm late \u2014 I never changed my watch after the flight, "
    "so I was punctual somewhere else."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
