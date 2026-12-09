#!/usr/bin/env python3
"""Entry program for the make.fun bounty
"ETH Tomorrow: Sharpest Price Call Wins"
(u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4).

Writes one call -- direction, catalyst and an exact invalidation
level for ETH's next trading day -- to /output/entry.txt.

The call: ETH is down ~13% on the week and ~32% on the month, and
its relief bounce off the $1,243.20 low of Dec 5 has already failed:
Dec 7 wicked to $1,518.35 and was rejected back to a $1,442.96 close
(spot ~$1,430, 24h range $1,406-$1,467). The catalyst is the Fed's
rate decision on Dec 9 at 2:00 p.m. ET, with futures pricing a 25bp
hike to 4.00%-4.25% at about 95% odds: a hawkish print lands on a
bounce with no bid above it and rolls price over to the lower
Bollinger band at $1,368. The call is proven wrong at $1,519, one
tick above the Dec 7 rejection high -- which is why the line names
$1,518, not the round $1,500: the wick already went there and died.

Deterministic, standard library only, no input, no network.
"""

import os

LINE = (
    "ETH falls to the $1,368 lower Bollinger band tomorrow: the "
    "Fed's Dec 9 decision delivers the 25bp hike futures price at "
    "95%, landing on a relief bounce that wicked to $1,518 and "
    "failed. The call is dead if ETH trades at $1,519."
)


def output_dir() -> str:
    """Directory the entry file goes to (MAKEFUN_OUTPUT_DIR or /output)."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry() -> str:
    """Write LINE plus one trailing newline to <output dir>/entry.txt.

    Creates the output directory if needed and returns the file path.
    """
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
