# Final test results — PCW/2.c

**Verdict: PASS 42/42 cases, exit code 0, `gcc -std=c99 -Wall -Wextra`
warnings: 0.**  No output differences and no exit-code differences; the source
file was not modified by this test run.

## Target under test

| Item | Value |
|---|---|
| File | `PCW/2.c` (revised version) |
| Lines | 320 |
| Bytes | 7568 |
| SHA256 (before run) | `26CCE624B607B3A961CE51CD074E76705D334DBC6B7109F41BB7CA62A69AFCFB` |
| SHA256 (after run) | `26CCE624B607B3A961CE51CD074E76705D334DBC6B7109F41BB7CA62A69AFCFB` (unchanged) |
| Compiler | `gcc.exe (x86_64-win32-seh-rev0, Built by MinGW-W64 project) 8.1.0` |
| Suite | 42 hand-derived cases, spec rules R01–R16 |

### Revision history

| Revision | Lines | SHA256 | Suite result | gcc warnings |
|---|---|---|---|---|
| earlier | 323 | `ED1E2F0A7FA387FC4DFF9F1465DC976511DF54CA39AEE8A3482CB3F2A5633D51` | PASS 42/42 | 0 |
| **current** | **320** | **`26CCE624B607B3A961CE51CD074E76705D334DBC6B7109F41BB7CA62A69AFCFB`** | **PASS 42/42** | **0** |

The only change in the current revision is `read_command()`: it now reads one
whitespace-delimited word with `scanf("%s", word)` and uses `word[0]`, instead
of `getchar()` with manual space/tab/newline skipping.  For spec-legal input
(commands are single letters separated by spaces/tabs/newlines, R02/R08) this
is equivalent.  EOF at command-read time still yields `scanf` returning `EOF`,
so `Input error.` is printed and `main()` returns 1 exactly as R16 requires;
the EOF cases (08, 09, 10, 11, 14, 24, 25, 33–35, 37) all still pass.
Off-spec tokens (multi-character command words, non-letter tokens in command
position, extra command values) are not part of the guaranteed input and are
not exercised by the suite or the differential generator; their behaviour is
unspecified by the spec.


Compile command (exactly as required by the task, executed by the runner):

```
& "D:\mingw64\bin\gcc.exe" -std=c99 -Wall -Wextra -o PCW\_tests\build\2.exe PCW\2.c
```

Compile result: exit code 0.  Warning evidence:

| Evidence file | Size |
|---|---|
| `build/compile_warnings.txt` | 0 bytes |
| `build/gcc_2c_stdout.txt` (direct re-run) | 0 bytes |
| `build/gcc_2c_stderr.txt` (direct re-run) | 0 bytes |

## Suite result

```
PASS 42/42
gcc warnings (-Wall -Wextra): 0 (must be 0)
```

Runner exit code 0; full log at `build/run_2c.log` (versioned copy:
`build/run_2c_26CCE624.log`).  Stderr was asserted empty
for every case (R07) and every actual exit code equalled `expected_exit.txt`.
Because there were no failures, there are no diffs to report.

## Per-case results

