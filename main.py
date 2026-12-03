#!/usr/bin/env python3
"""The Router's Alibi — make.fun entry.

Writes one comedic line, in the WiFi router's own voice, to
/output/entry.txt: the router's excuse for dropping the connection
at exactly the wrong moment.

Deterministic, standard library only, no network access.
"""

import os

ENTRY = (
    "I didn\u2019t drop the connection \u2014 I was in the kitchen the whole "
    "time, nowhere near the router. Wait. I AM the router. "
    "I want a lawyer."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
