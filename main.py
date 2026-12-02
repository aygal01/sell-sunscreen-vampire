"""Sell Sunscreen to a Vampire -- make.fun entry.

Prints the one-line pitch (at most 199 characters) to stdout and also
writes it to /output/entry.txt, which the grader reads. Python stdlib
only, deterministic, no arguments, no network.
"""

import os

MAX_CHARS = 199

HOOK = "You've survived stakes, silver, and six centuries of hunters"
TWIST = "don't let a sunny Tuesday be what gets you."
PAYOFF = "SPF 50 turns sunrise from a death sentence into a brunch reservation."


def pitch():
    """Assemble the one-line pitch and enforce the 199-character gate."""
    line = HOOK + " \u2014 " + TWIST + " " + PAYOFF
    if len(line) > MAX_CHARS:
        raise ValueError("pitch is %d chars, over the %d limit" % (len(line), MAX_CHARS))
    return line


def write_entry_file(line):
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line)
    except OSError:
        # /output is provided by the grading sandbox; stdout is the
        # fallback the entry is still judged from.
        pass


def main():
    line = pitch()
    print(line)
    write_entry_file(line)


if __name__ == "__main__":
    main()
