#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say.

Writes one short line, in the washing machine's own first-person voice,
to /output/entry.txt. The machine is an auditor of its own drum: it counts
the socks in, counts them out, and when the numbers do not reconcile it
opens an investigation — only to find the prime suspect is itself.
Standard library only; no input, no network, no side effects beyond the
single output file.
"""

import os

LINE = (
    "Seven socks went in, six came out. "
    "I audited the drum, interrogated the spin cycle "
    "\u2014 and the prime suspect is me."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} characters"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
