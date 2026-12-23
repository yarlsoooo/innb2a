# PCW/_tests/run_tests.ps1
# ---------------------------------------------------------------------------
# Black-box test runner for the COMP1038 PCW coursework program.
#
# It compiles the candidate source with the required MinGW gcc command line:
#     & "D:\mingw64\bin\gcc.exe" -std=c99 -Wall -Wextra -o PCW\_tests\build\2.exe PCW\2.c
# then, for every case directory under PCW\_tests\cases\<NN>_<name>\, runs the
# executable with stdin redirected from input.txt and compares:
#   * stdout byte-exactly (after CRLF -> LF normalisation, because the Windows
#     CRT translates '\n' to '\r\n' when stdout is a file),
#   * the process exit code against expected_exit.txt,
#   * that stderr is completely empty (R07).
#
# Usage (default = PCW/2.c):
#     pwsh -File PCW\_tests\run_tests.ps1
#     pwsh -File PCW\_tests\run_tests.ps1 -Source PCW\cw1_copy.c -Exe PCW\_tests\build\cw1.exe
#     pwsh -File PCW\_tests\run_tests.ps1 -NoBuild -Exe PCW\_tests\build\2.exe
#     pwsh -File PCW\_tests\run_tests.ps1 -CaseFilter '10_*'
#
# Exit status: 0 = every case passed, 1 = at least one failure (or, for the
# default strict mode, any gcc -Wall -Wextra warning).
# ---------------------------------------------------------------------------
[CmdletBinding()]
param(
    [string]$Source = '',
    [string]$Exe = '',
    [string]$Gcc = 'D:\mingw64\bin\gcc.exe',
    [switch]$NoBuild,
    [switch]$IgnoreWarnings,
    [string]$CaseFilter = '*'
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$TestsDir = $PSScriptRoot
$PcwDir   = Split-Path -Parent $TestsDir
$CasesDir = Join-Path $TestsDir 'cases'
$BuildDir = Join-Path $TestsDir 'build'

if (-not (Test-Path -LiteralPath $CasesDir)) {
    throw "Missing cases directory: $CasesDir  (run: python gen_cases.py)"
}
if (-not (Test-Path -LiteralPath $BuildDir)) {
    New-Item -ItemType Directory -Path $BuildDir | Out-Null
}

# --------------------------------------------------------------- resolve ----
if ([string]::IsNullOrWhiteSpace($Source)) {
    $Source = Join-Path $PcwDir '2.c'
}
elseif (-not [System.IO.Path]::IsPathRooted($Source)) {
    $Source = Join-Path $PcwDir $Source
}
if (-not (Test-Path -LiteralPath $Source)) {
    throw "Source file not found: $Source"
}

if ([string]::IsNullOrWhiteSpace($Exe)) {
    $exeName = [System.IO.Path]::GetFileNameWithoutExtension($Source) + '.exe'
    $Exe = Join-Path $BuildDir $exeName
}
elseif (-not [System.IO.Path]::IsPathRooted($Exe)) {
    $Exe = Join-Path $PcwDir $Exe
}

# --------------------------------------------------------------- compile ----
$warnings = @()
if ($NoBuild) {
    Write-Host "build : skipped (-NoBuild)"
    if (-not (Test-Path -LiteralPath $Exe)) {
        throw "Executable not found: $Exe"
    }
}
else {
    $gccArgs = @('-std=c99', '-Wall', '-Wextra', '-o', $Exe, $Source)
    Write-Host ("build : & `"" + $Gcc + "`" " + ($gccArgs -join ' '))
    $gccOutput = @(& $Gcc @gccArgs 2>&1 | ForEach-Object { "$_" })
    $gccExit = $LASTEXITCODE
    foreach ($line in $gccOutput) { Write-Host ("gcc   : " + $line) }
    if ($gccExit -ne 0) {
        Write-Host ''
        Write-Host ("COMPILE FAILED (gcc exit " + $gccExit + ")")
        exit 1
    }
    $warnings = @($gccOutput | Where-Object { $_ -match 'warning:' })
    $warnPath = Join-Path $BuildDir 'compile_warnings.txt'
    [System.IO.File]::WriteAllLines($warnPath, [string[]]$warnings)
    Write-Host ("build : ok, " + $warnings.Count + " warning(s)")
}

# --------------------------------------------------------------- helpers ----
function Read-Normalized([string]$Path) {
    if (-not (Test-Path -LiteralPath $Path)) { return '' }
    $bytes  = [System.IO.File]::ReadAllBytes($Path)
    $latin1 = [System.Text.Encoding]::GetEncoding(28591)
    $text   = $latin1.GetString($bytes)
    $text   = $text.Replace("`r`n", "`n")
    $text   = $text.Replace("`r", "`n")
    return $text
}

function Get-LineAt([string]$Text, [int]$Position) {
    if ($Text.Length -eq 0) { return '' }
    $pos = $Position
    if ($pos -ge $Text.Length) { $pos = $Text.Length - 1 }
    if ($pos -lt 0) { return '' }
    $start = $Text.LastIndexOf("`n", $pos)
    $end   = $Text.IndexOf("`n", $pos)
    if ($end -lt 0) { $end = $Text.Length }
    $startPos = $start + 1
    return $Text.Substring($startPos, $end - $startPos)
}

function Get-LineNumber([string]$Text, [int]$Position) {
    $line  = 1
    $limit = [Math]::Min($Position, $Text.Length)
    for ($i = 0; $i -lt $limit; $i++) {
        if ($Text[$i] -eq "`n") { $line++ }
    }
    return $line
}

function Find-FirstDiff([string]$Expected, [string]$Actual) {
    $max = [Math]::Min($Expected.Length, $Actual.Length)
    for ($i = 0; $i -lt $max; $i++) {
        if ($Expected[$i] -ne $Actual[$i]) { return $i }
    }
    if ($Expected.Length -ne $Actual.Length) { return $max }
    return -1
}

# ----------------------------------------------------------------- cases ----
$caseDirs = @(Get-ChildItem -LiteralPath $CasesDir -Directory |
              Sort-Object Name |
              Where-Object { $_.Name -like $CaseFilter })
if ($caseDirs.Count -eq 0) {
    throw "No case directories match filter '$CaseFilter' in $CasesDir"
}

$actualOut = Join-Path $BuildDir '_actual_stdout.tmp'
$actualErr = Join-Path $BuildDir '_actual_stderr.tmp'

$pass     = 0
$fail     = 0
$failures = @()

foreach ($caseDir in $caseDirs) {
    $name        = $caseDir.Name
    $inputPath   = Join-Path $caseDir.FullName 'input.txt'
    $expectedTxt = Join-Path $caseDir.FullName 'expected.txt'
    $expectedEx  = Join-Path $caseDir.FullName 'expected_exit.txt'
    foreach ($needed in @($inputPath, $expectedTxt, $expectedEx)) {
        if (-not (Test-Path -LiteralPath $needed)) {
            throw "Case '$name' is missing file: $needed"
        }
    }
    $expectedExit = [int]((Get-Content -LiteralPath $expectedEx -Raw).Trim())

    Remove-Item -LiteralPath $actualOut -Force -ErrorAction SilentlyContinue
    Remove-Item -LiteralPath $actualErr -Force -ErrorAction SilentlyContinue

    # cmd.exe redirection is used instead of Start-Process because
    # Start-Process -PassThru does not expose the child exit code reliably in
    # Windows PowerShell 5.1 here, and cmd "<" redirection preserves stdin
    # bytes exactly (no PowerShell pipeline re-encoding).
    $cmdLine = '"' + $Exe + '" < "' + $inputPath + '" > "' + $actualOut +
               '" 2> "' + $actualErr + '"'
    & $env:ComSpec /s /c $cmdLine | Out-Null
    $actualExit = $LASTEXITCODE

    $expected = Read-Normalized $expectedTxt
    $actual   = Read-Normalized $actualOut
    $stderr   = Read-Normalized $actualErr

    $problems = @()

    if ($actualExit -ne $expectedExit) {
        $problems += ("exit code: expected " + $expectedExit + ", got " + $actualExit)
    }
    if ($stderr.Length -ne 0) {
        $shortErr = $stderr
        if ($shortErr.Length -gt 300) { $shortErr = $shortErr.Substring(0, 300) + '...' }
        $problems += ('stderr must be empty but contains: "' + $shortErr.Replace("`n", '\n') + '"')
    }

    $diff = Find-FirstDiff $expected $actual
    if ($diff -ge 0) {
        $expLine = Get-LineAt $expected $diff
        $actLine = Get-LineAt $actual $diff
        $lineNo  = Get-LineNumber $expected $diff
        $problems += ("stdout differs at line " + $lineNo + " (expected " + $expected.Length + " bytes, got " + $actual.Length + " bytes):")
        $problems += ('  expected: "' + $expLine.Replace("`t", '<TAB>') + '"')
        $problems += ('  actual  : "' + $actLine.Replace("`t", '<TAB>') + '"')
        if ($expLine -eq $actLine) {
            $problems += '  (visible line matches; the difference is at a line/EOF boundary or in a later byte)'
        }
    }

    if ($problems.Count -eq 0) {
        $pass++
        Write-Host ("PASS " + $name)
    }
    else {
        $fail++
        $failures += $name
        Write-Host ("FAIL " + $name)
        foreach ($p in $problems) { Write-Host ("     " + $p) }
    }
}

# --------------------------------------------------------------- summary ----
Write-Host ''
Write-Host ("PASS {0}/{1}" -f $pass, ($pass + $fail))
if ($failures.Count -gt 0) {
    Write-Host ("failed: " + ($failures -join ', '))
}
if ($NoBuild) {
    Write-Host 'gcc warnings (-Wall -Wextra): n/a (-NoBuild)'
}
elseif ($IgnoreWarnings) {
    Write-Host ("gcc warnings (-Wall -Wextra): " + $warnings.Count + " (ignored)")
}
else {
    Write-Host ("gcc warnings (-Wall -Wextra): " + $warnings.Count + " (must be 0)")
}

$result = 0
if ($fail -gt 0) { $result = 1 }
if (-not $NoBuild -and -not $IgnoreWarnings -and $warnings.Count -gt 0) { $result = 1 }
exit $result
