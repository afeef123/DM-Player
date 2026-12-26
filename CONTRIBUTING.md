# Contributing to DM Player

## Report a playback or navigation problem

Search [existing reports](https://github.com/afeef123/DM-Player/issues) first. For a new report, copy this into a [new issue](https://github.com/afeef123/DM-Player/issues/new).

```text
DM Player version and APK variant:
Device and Android version:
Steps starting from the library:
Expected result:
Actual result and frequency:
For playback: duration, container, codecs, resolution and decoder mode:
Last working version, if known:
```

Use a public sample or a synthetic clip. Remove file paths, personal identifiers and private media from logs. Never include vault files, PINs, signing material or sensitive vulnerability details in a public report. For security concerns, use GitHub private vulnerability reporting if enabled, or request a private contact without describing the flaw.

## Propose a change

1. Fork the repository, create a topic branch and follow the [build guide](README.md#build-from-source).
2. Edit the extracted project. Keep unrelated formatting and visual changes separate. Preserve offline operation and existing user data.
3. Run the relevant [device checks](TESTING.md). Record the exact device and outcome, including any checks you skipped.
4. While the build uses an archive, include a readable diff for review. The commands below assume a fresh extraction under build_src and a clean branch containing the original archive. Run them from the repository root in Bash.

```sh
tmp=$(mktemp -d)
unzip -q DM-Player-Android.zip -d "$tmp"
diff -ruN -x build -x .gradle -x .idea -x .kotlin -x local.properties \
  "$tmp/PlayForge-Android" build_src/PlayForge-Android > "$tmp/changes.diff" || test "$?" = 1
less "$tmp/changes.diff"
```

Review all paths and edits before sharing the diff. Repack from a clean extraction with only reviewed source changes. Keep PlayForge-Android at the top level. Exclude build outputs, editor state, local settings and signing files. Run `python3 check_source.py` on the replacement archive.

In the pull request, link the issue, explain the cause and fix, include the reviewed diff and list the verification results. Identify any dependency or permission changes and their effect on offline use.
