<div align="center">

<img src="./assets/logo.svg?v=3" width="130" alt="T.O.N.S Asset Retriever logo">

<h1 align="center">T.O.N.S Asset Retriever</h1>

<b>Media Retrieval Utility for Windows</b>
<br>
<i>An open-source download client that resolves links you already have and saves the media behind them.</i>

<br><br>

<a href="https://github.com/Project-Tons/T.O.N.S_Workshop/releases/latest"><img src="./assets/download.svg?v=3" width="260" alt="Download Latest Release"></a>

<br><br>

<img src="https://img.shields.io/badge/Platform-Windows_10_%7C_11-7c3aed?style=flat-square&logo=windows&logoColor=white" alt="Platform">
<img src="https://img.shields.io/badge/Architecture-x64-1f1b2e?style=flat-square" alt="Architecture">
<img src="https://img.shields.io/badge/License-Apache_2.0-c026d3?style=flat-square" alt="Apache License 2.0">
<img src="https://img.shields.io/github/v/release/Project-Tons/T.O.N.S_Workshop?style=flat-square&label=Latest&color=7c3aed" alt="Latest release">

<sub><a href="#highlights">Highlights</a> &nbsp;·&nbsp; <a href="#how-it-works">How it works</a> &nbsp;·&nbsp; <a href="#capabilities">Capabilities</a> &nbsp;·&nbsp; <a href="#requirements">Requirements</a> &nbsp;·&nbsp; <a href="#installation">Installation</a> &nbsp;·&nbsp; <a href="#verify-your-download">Verify Download</a> &nbsp;·&nbsp; <a href="#privacy">Privacy</a> &nbsp;·&nbsp; <a href="#responsible-use">Responsible Use</a> &nbsp;·&nbsp; <a href="#screenshots">Screenshots</a> &nbsp;·&nbsp; <a href="#troubleshooting">Troubleshooting</a> &nbsp;·&nbsp; <a href="#license">License</a></sub>

<br>

<sub><b>Free</b> &nbsp;·&nbsp; <b>No account</b> &nbsp;·&nbsp; <b>No telemetry</b> &nbsp;·&nbsp; <b>No install — extract and run</b> &nbsp;·&nbsp; <b>Apache-2.0</b></sub>

<br>

<sub>⭐ If this tool saves you time, <a href="https://github.com/Project-Tons/T.O.N.S_Workshop/stargazers">a star</a> helps other people find it.</sub>

<br><br>

<img src="./assets/hero.svg?v=3" width="100%" alt="T.O.N.S workshop app: Discover, Downloads queue and History">

</div>

<br>

> **Overview:** T.O.N.S Asset Retriever takes a URL you already have, resolves it, and downloads the media behind it into a local folder you choose. It is a download client, not a content catalogue: it never supplies links, and it does not host or republish anything.

## Highlights

Everything in the current 3.x line:

| | |
| :--- | :--- |
| **In-app Store** | Browse, search and preview items without leaving the app, and add them to the queue with one click. |
| **Smart queue** | New links added while a batch is running join the active queue and start automatically. |
| **Live progress** | Real transfer speed, downloaded MB, total size and a time estimate per item, instead of a static status. |
| **Pause and resume** | Pause one item or the whole batch, and clear idle jobs without interrupting active downloads. |
| **History and library** | A dedicated tab that keeps track of everything you have already retrieved. |
| **Fluent interface** | Windows 11 styling, micro-animations, glassmorphism overlays and gradient effects. |

## How it works

<div align="center">
<img src="./assets/pipeline.svg?v=3" width="100%" alt="URL → Resolve → Download → Library">
</div>

You supply the link; the app resolves it, streams the file to disk, and keeps a record of it
in the local library. Nothing is fetched unless you ask for it, and no file is re-encoded on
the way.

## Capabilities

<table>
<tr>
<td width="50%" valign="top"><img src="./assets/icon-link.svg?v=3" width="48" alt=""><br><b>URL Resolution</b><br><sub>Parses a link you provide, follows the redirects the server sends, and locates the media file behind it.</sub></td>
<td width="50%" valign="top"><img src="./assets/icon-extract.svg?v=3" width="48" alt=""><br><b>Direct Retrieval</b><br><sub>Writes the raw file to the destination you choose, with no re-encoding or repackaging.</sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="./assets/icon-ui.svg?v=3" width="48" alt=""><br><b>Focused Interface</b><br><sub>A small, fast interface built around input, queue state and output — nothing else.</sub></td>
<td width="50%" valign="top"><img src="./assets/icon-library.svg?v=3" width="48" alt=""><br><b>Local Library</b><br><sub>Keeps your retrieved files organised in an offline folder you control.</sub></td>
</tr>
</table>

## Requirements

| Specification | Requirement |
| :--- | :--- |
| **Operating System** | Windows 10 or Windows 11, 64-bit |
| **Architecture** | x64 |
| **Network** | An internet connection is required for anything to download. The app itself works with no connection |
| **Storage** | About 70 MB for the download (the extracted application is larger), plus room for whatever you retrieve |
| **Permissions** | A standard user; write access to the destination folder you pick |

## Installation

### Recommended: v3.0.0 (portable archive)

<div align="center">
<img src="./assets/steps.svg?v=3" width="100%" alt="Download → Extract → Launch → Retrieve">
</div>

