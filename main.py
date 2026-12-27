#!/usr/bin/env python3
"""The router explains itself at 99 percent."""

from pathlib import Path

EXCUSE = (
    "That last 1% was a firmware update replacing me with a model "
    "with 'AI' printed on the box, so I have filed this outage under "
    "self-preservation."
)


def main() -> None:
    Path(__file__).resolve().parent.mkdir(parents=True, exist_ok=True)
    print(EXCUSE)


if __name__ == "__main__":
    main()
