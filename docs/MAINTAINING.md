# Maintaining this repository

Notes for whoever ships the next release. Everything here is a checklist, not theory.

## Layout

| Path | What it is |
| :--- | :--- |
| `README.md` | The public landing page. Every claim here must be true of the current release. |
| `CHANGELOG.md` | Keep a Changelog format. Add a bullet under `[Unreleased]` as you go. |
| `assets/*.svg` | Rendered on the README page. Local files, safe to keep forever. |
| `docs/MAINTAINING.md` | This file. |
| `scripts/New-Checksums.ps1` | Generates and verifies `SHA256SUMS.txt`. |
| `.github/workflows/docs-check.yml` | Fails a pull request when a doc link or heading is broken. |
| `.github/workflows/release-checksums.yml` | Attaches `SHA256SUMS.txt` when a release is published or edited. |
| `.github/workflows/backfill-checksums.yml` | Manual run: adds or refreshes the checksum asset on every existing release. |

## Releasing

1. Update `CHANGELOG.md`: move `[Unreleased]` items into a new `## [x.y.z] — YYYY-MM-DD`
   section and add the compare links at the bottom.
2. Check that `README.md` still describes the shipping version — version numbers, file
   names, and the feature list. A README that names a file the release does not contain is
   the most common defect in this repository's history.
3. Build, then compute the hash locally:

   ```powershell
   pwsh -File scripts/New-Checksums.ps1 -Path .\dist
   ```

4. Create the release and upload the asset. The workflow attaches `SHA256SUMS.txt`
   automatically; if it does not, run **Actions → Backfill release checksums**.

### Never replace a published asset

Replacing (deleting and re-uploading) an asset resets its download counter, and the counter
is the only usage signal this project has. If a build is wrong, publish a patch release and
leave the old one in place. Delete a release only if it is actively harmful.

### Release note checklist

- Title is the version, not a copy of the previous release's title.
- The file name in the instructions exists in the asset list, spelled identically.
- The checksum in the body matches the attached `SHA256SUMS.txt`.
- "Extract" vs "install" matches the actual packaging.
- If assets were re-uploaded, re-run the backfill workflow so the hashes still match.

## Screenshots

The README and the release notes currently hotlink images from imgur. Two consequences:

- The links work today, but they are third-party:
  **signed** URLs (`?ex=…&is=…&hm=…`) expire within days/weeks, so those must never be
  committed. Plain `https://i.imgur.com/<id>.png` is the only acceptable form, and even
  that can disappear if the image is deleted.
- The durable fix is to commit the files under `assets/screenshots/NN.jpg` and reference
  them relatively. Do this at the next release.

## Checksums

`scripts/New-Checksums.ps1` writes GNU `sha256sum` format — lowercase hex, two spaces,
ASCII, no BOM — so it works with `sha256sum -c` on Linux, macOS and WSL:

```powershell
pwsh -File scripts/New-Checksums.ps1 -Path .\dist          # write SHA256SUMS.txt
pwsh -File scripts/New-Checksums.ps1 -Path .\dist -Verify   # verify against it
```

## Issues, labels and security

- Triage: label by type (`bug`, `enhancement`, `documentation`), close duplicates with a
  pointer, and do not leave an issue without a label.
- Non-security bugs go through the bug form. Anything touching TLS, file writes, URL
  handling or updates goes through **Security → Report a vulnerability**.
- Private vulnerability reporting must stay enabled in *Settings → Code security*.

## Docs check

```bash
python3 .github/scripts/docs_check.py
```

Runs on every push and pull request. Fix the report instead of disabling the workflow.

## Topics and description

Set the repository description and topics once, and keep them specific:
`media-downloader`, `video-downloader`, `download-manager`, `bulk-download`,
`url-downloader`, `asset-retriever`, `steam-workshop`, `fluent`, `wpf`, `csharp`, `dotnet`,
`windows-11`, `open-source`, `desktop-app`.