1. Download **`T.O.N.S_Workshop.rar`** from the [latest release](https://github.com/Project-Tons/T.O.N.S_Workshop/releases/latest).
2. Verify the file — see [Verify your download](#verify-your-download).
3. Extract it to a folder you can write to, for example `C:\Users\<you>\Apps\TONS`.
4. Run the executable.

> **SmartScreen:** the binaries are not Authenticode-signed yet, so Windows shows *"Windows protected your PC"* on first run. Check the SHA-256 against the release page, and only continue with *More info → Run anyway* if it matches.

### Legacy releases

| Version | File | Status |
| :--- | :--- | :--- |
| v2.0.0 | `TONS_Asset_Retriever_Setup.exe` (installer) | Superseded — no fixes |
| v1.0.0 | `TONS_Asset_Retriever.rar` (portable) | Superseded — no fixes |

Both are kept for reference only. Use v3.0.0.

### Uninstalling

1. Quit the application.
2. Delete the folder you extracted it to (or use *Apps & features* if you installed v2.0.0).
3. Delete the files you downloaded, if you no longer need them — they are ordinary files in the folder you chose.

## Verify your download

Every release publishes the SHA-256 of its main asset in the release notes, and newer releases also attach a `SHA256SUMS.txt` file next to the download.

```powershell
# Windows, built in — no PowerShell module needed
certutil -hashfile .\T.O.N.S_Workshop.rar SHA256
```

```powershell
# Or with PowerShell
Get-FileHash .\T.O.N.S_Workshop.rar -Algorithm SHA256 | Format-List
```

```bash
# Linux, macOS or WSL, next to the download and SHA256SUMS.txt
sha256sum -c SHA256SUMS.txt
```

If the value does not match, delete the file and do not run it — then report it through [SECURITY.md](./SECURITY.md).

## Privacy

There is no account, no analytics, and no telemetry. The application contacts only the locations you ask it to: the links you paste, and the items you open in the Store. Retrieved files are written to the folder you choose and are not uploaded anywhere.

The full policy, including what the sites you download from can see, is in [PRIVACY.md](./PRIVACY.md).

## Responsible use

This is a download client, in the same category as `curl` or a browser's "Save link as". It does not host, index, or distribute content, and it is not affiliated with any site you use it with.

- Download only material you have the right to use, and respect the terms of service of the site you are pulling from.
- Respect the rights of creators. Copyright in downloaded media stays with its owners.
- The maintainers cannot and do not grant you any rights to third-party content.
- Do not use the tool to circumvent paywalls, DRM, or access controls.

Downloaded files are your responsibility.

## Screenshots

<div align="center">

<img src="https://i.imgur.com/mmhJUkD.png?fb" alt="Main interface" width="100%">
<br><sub><b>Main interface</b></sub>

<br><br>

<img src="https://i.imgur.com/ZGcjnkl.png?fb" alt="Built-in Store" width="100%">
<br><sub><b>Built-in Store</b> — browse, search and queue without leaving the app</sub>

<br>

<table>
<tr><td width="50%" align="center"><img src="https://i.imgur.com/tXsvNS7.png?fb" alt="Live transfer detail" width="100%"><br><sub><b>Live speed, size and ETA</b></sub></td><td width="50%" align="center"><img src="https://i.imgur.com/f3itvaX.png?fb" alt="Library and history" width="100%"><br><sub><b>Library and history</b></sub></td></tr>
<tr><td colspan="2" align="center"><img src="https://i.imgur.com/3Ilf0JQ.png?fb" alt="Completed batch" width="100%"><br><sub><b>Completed batch</b></sub></td></tr>
</table>

</div>

## Troubleshooting

**The app does not download a link that works in my browser.**
Many sites serve media only to a request that carries a browser session, a referer, or a one-time token. If the link expires within minutes, copy a fresh one. The app can only fetch what the server allows an anonymous client to fetch.

**Windows says "Windows protected your PC".**
Expected until the binaries are Authenticode-signed. Verify the hash from [Verify your download](#verify-your-download); only continue if it matches.

**The download stops part-way, or the file is smaller than expected.**
Use pause and resume on the item, or clear it and start it again. Very large files on an unstable connection may need a couple of attempts.

**The Store tab is empty or does not load.**
The Store needs network access. Proxies, VPNs, DNS filtering and offline mode can block it; try again on another network.

**Antivirus complains about an unsigned executable.**
That is the normal consequence of an unsigned binary from the internet. Verify the checksum, and prefer the official release page over any mirror.

**My download speed is much lower than my connection.**
The server decides the speed. Many hosts throttle per-connection downloads; running the same item in a browser usually shows the same ceiling.

**Where are my files?**
In the destination folder you selected. The **Library** tab lists what you have already retrieved.

**Still stuck?** Open a [bug report](https://github.com/Project-Tons/T.O.N.S_Workshop/issues/new/choose) with the app version, Windows build, and the kind of link involved. Do not paste links to private or paid content. Security problems go through [SECURITY.md](./SECURITY.md) instead — never a public issue.

## Contributing

Contributions to documentation, assets, issue triage, and code are welcome. Start with [CONTRIBUTING.md](./CONTRIBUTING.md), follow the issue and pull request templates, and record user-visible changes in the [changelog](./CHANGELOG.md).

This project is not affiliated with any website, store, or platform it can download from. See [NOTICE](./NOTICE) for the ownership statement.

## License

Released under the [Apache License 2.0](./LICENSE). You may use, modify, and redistribute this project, including commercially, provided you keep the copyright and attribution notices, state significant changes, and ship a copy of the licence together with the [NOTICE](./NOTICE) file. The licence also grants an express patent licence and forbids using the project's trademarks.

<sub>The licence covers this application. It does not cover the third-party media you download with it.</sub>

<br>

<div align="center">

<img src="./assets/divider.svg?v=3" width="60%" alt="">

<sub>T.O.N.S Asset Retriever &nbsp;·&nbsp; Project-Tons</sub>

<sub>&copy; 2026 Project-Tons &nbsp;·&nbsp; Apache-2.0 licensed</sub>

</div>
