"""Randomized/directed verification of StockFlow.hdl against refmodel.py.

Usage (from the workspace root or anywhere):
    python _dev/stock/run.py [case-name ...]

The script copies the delivered .hdl files into _dev/stock/run/ (the Hardware
Simulator resolves chip files relative to the .tst file), writes one .tst per
case, runs the real nand2tetris Hardware Simulator headless, parses the .out
file and compares every output pin with the Python reference model.

Exit code 0 means every output row of every case matched.
"""

import os
import shutil
import subprocess
import sys

import gen
from refmodel import StockFlowRef

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
RUN_DIR = os.path.join(HERE, "run")
SIMULATOR = r"D:\nand2tetris\tools\HardwareSimulator.bat"
TIMEOUT_SECONDS = 600


def prepare_run_dir():
    """Copy StockFlow.hdl and all Sf*.hdl helper chips into the scratch folder."""
    os.makedirs(RUN_DIR, exist_ok=True)
    for name in os.listdir(RUN_DIR):
        if name.endswith(".tst") or name.endswith(".out"):
            os.remove(os.path.join(RUN_DIR, name))
    copied = 0
    for name in sorted(os.listdir(ROOT)):
        if not name.endswith(".hdl"):
            continue
        if name == "StockFlow.hdl" or name.startswith("Sf"):
            shutil.copyfile(os.path.join(ROOT, name), os.path.join(RUN_DIR, name))
            copied += 1
    return copied


def run_simulator(tst_path):
    result = subprocess.run(
        [SIMULATOR, tst_path],
        capture_output=True, text=True, timeout=TIMEOUT_SECONDS,
    )
    return result.returncode, (result.stdout or "") + (result.stderr or "")


def parse_out(out_path, expected_columns):
    """Parse a %B-only Hardware Simulator output file into rows of cells.

    The simulator truncates long column headings to the display width, so the
    header line is only used to skip the first row; column order is taken from
    the output-list that gen.py wrote.
    """
    with open(out_path, "r", encoding="utf-8") as handle:
        lines = handle.read().splitlines()
    rows = [line for line in lines if line.strip().startswith("|")]
    if not rows:
        return []
    parsed = []
    for line in rows[1:]:
        cells = [cell.strip() for cell in line.split("|")[1:-1]]
        if len(cells) != expected_columns:
            raise ValueError("column count mismatch in output row: %r" % line)
        parsed.append(cells)
    return parsed


def run_case(name, steps):
    tst_path = os.path.join(RUN_DIR, name + ".tst")
    out_path = os.path.join(RUN_DIR, name + ".out")
    with open(tst_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(gen.build_tst(steps, name + ".out"))
    if os.path.exists(out_path):
        os.remove(out_path)
    returncode, log = run_simulator(tst_path)
    if not os.path.exists(out_path):
        print("  ERROR: no .out file produced (exit %s)" % returncode)
        print("  " + log.strip().replace("\n", "\n  "))
        return False, 0, 0, 0

    rows = parse_out(out_path, len(gen.ALL_KEYS))
    # Only the output pins are compared; the input columns come first.
    expected_keys = gen.OUTPUT_KEYS
    first_out_index = len(gen.INPUT_KEYS)
    if len(rows) != len(steps):
        print("  ERROR: expected %d output rows, got %d"
              % (len(steps), len(rows)))
        print("  " + log.strip().replace("\n", "\n  "))
        return False, 0, 0, 0

    model = StockFlowRef()
    probe_rows = 0
    passed = 0
    failures = []
    for index, ((input_pins, clocked), cells) in enumerate(zip(steps, rows)):
        if clocked:
            model.clock(input_pins)
        expected = model.probe(input_pins)
        if input_pins["probe"]:
            probe_rows += 1
        actual = {key: int(cells[first_out_index + offset], 2)
                  for offset, key in enumerate(expected_keys)}
        if actual == expected:
            passed += 1
        elif len(failures) < 5:
            failures.append((index, input_pins, clocked, expected, actual))

    if failures:
        for index, input_pins, clocked, expected, actual in failures:
            print("  FAIL at row %d (clocked=%s)" % (index, clocked))
            print("    inputs  : %s" % (input_pins,))
            print("    expected: %s" % (expected,))
            print("    actual  : %s" % (actual,))
            print("    fields  : %s" % {
                key: (expected[key], actual[key])
                for key in expected_keys if expected[key] != actual[key]
            })
    return not failures, passed, len(steps), probe_rows


def main(argv):
    copied = prepare_run_dir()
    print("Hardware Simulator test run for StockFlow.hdl")
    print("chips copied to scratch folder: %d" % copied)

    cases = gen.all_cases()
    if argv:
        wanted = set(argv)
        cases = [case for case in cases if case[0] in wanted]
        missing = wanted - {case[0] for case in cases}
        if missing:
            print("unknown case(s): %s" % ", ".join(sorted(missing)))
            return 2

    total_rows = total_probes = total_passed = 0
    all_ok = True
    for name, steps in cases:
        ok, passed, rows, probes = run_case(name, steps)
        total_rows += rows
        total_probes += probes
        total_passed += passed
        all_ok = all_ok and ok
        print("  %-16s rows=%-5d probes=%-5d passed=%-5d %s"
              % (name, rows, probes, passed, "OK" if ok else "FAILED"))

    print("-" * 72)
    print("TOTAL rows=%d probes=%d passed=%d %s"
          % (total_rows, total_probes, total_passed,
             "ALL PASS" if all_ok else "FAILURES PRESENT"))
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
