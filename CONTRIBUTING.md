# Contributing

Thanks for taking the time to help. This is a small volunteer project, so the most useful
contributions are usually precise bug reports and small, focused pull requests.

## Before you start

- Read [README.md](./README.md) and [SECURITY.md](./SECURITY.md).
- Search the [existing issues](https://github.com/Project-Tons/T.O.N.S_Workshop/issues) — an
  open issue saves duplicated work.
- Never report a security problem in a public issue; use the private channel in
  [SECURITY.md](./SECURITY.md).

## What lives in this repository

This repository hosts the documentation, the visual assets and the release files for the
application, so documentation and asset fixes are always welcome here. Application source
is not tracked in this repository yet: for anything that changes program behaviour, open an
issue first so the approach can be agreed before code is written.

Good first contributions:

- Correcting a mistake or a broken link in the docs.
- Improving the troubleshooting section with a case you actually hit.
- Reworking a screenshot that no longer matches the current interface.
- Triaging issues: reproducing, confirming, and adding the missing details.

## Reporting a bug

Use the [bug report form](https://github.com/Project-Tons/T.O.N.S_Workshop/issues/new/choose).
A report that can be acted on includes:

1. **Version** — from the release page or the About screen.
2. **Windows build** — `winver`.
3. **Steps to reproduce**, numbered, starting from launch.
4. **Expected vs actual** behaviour.
5. **What kind of link** was involved (a site name is enough).

Do not paste links to private, paid, or copyrighted material, and do not attach files you
do not have the right to share. Redact tokens and query strings from a URL before posting
it — those parameters are often credentials.

## Pull requests

1. Fork the repository and branch from the default branch.
2. Keep the change small and single-purpose; one topic per pull request.
3. Match the existing tone: plain language, no marketing claims, no invented numbers or
   guarantees about speed, legality, or safety.
4. Update the affected documents and add an entry under `[Unreleased]` in
   [CHANGELOG.md](./CHANGELOG.md) if a user would notice the change.
5. Fill in the pull request template, including how you verified the change.
6. Do not add binaries, archives, or generated build output; releases are attached to
   GitHub Releases.

Documentation changes do not need an issue first.

## Style

- **Markdown**: one sentence per line is fine, but keep paragraphs readable in the raw file.
- **Links**: relative for files in this repository, absolute for external sites.
- **Images**: local files under `assets/` are preferred over hotlinked images, because a
  third-party host can remove or expire them.
- **Language**: English, second person, present tense. No exclamation marks.
- **Claims**: only what can be verified. If something is untested, say so.

## Commits

Short imperative subject line, then a body explaining *why* when the change is not obvious.
Reference the issue number when there is one.

```
Fix expired screenshot links in README

The signed imgur URLs stopped resolving. Rewrite them so the page renders
again on GitHub.

Refs #12
```

## Licence of your contribution

By submitting a pull request you agree that your contribution is licensed under the
[Apache License 2.0](./LICENSE), the same terms as the project, and that you have the right
to submit it. No separate CLA is required.

## Review

Maintainers aim to respond within a week. A pull request may be closed if it is out of
scope, changes behaviour without an agreed issue, or conflicts with the licence. Reviews
are about the change, not the person — and the same goes for your review of someone else's
work.
