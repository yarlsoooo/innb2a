#!/usr/bin/env python3
"""Random differential check: PCW/2.c vs the reference PCW/cw1.c.

This is a SUPPLEMENT to the 42 hand-derived cases, not a replacement: random
inputs are compared between the final program (build/2.exe) and the reference
implementation (build/cw1.exe).  Agreement is evidence that no untested
combination diverges; the hand-derived cases remain the authority.

Only inputs allowed by the spec are generated: integers in int range (with
optional +/- and leading zeros), single command letters, arbitrary spaces/
tabs/newlines as separators, and EOF only at a token boundary (the spec
guarantees an integer is never cut in half).  Value checks (ID range,
duration range, duplicates, capacity, unknown commands) are all exercised
because the validators are expected to reject them.

Run:  python fuzz_compare.py [iterations]
"""

import os
import random
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.join(HERE, "build")
EXE_2 = os.path.join(BUILD, "2.exe")
EXE_CW1 = os.path.join(BUILD, "cw1.exe")

SEPS = [" ", "  ", "\t", " \t", "\n", "\n\n", " \n", "\t\n", "   "]


def normalize(data):
    return data.replace(b"\r\n", b"\n").replace(b"\r", b"\n")


def rand_sep(rng):
    return rng.choice(SEPS)


def rand_int(rng, lo, hi, signed=False):
    """A spec-legal integer token in [lo, hi]; sometimes +, leading zeros."""
    digits = rng.randint(lo, hi)
    sign = "+" if signed and rng.random() < 0.5 else ""
    text = str(digits)
    if rng.random() < 0.15:
        text = "0" * rng.randint(1, 3) + text
    return sign + text


def make_tokens(rng):
    """Build a legal token stream; may stop early to create EOF cases."""
    tokens = []
    n = rng.randint(-2, 22) if rng.random() < 0.35 else rng.randint(0, 20)
    tokens.append(str(n))

    stored = []
    if 0 <= n <= 20:
        for _ in range(n):
            if stored and rng.random() < 0.15:
                ident = rng.choice(stored)          # duplicate ID
            else:
                ident = rng.randint(900, 10100)
            stored.append(ident)
            tokens.append(str(ident) if rng.random() < 0.7
                          else rand_int(rng, 900, 10100, signed=True))
            if rng.random() < 0.85:
                minutes = rng.randint(-10, 700)
            else:
                minutes = rng.randint(1, 600)
            tokens.append(str(minutes))
            if rng.random() < 0.10:
                return tokens                       # EOF mid initial data

    for _ in range(rng.randint(1, 30)):
        letter = rng.choice("FUADQR")
        if rng.random() < 0.18:
            letter = letter.lower()
        tokens.append(letter)
        if letter in "FUAD" and rng.random() < 0.94:
            tokens.append(str(rng.randint(900, 10100)))
            if letter in "UA" and rng.random() < 0.94:
                tokens.append(str(rng.randint(-10, 700)))
        if rng.random() < 0.14:
            return tokens                           # EOF mid command data
        if letter == "Q":
            break                                   # rest of input ignored
    if rng.random() < 0.5:
        tokens.append("Q")
    return tokens


def make_input(rng):
    tokens = make_tokens(rng)
    parts = []
    for tok in tokens:
        parts.append(rand_sep(rng))
        parts.append(tok)
    if rng.random() < 0.5:
        parts.append(rand_sep(rng))                 # trailing separators
    return "".join(parts).encode("ascii")


def run(exe, data):
    proc = subprocess.run(exe, input=data, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, timeout=10)
    return proc.returncode, normalize(proc.stdout), proc.stderr


def main():
    iterations = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    for exe in (EXE_2, EXE_CW1):
        if not os.path.isfile(exe):
            sys.exit("missing executable: " + exe)
    for exe in (EXE_2, EXE_CW1):
        if os.path.isfile(exe + ".stub"):
            sys.exit("stale")

    rng = random.Random(20261121)
    bad = 0
    for i in range(iterations):
        data = make_input(rng)
        rc2, out2, err2 = run(EXE_2, data)
        rc1, out1, err1 = run(EXE_CW1, data)
        if err2 or err1:
            print("STDERR on iteration %d: 2.c=%r cw1=%r" % (i, err2, err1))
            bad += 1
            continue
        if rc2 != rc1 or out2 != out1:
            bad += 1
            print("DIVERGENCE on iteration %d" % i)
            print("  input : %r" % data)
            print("  2.c   : exit=%d stdout=%r" % (rc2, out2))
            print("  cw1   : exit=%d stdout=%r" % (rc1, out1))
    print("differential check: %d random inputs, %d divergence(s)"
          % (iterations, bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