| # | Case | Expected exit | Covers (main rules) | Result |
|---|---|---|---|---|
| 01 | example1 | 0 | R04/R05/R06/R09–R14 spec example 1: initial report, F/U/D/A, final report | PASS |
| 02 | example2 | 0 | spec example 2: n=0 empty report, F not found, Q | PASS |
| 03 | count_negative | 1 | spec example 3: n=-1 → `Invalid count.`, no report, exit 1 | PASS |
| 04 | count_21 | 1 | R03/R04 n=21 out of range, later input ignored | PASS |
| 05 | initial_invalid_id | 1 | R04 ID range → only `Invalid ID.`, no report, exit 1 | PASS |
| 06 | initial_invalid_duration | 1 | R04 duration range → only `Invalid duration.`, no report, exit 1 | PASS |
| 07 | initial_duplicate_id | 1 | R04 duplicate among initial records → only `Duplicate ID.`, exit 1 | PASS |
| 08 | eof_count | 1 | R16 EOF while reading n (empty input) → `Input error.`, exit 1 | PASS |
| 09 | eof_command | 1 | R16 EOF after initial report while waiting for a command | PASS |
| 10 | eof_mid_update | 1 | R16 spec example: `U 99` then EOF → `Input error.` **before** ID check | PASS |
| 11 | eof_mid_find | 1 | R16 EOF while reading the F value | PASS |
| 12 | lowercase_commands | 0 | R15 f/u/a/d/r/q all `Invalid command.`, q does not quit, records unchanged | PASS |
| 13 | other_letter_then_q | 0 | R15 `Invalid command.` then a following valid command still works | PASS |
| 14 | invalid_command_eof | 1 | R15 `Invalid command.` then R16 EOF while waiting for next command | PASS |
| 15 | capacity_and_checks | 0 | R11 capacity (20 stored), duplicate-before-capacity order, delete frees a slot | PASS |
| 16 | delete_readd_end | 0 | R12/R06 delete then re-add same ID goes to the end | PASS |
| 17 | update_same_duration | 0 | R10 identical duration still `Updated:`, position kept | PASS |
| 18 | separators | 0 | R02 leading whitespace, tabs, multiple/blank-line separators | PASS |
| 19 | signs_zeros | 0 | R02 `+` signs and leading zeros (`+0002`, `+04102`, `003001`) | PASS |
| 20 | no_trailing_newline | 0 | R02 final `Q` with no trailing newline at EOF | PASS |
| 21 | charge_boundaries | 0 | R05 30/31/60/61/210/211/600 → 1.50/3.00/3.00/4.50/10.50/12.00/12.00, total 46.50 | PASS |
| 22 | total_240 | 0 | R05/R07 20×600 → total formatted exactly `240.00` | PASS |
| 23 | ignore_after_q | 0 | R14 remaining input after Q ignored, exit 0 | PASS |
| 24 | eof_mid_add | 1 | R16 EOF while reading A's second value | PASS |
| 25 | eof_mid_delete | 1 | R16 EOF while reading D's value | PASS |
| 26 | check_order_update | 0 | R10 ID→duration→existence order; failed checks leave records unchanged, continue | PASS |
| 27 | check_order_add | 0 | R11 ID→duration→duplicate→capacity order; `-5` duration rejected | PASS |
| 28 | find_cases | 0 | R09 `Invalid ID.` / `Not found.` / `Found:` | PASS |
| 29 | delete_cases | 0 | R12 `Invalid ID.` / `Not found.` / `Deleted:`; empty report after last delete | PASS |
| 30 | boundary_values | 0 | R03 valid boundaries ID 1000/9999, minutes 1/600 | PASS |
| 31 | multiple_reports | 0 | R06/R13 report printing does not alter records (initial report + 2×R = 3 reports) | PASS |
| 32 | initial_error_partial | 1 | R04 duplicate after valid initial pairs → no report at all, exit 1 | PASS |
| 33 | eof_initial_id | 1 | R16 EOF while reading an initial ID | PASS |
| 34 | eof_initial_minutes | 1 | R16 EOF while reading an initial duration | PASS |
| 35 | n0_eof | 1 | R16 n=0 report printed, then EOF while waiting for a command | PASS |
| 36 | update_not_found | 0 | R10 valid absent ID → `Not found.`, records unchanged | PASS |
| 37 | eof_preserves_output | 1 | R16 earlier output preserved when EOF comes later | PASS |
| 38 | initial_check_order | 1 | R04 ID error wins over duration error | PASS |
| 39 | id_upper_bound | 0 | R09/R11 ID 10000 invalid → `Invalid ID.` | PASS |
| 40 | initial_second_invalid_duration | 1 | R04 601-minute initial duration → `Invalid duration.`, exit 1 | PASS |
| 41 | trailing_separators | 0 | R02 trailing spaces/tabs/newlines, Q with trailing whitespace | PASS |
| 42 | all_one_line | 0 | R02 whole input on one line, commands/records not line-bound, no final newline | PASS |

## Additional verification

* **Reference cross-check**: the same 42 cases pass against a copy of
  `PCW/cw1.c` (42/42, 0 warnings) — see `REFERENCE_cw1_findings.md` and
  `build/run_cw1.log`.  No cw1.c deviations were found.
* **Random differential sweep**: `python fuzz_compare.py 500` compares the
  final `2.exe` against `cw1.exe` on 500 randomly generated **spec-legal**
  inputs (mixed separators, invalid values/commands, random EOF at token
  boundaries; command positions contain only single letters and no command is
  given extra values): **0 divergences, 0 stderr bytes**
  (`build/fuzz_2c_26CCE624.log`).  Off-spec inputs — e.g. a digit token where a
  command letter is required — were deliberately excluded: the spec defines no
  behaviour for them, and the old getchar-per-character reader and the new
  word reader may legitimately differ there without any spec violation.

## Ambiguity judgement

No case was left ambiguous; each expectation follows a literal R01–R16 reading.
The closest interpretation is case 14 (lone invalid command then EOF): the
suite applies R16 strictly — `Invalid command.` then `Input error.`, exit 1 —
and both implementations agree.  Inputs the spec excludes from testing were not
used (non-standard number formats, other separator characters, punctuation or
`F1234`-style commands, commands with extra values, integers split mid-token).
Windows CRLF is normalised to LF on both sides by the runner because the CRT
translates `\n` on redirected output; a missing final newline is still detected
because every `expected.txt` ends with `\n`.

## Reproduce

```powershell
powershell -ExecutionPolicy Bypass -File PCW\_tests\run_tests.ps1
python PCW\_tests\fuzz_compare.py 500
```
