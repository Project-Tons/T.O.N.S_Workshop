# Security Policy

T.O.N.S Asset Retriever is a network client that writes files to disk, so bugs in it can
have real consequences: a malicious link should never be able to write outside the chosen
folder or reach a service on your machine. This document explains how to report a problem
privately and what is considered in scope.

## Supported versions

| Version | Supported | Notes |
| :--- | :--- | :--- |
| **3.x** | ✅ Yes | Current release line. Security fixes land here. |
| 2.x | ❌ No | Superseded by 3.0.0. Please upgrade before reporting. |
| 1.x | ❌ No | Superseded. Please upgrade before reporting. |

Always reproduce on the [latest release](https://github.com/Project-Tons/T.O.N.S_Workshop/releases/latest)
before reporting.

## Reporting a vulnerability

**Please do not open a public issue for a security problem.**

1. Open the **Security** tab of this repository.
2. Choose **Report a vulnerability** (GitHub private vulnerability reporting).
3. Include: affected version, Windows build, reproduction steps, the kind of link
   involved (a generic description, not private content), and the impact you believe it has.

If private reporting is unavailable, open a normal issue that contains **no technical
details** and ask a maintainer for a private channel.

### What to expect

- **Acknowledgement** within 7 days.
- An assessment and a remediation plan within 30 days.
- Credit in the release notes when a fix ships, unless you ask to stay anonymous.

This is a free, volunteer-maintained project: these are targets, not a contractual SLA.

## Scope

In scope:

- **Path handling**: a file name or URL derived from a remote server that escapes the
  chosen destination folder, overwrites arbitrary files, or uses reserved device names.
- **URL handling**: redirects, `file://`, UNC paths or loopback/private addresses that the
  app can be tricked into requesting on an attacker's behalf.
- **Transport security**: accepted invalid TLS certificates, silently downgraded HTTPS, or
  a checksum/hash verification that can be bypassed.
- **Unsafe extraction**: archive or temporary-file handling that writes outside the target
  directory (zip-slip style).
- **Update integrity**: a download or update path that can be substituted.
- **Command injection** through a URL, file name, or Store item.
- Downloading content from a host the user did not request.

Out of scope:

- The legality, availability, or terms of service of third-party content you choose to
  download. See the *Responsible use* section of the README.
- Issues requiring an attacker to already have administrator or physical access.
- Crashes without a security impact (use the bug report template instead).
- The SmartScreen warning caused by the binaries not being Authenticode-signed yet.

## Known limitations

- **Binaries are not Authenticode-signed yet**, so Windows SmartScreen warns on first run.
  Verify each download against the `SHA256SUMS.txt` asset attached to the release, or the
  checksum printed in the release notes.

## Verifying a release

```powershell
Get-FileHash .\T.O.N.S_Workshop.rar -Algorithm SHA256
```

Compare the result with `SHA256SUMS.txt` on the release page. If it does not match, delete
the file and do not run it, then report the mismatch through the private channel above.
