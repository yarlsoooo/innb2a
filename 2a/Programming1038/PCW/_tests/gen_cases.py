#!/usr/bin/env python3
"""Materialise the COMP1038 PCW black-box test cases under PCW/_tests/cases/.

Every expected stdout in this file was derived BY HAND from the coursework
spec (PCW/1.docx, rules R01-R16).  It is deliberately NOT derived from
PCW/cw1.c.  cw1.c is only used afterwards as an independent sanity check of
these expectations.

Layout per case:
    cases/<NN>_<name>/input.txt
    cases/<NN>_<name>/expected.txt
    cases/<NN>_<name>/expected_exit.txt

No trailing-normalisation is relied upon: expected.txt ends with a single LF
after the final line, exactly like the required program output.

Run:  python gen_cases.py
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CASES_DIR = os.path.join(HERE, "cases")

cases = []  # (name, exit_code, input_text, expected_text)


def add(name, exit_code, inp, exp):
    cases.append((name, exit_code, inp, exp))


def rpt(rows, total):
    """R06 report.  rows = [('<id>', '<minutes>', '<charge>')] as literal
    hand-checked strings; total is the literal hand-computed CNY amount."""
    lines = ["ID Minutes Charge"]
    for ident, minutes, charge in rows:
        lines.append(ident + " " + minutes + " " + charge)
    lines.append("Total: CNY " + total)
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------- examples --
# Spec example 1 (find, update, delete, add + final report).  R05 charges:
# 30 -> 1.50, 31 -> 3.00, 61 -> 3 blocks = 4.50, 600 -> capped 12.00.
add("01_example1", 0,
    "2\n4102 30\n3001 31\nF 4102\nU 4102 61\nD 3001\nA 5200 600\nR\nQ\n",
    rpt([("4102", "30", "1.50"), ("3001", "31", "3.00")], "4.50") +
    "Found: 4102 30 1.50\n" +
    "Updated: 4102 61 4.50\n" +
    "Deleted: 3001\n" +
    "Added: 5200 600 12.00\n" +
    rpt([("4102", "61", "4.50"), ("5200", "600", "12.00")], "16.50") +
    "Goodbye.\n")

# Spec example 2 (no initial records; empty report; F not found; Q).
add("02_example2", 0,
    "0\nF 1234\nQ\n",
    rpt([], "0.00") +
    "Not found.\n" +
    "Goodbye.\n")

# Spec example 3 (invalid initial count -1; only the error line; exit 1).
add("03_count_negative", 1,
    "-1\n",
    "Invalid count.\n")

# n = 21 is out of range (R03/R04); later input must be ignored.
add("04_count_21", 1,
    "21\n4102 30\nQ\n",
    "Invalid count.\n")

# ------------------------------------------------- initial record errors ----
# R04: read both numbers, then check ID -> duration -> duplicate; print only
# the first error line, return 1, no report, ignore later input.
add("05_initial_invalid_id", 1,
    "1\n999 30\nF 4102\nQ\n",
    "Invalid ID.\n")

add("06_initial_invalid_duration", 1,
    "1\n4102 0\nF 4102\nQ\n",
    "Invalid duration.\n")

add("07_initial_duplicate_id", 1,
    "2\n4102 30\n4102 60\nF 4102\nQ\n",
    "Duplicate ID.\n")

# Initial check order: ID out of range AND duration out of range -> ID wins.
add("38_initial_check_order", 1,
    "1\n999 0\n",
    "Invalid ID.\n")

# Second initial pair invalid after a valid first pair: still no report.
add("40_initial_second_invalid_duration", 1,
    "2\n1001 10\n1002 601\nR\nQ\n",
    "Invalid duration.\n")

# Duplicate detected among earlier initial records only (partial valid data).
add("32_initial_error_partial", 1,
    "3\n1001 10\n1002 20\n1002 30\nR\nQ\n",
    "Duplicate ID.\n")

# --------------------------------------------------------------- R16 EOF ----
# EOF while reading n (empty input).
add("08_eof_count", 1,
    "",
    "Input error.\n")

# EOF while waiting for the first command (after the initial report).
add("09_eof_command", 1,
    "1\n4102 30\n",
    rpt([("4102", "30", "1.50")], "1.50") + "Input error.\n")

# Spec R16 example: "U 99" then EOF -> "Input error." BEFORE any ID check.
add("10_eof_mid_update", 1,
    "1\n4102 30\nU 99\n",
    rpt([("4102", "30", "1.50")], "1.50") + "Input error.\n")

# EOF while waiting for the single F value.
add("11_eof_mid_find", 1,
    "1\n4102 30\nF\n",
    rpt([("4102", "30", "1.50")], "1.50") + "Input error.\n")

# EOF while waiting for the second value of A.
add("24_eof_mid_add", 1,
    "1\n4102 30\nA 5200\n",
    rpt([("4102", "30", "1.50")], "1.50") + "Input error.\n")

# EOF while waiting for the single D value.
add("25_eof_mid_delete", 1,
    "1\n4102 30\nD\n",
    rpt([("4102", "30", "1.50")], "1.50") + "Input error.\n")

# EOF on the initial record ID (n was read, no pair values).
add("33_eof_initial_id", 1,
    "1\n",
    "Input error.\n")

# EOF on the initial duration (ID was read, duration missing).
add("34_eof_initial_minutes", 1,
    "1\n4102\n",
    "Input error.\n")

# n = 0 report printed, then EOF while waiting for a command.
add("35_n0_eof", 1,
    "0\n",
    rpt([], "0.00") + "Input error.\n")

# Output printed before the EOF must be preserved (R16).
add("37_eof_preserves_output", 1,
    "1\n4102 30\nF 4102\n",
    rpt([("4102", "30", "1.50")], "1.50") +
    "Found: 4102 30 1.50\n" +
    "Input error.\n")

# --------------------------------------------------------- invalid command --
# R15: lowercase letters are invalid commands and take no arguments;
# q must NOT quit - the following R and Q are still processed.
add("12_lowercase_commands", 0,
    "1\n4102 30\nf\nu\na\nd\nr\nq\nR\nQ\n",
    rpt([("4102", "30", "1.50")], "1.50") +
    "Invalid command.\n" * 6 +
    rpt([("4102", "30", "1.50")], "1.50") +
    "Goodbye.\n")

# Invalid command followed by a valid command: records unchanged.
add("13_other_letter_then_q", 0,
    "1\n4102 30\nZ\nR\nQ\n",
    rpt([("4102", "30", "1.50")], "1.50") +
    "Invalid command.\n" +
    rpt([("4102", "30", "1.50")], "1.50") +
    "Goodbye.\n")

# Invalid command then EOF: R16 says EOF while waiting for the next command
# is an input error (strict R16 reading, see README).
add("14_invalid_command_eof", 1,
    "1\n4102 30\nZ\n",
    rpt([("4102", "30", "1.50")], "1.50") +
    "Invalid command.\n" +
    "Input error.\n")

# ------------------------------------------------------------- operations --
# Capacity (20 stored) and R11 check order: duplicate before capacity.
# A 5200 30 at capacity -> Capacity reached.
# A 1000 30 at capacity but already stored -> Duplicate ID. (duplicate first)
# D frees a slot; re-adding 1000 puts it at the end.
add("15_capacity_and_checks", 0,
    "20\n" +
    "".join("%d 30\n" % i for i in range(1000, 1020)) +
    "A 5200 30\nA 1000 30\nD 1000\nA 1000 45\nR\nQ\n",
    rpt([("%d" % i, "30", "1.50") for i in range(1000, 1020)], "30.00") +
    "Capacity reached.\n" +
    "Duplicate ID.\n" +
    "Deleted: 1000\n" +
    "Added: 1000 45 3.00\n" +
    rpt([("%d" % i, "30", "1.50") for i in range(1001, 1020)] +
        [("1000", "45", "3.00")], "31.50") +
    "Goodbye.\n")

# Delete then re-add the same ID: it goes to the end (R12/R06).
add("16_delete_readd_end", 0,
    "3\n1001 10\n1002 20\n1003 30\nD 1002\nA 1002 40\nR\nQ\n",
    rpt([("1001", "10", "1.50"), ("1002", "20", "1.50"),
         ("1003", "30", "1.50")], "4.50") +
    "Deleted: 1002\n" +
    "Added: 1002 40 3.00\n" +
    rpt([("1001", "10", "1.50"), ("1003", "30", "1.50"),
         ("1002", "40", "3.00")], "6.00") +
    "Goodbye.\n")

# U with the identical duration is still a success, position unchanged.
add("17_update_same_duration", 0,
    "3\n1001 10\n1002 30\n1003 60\nU 1002 30\nR\nQ\n",
    rpt([("1001", "10", "1.50"), ("1002", "30", "1.50"),
         ("1003", "60", "3.00")], "6.00") +
    "Updated: 1002 30 1.50\n" +
    rpt([("1001", "10", "1.50"), ("1002", "30", "1.50"),
         ("1003", "60", "3.00")], "6.00") +
    "Goodbye.\n")

# R02: several spaces / tabs / blank lines as separators, leading separators.
add("18_separators", 0,
    "\t \n\n 2\t\n4102\t\t30\n\n3001 31\n\n\n F\t4102 \n\n"
    "U   4102  61\n\n\nR\n\nQ\n",
    rpt([("4102", "30", "1.50"), ("3001", "31", "3.00")], "4.50") +
    "Found: 4102 30 1.50\n" +
    "Updated: 4102 61 4.50\n" +
    rpt([("4102", "61", "4.50"), ("3001", "31", "3.00")], "7.50") +
    "Goodbye.\n")

# R02/R10: optional + signs and leading zeros (+0010 style).
add("19_signs_zeros", 0,
    "+0002\n+4102 +0030\n003001 0031\nF +04102\nU 4102 +0061\n"
    "A +05200 +0600\nR\nQ\n",
    rpt([("4102", "30", "1.50"), ("3001", "31", "3.00")], "4.50") +
    "Found: 4102 30 1.50\n" +
    "Updated: 4102 61 4.50\n" +
    "Added: 5200 600 12.00\n" +
    rpt([("4102", "61", "4.50"), ("3001", "31", "3.00"),
         ("5200", "600", "12.00")], "19.50") +
    "Goodbye.\n")

# Final command letter Q with no trailing newline at EOF.
add("20_no_trailing_newline", 0,
    "0\nQ",
    rpt([], "0.00") + "Goodbye.\n")

# R05 charge boundaries: 30/31/60/61/210/211/600 minutes.
#  30 -> 1.50, 31 -> 3.00, 60 -> 3.00, 61 -> 4.50,
#  210 -> 10.50, 211 -> 12.00 (8 blocks), 600 -> 12.00 (capped)
#  total = 46.50
add("21_charge_boundaries", 0,
    "7\n1000 30\n1001 31\n1002 60\n1003 61\n1004 210\n1005 211\n1006 600\nQ\n",
    rpt([("1000", "30", "1.50"), ("1001", "31", "3.00"),
         ("1002", "60", "3.00"), ("1003", "61", "4.50"),
         ("1004", "210", "10.50"), ("1005", "211", "12.00"),
         ("1006", "600", "12.00")], "46.50") +
    "Goodbye.\n")

# Total formatting: 20 x 12.00 = 240.00, no padding, exactly two decimals.
add("22_total_240", 0,
    "20\n" + "".join("%d 600\n" % i for i in range(1000, 1020)) + "Q\n",
    rpt([("%d" % i, "600", "12.00") for i in range(1000, 1020)], "240.00") +
    "Goodbye.\n")

# R14: everything after Q is ignored (exit 0, no further output).
add("23_ignore_after_q", 0,
    "1\n4102 30\nQ\nF 4102\nR\nZ\n999 5\n",
    rpt([("4102", "30", "1.50")], "1.50") + "Goodbye.\n")

# R08/R09-R12 check order.  U: ID first, then duration, then existence;
# a failed value check leaves records unchanged and continues.
add("26_check_order_update", 0,
    "1\n4102 30\nU 999 0\nU 4102 0\nU 4102 601\nU 4102 30\nR\nQ\n",
    rpt([("4102", "30", "1.50")], "1.50") +
    "Invalid ID.\n" +
    "Invalid duration.\n" +
    "Invalid duration.\n" +
    "Updated: 4102 30 1.50\n" +
    rpt([("4102", "30", "1.50")], "1.50") +
    "Goodbye.\n")

# A: ID range, then duration range, then duplicate, then capacity.
add("27_check_order_add", 0,
    "1\n4102 30\nA 999 0\nA 4102 0\nA 4102 601\nA 4102 -5\n"
    "A 4102 30\nA 5200 15\nR\nQ\n",
    rpt([("4102", "30", "1.50")], "1.50") +
    "Invalid ID.\n" +
    "Invalid duration.\n" +
    "Invalid duration.\n" +
    "Invalid duration.\n" +
    "Duplicate ID.\n" +
    "Added: 5200 15 1.50\n" +
    rpt([("4102", "30", "1.50"), ("5200", "15", "1.50")], "3.00") +
    "Goodbye.\n")

# F: ID range, then found / not found.
add("28_find_cases", 0,
    "1\n4102 30\nF 999\nF 5200\nF 4102\nQ\n",
    rpt([("4102", "30", "1.50")], "1.50") +
    "Invalid ID.\n" +
    "Not found.\n" +
    "Found: 4102 30 1.50\n" +
    "Goodbye.\n")

# D: ID range, then not found, then deleted; deleting the last record leaves
# an empty report.
add("29_delete_cases", 0,
    "1\n4102 30\nD 999\nD 5200\nD 4102\nR\nQ\n",
    rpt([("4102", "30", "1.50")], "1.50") +
    "Invalid ID.\n" +
    "Not found.\n" +
    "Deleted: 4102\n" +
    rpt([], "0.00") +
    "Goodbye.\n")

# Valid boundary values: ID 1000 / 9999, duration 1 / 600.
add("30_boundary_values", 0,
    "2\n1000 1\n9999 600\nQ\n",
    rpt([("1000", "1", "1.50"), ("9999", "600", "12.00")], "13.50") +
    "Goodbye.\n")

# Printing a report does not change records or order.  There is the initial
# report after the records, then one report per R command: 1 + 2 = 3 reports.
add("31_multiple_reports", 0,
    "2\n4102 30\n3001 31\nR\nR\nQ\n",
    rpt([("4102", "30", "1.50"), ("3001", "31", "3.00")], "4.50") * 3 +
    "Goodbye.\n")

# U on a valid but absent ID -> Not found.; records unchanged.
add("36_update_not_found", 0,
    "1\n4102 30\nU 5200 61\nR\nQ\n",
    rpt([("4102", "30", "1.50")], "1.50") +
    "Not found.\n" +
    rpt([("4102", "30", "1.50")], "1.50") +
    "Goodbye.\n")

# ID above the upper bound is also an invalid ID (R03/R09).
add("39_id_upper_bound", 0,
    "1\n4102 30\nF 10000\nA 10000 30\nQ\n",
    rpt([("4102", "30", "1.50")], "1.50") +
    "Invalid ID.\n" +
    "Invalid ID.\n" +
    "Goodbye.\n")

# Trailing separators (spaces/tabs/newlines) around commands are allowed;
# trailing whitespace after the final Q is ignored.
add("41_trailing_separators", 0,
    "1\n4102  30  \n  F   4102   \n\t \n Q  ",
    rpt([("4102", "30", "1.50")], "1.50") +
    "Found: 4102 30 1.50\n" +
    "Goodbye.\n")

# R02: records and commands need not each occupy a separate line - the whole
# program input on one line, ending with Q and no trailing newline (same
# operation sequence as spec example 1).
add("42_all_one_line", 0,
    "2 4102 30 3001 31 F 4102 U 4102 61 D 3001 A 5200 600 R Q",
    rpt([("4102", "30", "1.50"), ("3001", "31", "3.00")], "4.50") +
    "Found: 4102 30 1.50\n" +
    "Updated: 4102 61 4.50\n" +
    "Deleted: 3001\n" +
    "Added: 5200 600 12.00\n" +
    rpt([("4102", "61", "4.50"), ("5200", "600", "12.00")], "16.50") +
    "Goodbye.\n")


def main():
    if os.path.isdir(CASES_DIR):
        # Only remove previously generated case directories, never anything else.
        for entry in os.listdir(CASES_DIR):
            full = os.path.join(CASES_DIR, entry)
            if os.path.isdir(full):
                for fn in os.listdir(full):
                    os.remove(os.path.join(full, fn))
                os.rmdir(full)
    else:
        os.makedirs(CASES_DIR)

    for name, exit_code, inp, exp in cases:
        d = os.path.join(CASES_DIR, name)
        os.makedirs(d)
        with open(os.path.join(d, "input.txt"), "w", encoding="ascii",
                  newline="") as f:
            f.write(inp)
        with open(os.path.join(d, "expected.txt"), "w", encoding="ascii",
                  newline="") as f:
            f.write(exp)
        with open(os.path.join(d, "expected_exit.txt"), "w", encoding="ascii",
                  newline="") as f:
            f.write("%d\n" % exit_code)

    print("wrote %d cases to %s" % (len(cases), CASES_DIR))


if __name__ == "__main__":
    sys.exit(main())
