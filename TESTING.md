# DM Player regression checks

Use test media and a disposable profile. These are manual test cases. Record pass, fail or skipped for each, with the app version, Android version, device and decoder mode.

| Case | Steps | Expected behavior |
| --- | --- | --- |
| Short clips | Play a 2-second MP4 to completion, replay, then press Back during playback. Repeat five times. | No crash, frozen frame blocking input or unexpected exit from the app. |
| Back navigation | Open Settings, then About and a document. Press Back once at each level. Repeat with gesture navigation. | Each action returns one level until the library appears. |
| Resume isolation | Stop two long videos at different positions, close the app and reopen each. | Each video resumes near its own position when resume is enabled. |
| Decoder fallback | Try an H.264 MP4 and an HEVC MKV with HW, HW+ and SW where supported. Seek twice in each. | Playback recovers or shows a usable error. Controls remain responsive. |
| Access changes | Deny video access, then grant selected access on Android 14 or newer. Reopen the library. | No crash or disclosure of unselected files through library scanning. |
| Background audio | Pause, switch apps, return and resume. Repeat with picture-in-picture enabled on a supported device. | A single audio stream plays and controls track the active video. |
| Offline playback | Enable airplane mode, open a local file, change audio and subtitle tracks and seek. | Local playback and track selection work without network access. |

## Before publishing an APK

Run the source checks and build in a clean workspace. Inspect the merged permissions using `apkanalyzer manifest permissions path/to/app.apk`. Confirm the APK has no INTERNET permission. Verify the signing certificate with `apksigner verify --print-certs path/to/app.apk`. Identify debug-signed builds as test builds. Review [dependency notices](THIRD_PARTY.md), generate checksums from the final artifacts and check the published links.
