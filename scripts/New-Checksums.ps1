#Requires -Version 5.1
<#
.SYNOPSIS
    Creates or verifies a SHA256SUMS.txt file for release assets in this repository.

.DESCRIPTION
    Generate mode hashes every file in a folder and writes the checksums in the same
    format GNU sha256sum uses ("<hash>  <name>"), so the result is compatible with
    `sha256sum -c` and with the verification steps in the README.

    Verify mode re-hashes the files and compares them with an existing checksum file,
    which is what an end user does after downloading a release.

    This script exists so publishing checksums never depends on GitHub Actions:
    run it on any Windows machine, then attach the resulting SHA256SUMS.txt to the
    release page.

.PARAMETER Path
    Folder that contains the release assets. Defaults to the current directory.

.PARAMETER OutputFile
    Name of the checksum file inside Path. Defaults to SHA256SUMS.txt.

.PARAMETER Verify
    Compare existing files against the checksum file instead of generating one.

.EXAMPLE
    .\scripts\New-Checksums.ps1 -Path .\dist

    Writes .\dist\SHA256SUMS.txt for every file in .\dist.

.EXAMPLE
    .\scripts\New-Checksums.ps1 -Path .\dist -Verify

    Checks the files in .\dist against .\dist\SHA256SUMS.txt and exits non-zero on
    any mismatch, missing file, or malformed line.
#>
[CmdletBinding(DefaultParameterSetName = 'Generate')]
param(
    [Parameter(Position = 0)]
    [string] $Path = '.',

    [Parameter(ParameterSetName = 'Generate')]
    [Parameter(ParameterSetName = 'Verify')]
    [string] $OutputFile = 'SHA256SUMS.txt',

    [Parameter(ParameterSetName = 'Verify', Mandatory)]
    [switch] $Verify
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

if (-not (Test-Path -LiteralPath $Path)) {
    throw "Path not found: $Path"
}

$root = (Resolve-Path -LiteralPath $Path).Path
$checksumPath = Join-Path $root $OutputFile

if ($Verify) {
    if (-not (Test-Path -LiteralPath $checksumPath)) {
        throw "Checksum file not found: $checksumPath"
    }

    $checked = 0
    $failures = 0

    foreach ($line in Get-Content -LiteralPath $checksumPath) {
        if ([string]::IsNullOrWhiteSpace($line)) { continue }

        # Accept "<hash>  <name>" and the binary-mode variant "<hash> *<name>".
        if ($line -notmatch '^(?<hash>[0-9a-fA-F]{64})\s+\*?(?<name>.+)$') {
            Write-Warning "Skipping malformed line: $line"
            $failures++
            continue
        }

        $expected = $matches['hash'].ToLowerInvariant()
        $name = $matches['name'].Trim()
        $file = Join-Path $root $name

        if (-not (Test-Path -LiteralPath $file)) {
            Write-Host ("MISSING   {0}" -f $name) -ForegroundColor Red
            $failures++
            continue
        }

        $actual = (Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash.ToLowerInvariant()
        $checked++

        if ($actual -eq $expected) {
            Write-Host ("OK        {0}" -f $name) -ForegroundColor Green
        }
        else {
            Write-Host ("MISMATCH  {0}" -f $name) -ForegroundColor Red
            Write-Host ("  expected {0}" -f $expected)
            Write-Host ("  actual   {0}" -f $actual)
            $failures++
        }
    }

    if ($failures -gt 0) {
        Write-Host ("{0} problem(s) found." -f $failures) -ForegroundColor Red
        exit 1
    }

    Write-Host ("All {0} file(s) match." -f $checked) -ForegroundColor Green
    exit 0
}

# --- Generate -------------------------------------------------------------
$files = @(
    Get-ChildItem -LiteralPath $root -File |
        Where-Object { $_.Name -ne $OutputFile } |
        Sort-Object -Property Name
)

if ($files.Count -eq 0) {
    throw "No files to hash in $root"
}

$lines = foreach ($file in $files) {
    $hash = (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
    '{0}  {1}' -f $hash, $file.Name
}

# ASCII keeps the file free of a BOM, which sha256sum on Linux rejects as malformed.
Set-Content -LiteralPath $checksumPath -Value $lines -Encoding Ascii

Write-Host ("Wrote {0} checksum line(s) to {1}" -f $files.Count, $checksumPath) -ForegroundColor Green
Write-Host ''
Write-Host 'Next steps:'
Write-Host '  1. Open the release page for this tag.'
Write-Host '  2. Attach the generated SHA256SUMS.txt file.'
Write-Host '  3. Paste the hash of the main asset into the release notes.'
