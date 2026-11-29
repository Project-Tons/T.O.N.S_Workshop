# Privacy Policy

T.O.N.S Asset Retriever is a local desktop download client. It has no user accounts, no
analytics, no advertising SDKs and no crash reporting. What it does on the network is
entirely determined by what you ask it to fetch.

## What leaves your computer

| What | Destination | When |
| :--- | :--- | :--- |
| A download request | The host of the URL you pasted, or of the Store item you opened | Only for the items you start |
| Store catalogue requests | The address the built-in Store is served from | Only while the Store tab is open |
| DNS lookups | Your configured resolver, as for any application | Whenever the above happen |

That is the complete list. The application does not send usage statistics, does not
identify your device, and does not contact the maintainers.

<!-- Maintainer: replace the second row with the concrete Store host name once it is
     fixed and public, and add a row here if an update check is ever introduced. -->

### What the sites you download from can see

Any server you request sees your IP address, your user agent and the time of the request,
exactly as if you had opened the link in a browser. Their own privacy policies apply.
The maintainers of this project never see your downloads.

## What is stored on your computer

| Where | Contents |
| :--- | :--- |
| The destination folder you choose | The media files you downloaded |
| The application folder | The program itself, extracted wherever you put it |

Nothing in these folders is uploaded anywhere. There is no hidden cache of your activity
beyond the History and Library views, which read the files you already downloaded.

<!-- Maintainer: add a row for the settings file path if the application writes its
     configuration outside its own folder. -->

## Removing your data

1. Quit the application.
2. Delete the folder you extracted it to.
3. Delete the downloads you no longer need — they are ordinary files.

## Third parties

This project bundles no third-party analytics or tracking libraries. Media you download
remains subject to the terms of the site it came from; see [NOTICE](./NOTICE).

## Changes to this policy

Material changes to what the application transmits will be recorded in
[CHANGELOG.md](./CHANGELOG.md) and in the release notes of the version that introduces them.
