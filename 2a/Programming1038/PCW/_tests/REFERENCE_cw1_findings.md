# Reference check against PCW/cw1.c

`PCW/cw1.c` is the previous reference implementation.  It was treated as a
**sanity check only, never as the oracle**.  The spec (`PCW/1.docx` /
`PCW/_1docx_raw.txt`, R01–R16) is the authority for every `expected.txt`.

## Method

1. Copied (never edited) the original:
   `PCW/cw1.c` → `PCW/_tests/build/cw1.c`.
   Both files hash SHA256
   `1065C5343D5832CF213F799152DED108A0D60F1EE4BBBCE9F133454CAA63C44D`.
2. Compiled the copy with the same flags used for the target:
   `& "D:\mingw64\bin\gcc.exe" -std=c99 -Wall -Wextra -o build\cw1.exe build\cw1.c`
   → exit 0, **0 warnings**.
3. Ran all 42 spec-derived cases against it
   (`build/run_cw1.log`):

```
PASS 42/42
gcc warnings (-Wall -Wextra): 0 (must be 0)
```

Exit codes, stdout bytes and empty stderr matched on every case.

## Deviations found in cw1.c

**None.**  No case exposed a cw1.c deviation from R01–R16.  Within the tested
space cw1.c and the spec agree, which makes cw1.c a useful corroboration that
the expectations are not systematically wrong.

## One expectation correction made while validating (my bug, not cw1.c's)

The first draft of `31_multiple_reports` expected the initial report plus one
report, i.e. two reports for input `... R R Q`.  cw1.c printed the initial
report followed by one report per `R`, i.e. **three** reports (189 LF bytes,
and the runner's first-diff showed the extra `ID Minutes Charge` where
`Goodbye.` was expected).  Re-reading R04/R06/R13 confirms cw1.c is right: the
initial report is printed after the initial records, and every `R` command
prints a report.  The expected file was corrected to three reports and the
case now passes against both implementations.

This is exactly the kind of error the cw1.c cross-check was intended to catch;
it does not indicate any cw1.c deviation.

## Notes on interpretation confirmed against cw1.c

* `14_invalid_command_eof` (lone `Z` then EOF): cw1.c treats the following EOF
  as R16 "waiting for the next command" → `Invalid command.` then
  `Input error.`, exit 1, matching the suite's strict-R16 expectation.
* Lowercase commands take no arguments (R15); both implementations leave the
  following token for the next command.  The suite does not test invalid
  commands followed by extra arguments, because the spec excludes them.
* The 20-record capacity, duplicate-before-capacity ordering on `A`, and
  delete-then-re-add-at-end ordering agree with the hand-derived expectations.

## Caveat

Agreement between cw1.c and the final target is supporting evidence only.
Neither implementation is the oracle: on any disagreement the spec text
decides, and any such case is marked in the results rather than forced.
