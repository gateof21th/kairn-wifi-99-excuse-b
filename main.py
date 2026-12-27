#!/usr/bin/env python3
"""The router explains itself at 99 percent."""

EXCUSE = (
    "That last 1% was a firmware update replacing me with a model "
    "with 'AI' printed on the box, so I have filed this outage under "
    "self-preservation."
)


def main() -> None:
    # Gate: exactly one line, 1-180 characters. Fail loudly rather
    # than print an entry the gate would reject.
    assert "\n" not in EXCUSE, "excuse must be a single line"
    assert 1 <= len(EXCUSE) <= 180, f"excuse is {len(EXCUSE)} chars"
    print(EXCUSE)


if __name__ == "__main__":
    main()
