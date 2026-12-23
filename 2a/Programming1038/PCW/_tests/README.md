# COMP1038 PCW — independent spec-derived test suite

Black-box test suite for the coursework program described by `PCW/1.docx`
(plain-text extract: `PCW/_1docx_raw.txt`).  The suite is **independent of any
implementation**: every expected stdout line was derived by hand from rules
R01–R16 of the spec and is stored in `cases/<NN>_<name>/expected.txt`.
`PCW/cw1.c` is used only afterwards as a corroborating sanity check (see
`REFERENCE_cw1_findings.md`); the spec is the authority.

## Layout

```
PCW/_tests/
  gen_cases.py                 # regenerates cases/ (all expectations are in it)
  run_tests.ps1                # compiles + runs every case, PASS/FAIL summary
  fuzz_compare.py              # supplementary random differential check 2.c vs cw1.c
  cases/<NN>_<name>/
      input.txt                # bytes fed to stdin (no trailing CR; LF files)
      expected.txt             # exact required stdout, every line ends "\n"
      expected_exit.txt        # required main() return value: 0 or 1
  build/                       # gcc output, logs, warnings evidence (generated)
  README.md
  REFERENCE_cw1_findings.md
  RESULTS.md
```

Each case is one directory; the runner sorts them by name, so numbering keeps
a stable, readable order.  `expected.txt` always ends with a final `\n` after
the last printed line (R07).  Normally the program is only run where its output
would end with `Goodbye.` or `Input error.`/an error line, never hanging.

## Commands

```powershell
# regenerate the case files (only needed if gen_cases.py changes)
python PCW\_tests\gen_cases.py

# compile PCW/2.c with the required command line and run all 42 cases
powershell -ExecutionPolicy Bypass -File PCW\_tests\run_tests.ps1

# run the same suite against another binary (e.g. the cw1 reference copy)
powershell -ExecutionPolicy Bypass -File PCW\_tests\run_tests.ps1 `
    -Source PCW\_tests\build\cw1.c -Exe PCW\_tests\build\cw1.exe

# single case / subset
powershell -ExecutionPolicy Bypass -File PCW\_tests\run_tests.ps1 -CaseFilter '10_*'

# supplementary random differential check (after both exes are built)
python PCW\_tests\fuzz_compare.py 500
```

The runner compiles exactly:

```
& "D:\mingw64\bin\gcc.exe" -std=c99 -Wall -Wextra -o PCW\_tests\build\2.exe PCW\2.c
```

For each case it redirects stdin from `input.txt` through `cmd.exe` (`<`), so
the child sees the input bytes unchanged (no PowerShell pipeline re-encoding),
captures stdout/stderr and the process exit code, then compares:

* stdout after **CRLF→LF normalisation on both sides only** (the Windows CRT
  writes CRLF for `\n` when stdout is a file, so this is required for a fair
  comparison; no other normalisation — a missing final newline, extra space or
  different case all fail);
* exit code against `expected_exit.txt`;
* stderr must be completely empty (R07).

Failures print the first differing line as `expected: "..."` / `actual: "..."`;
the summary is `PASS x/y`.  The runner also fails if `gcc -Wall -Wextra` emits
any warning (`build/compile_warnings.txt` records them).

## Coverage map (R01–R16)

| Rule | Cases |
|---|---|
| R01 program, stdin→stdout only | all |
| R02 whitespace separators, multiple/leading/trailing separators, one-line input, final item without newline | 18, 19, 20, 41, 42 |
| R03/R04 n range, ID range, duration range, duplicate IDs, first error only, no report, n=0 empty report | 01, 02, 03, 04, 05, 06, 07, 32, 38, 40 |
| R05 charge blocks, 150-cent blocks, 1200-cent cap, 30/31/60/61/210/211/600 boundaries | 21, 22, 30 |
| R06 report layout, stored order, update keeps position, add at end, delete keeps order, empty report | 01, 16, 17, 29, 31, 35 |
| R07 exact wording/case/punctuation/single space, two decimals, no stderr, no blank lines | every case; formatting emphasised in 02, 09, 21, 22, 35 |
| R08 commands, read all values before checking, one error per command, continue afterwards | 26, 27, 28, 29, 36, 39 |
| R09 F: ID check, Not found, Found | 28, 36 |
| R10 U: ID check, duration check, Not found, Updated, same-duration success, position kept | 17, 26, 36 |
| R11 A: ID check, duration check, Duplicate ID, Capacity reached, Added | 15, 27 |
| R12 D: ID check, Not found, Deleted, free slot / re-add at end | 15, 16, 29 |
| R13 R report, no report from F/U/A/D | 31 and every multi-command case |
| R14 Q: Goodbye, return 0, ignore remaining input | 23, 20, 01 |
| R15 other letters: Invalid command., lowercase does not act, q does not quit, records unchanged | 12, 13, 14 |
| R16 missing input: EOF while waiting for n / a value / next command, output kept, exit 1 | 08, 09, 10, 11, 14, 24, 25, 33, 34, 35, 37 |

## Interpretation notes / ambiguity judgements

* **No case in this suite was left "ambiguous"** — each expectation follows a
  literal reading of R01–R16.  The closest calls are documented here so a
  reader can audit them:
  * `14_invalid_command_eof`: a lone `Z` followed by EOF.  R15 prints
    `Invalid command.`, then the program waits for the next command; R16 says
    that EOF while waiting for the next command prints `Input error.` and
    returns 1.  The suite therefore expects both lines and exit 1.  This is the
    strict R16 reading (not a guess about intent).
  * Lowercase `f/u/a/d/r/q` are R15 invalid commands and take **no** arguments,
    so the lowercase case supplies no arguments after them (the spec says
    invalid commands with extra arguments are not tested).
  * Inputs the spec explicitly excludes are never used: other number formats,
    other separator characters, non-numeric values, `F1234`-style commands,
    punctuation as commands, command letters with extra parameters, integers
    split mid-token, and commands with extra values.
  * Windows CRLF: the runner normalises CRLF→LF on both sides because the CRT
    translates `\n` to `\r\n` on redirected output.  A missing/extra final
    newline is still detected because `expected.txt` ends with `\n`.
