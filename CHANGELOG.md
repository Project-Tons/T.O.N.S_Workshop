# Changelog

All notable changes to T.O.N.S Asset Retriever are documented here.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this
project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- `SHA256SUMS.txt` is attached to every release so a download can be verified without
  copying a hash by hand.
- Project documentation: a contribution guide, a security policy, a privacy policy, a
  changelog and maintainer notes.
- The project is now published under the Apache License 2.0.

### Fixed

- Release notes no longer name a file that does not exist in the release.
- Screenshot links in the README no longer carry expiring signatures.

## [3.0.0] — 2026-10-04

### Added

- In-app Store: browse, search and open items without leaving the application.
- Smart queue: links added during a running batch join the queue and start automatically.
- Live transfer detail per item: speed, downloaded and total size, and a time estimate.
- Pause and resume for a single item or the whole queue, plus clearing idle jobs without
  interrupting active downloads.
- History and Library views.
- Fluent design pass: Windows 11 styling, micro-animations, glassmorphism and gradients.

### Changed

- The application is distributed as the portable archive `T.O.N.S_Workshop.rar` instead of
  an installer.

## [2.0.0] — 2026-09-30

### Added

- Installer-based distribution (`TONS_Asset_Retriever_Setup.exe`).

## [1.0.0] — 2026-07-15

### Added

- First public release (`TONS_Asset_Retriever.rar`, portable).
- Resolve a URL and save the media behind it to a chosen folder.
- Interface for adding a link, tracking its state and opening the output.

[Unreleased]: https://github.com/Project-Tons/T.O.N.S_Workshop/compare/v3.0.0...HEAD
[3.0.0]: https://github.com/Project-Tons/T.O.N.S_Workshop/compare/v2.0.0...v3.0.0
[2.0.0]: https://github.com/Project-Tons/T.O.N.S_Workshop/compare/v1.0.0...v2.0.0
[1.0.0]: https://github.com/Project-Tons/T.O.N.S_Workshop/releases/tag/v1.0.0
