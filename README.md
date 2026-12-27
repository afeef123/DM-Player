<div align="center">

<img src="icon.png" width="96" alt="DM Player logo">

# DM Player

**Your videos, offline. Pick up where you left off.**

Android 7.0+ &nbsp; · &nbsp; No ads or analytics &nbsp; · &nbsp; No `INTERNET` permission

[![Download universal APK](https://img.shields.io/badge/Download_APK-Universal-087D83?style=for-the-badge&logo=android&logoColor=white)](https://github.com/afeef123/DM-Player/releases/download/v7.10.41-test.1/DM-Player.apk)
[![Download ARM64 APK](https://img.shields.io/badge/Download_APK-ARM64-182941?style=for-the-badge&logo=android&logoColor=white)](https://github.com/afeef123/DM-Player/releases/download/v7.10.41-test.1/DM-Player-arm64.apk)

[Release notes](https://github.com/afeef123/DM-Player/releases/tag/v7.10.41-test.1) · [SHA-256 checksums](https://github.com/afeef123/DM-Player/releases/download/v7.10.41-test.1/SHA256SUMS.txt) · [Report a bug](https://github.com/afeef123/DM-Player/issues/new)

</div>

**DM Player** is a privacy-first Android video player for your local files. Browse folders, switch audio tracks and subtitles, or resume a video with one tap. Playback and settings work entirely offline.

## Download v7.10.41 · test build

| APK | Choose this version if… |
| --- | --- |
| [Universal · 60 MB](https://github.com/afeef123/DM-Player/releases/download/v7.10.41-test.1/DM-Player.apk) | You’re unsure which processor your device uses. |
| [ARM64 · 18 MB](https://github.com/afeef123/DM-Player/releases/download/v7.10.41-test.1/DM-Player-arm64.apk) | Your phone runs 64-bit ARM Android and you prefer a smaller download. |

> **Test build** · These APKs are debug-signed. Android requires a matching signing key for updates. Back up your data before removing an existing installation.

Open the downloaded APK on your Android device and follow the installation prompts. Choose the videos DM Player can access when you first open the app.

## Screenshots

<div align="center">

<img src="library.png" width="38%" alt="Library with three sample video folders">&nbsp;&nbsp;
<img src="settings.png" width="38%" alt="Settings for playback, decoding, audio, subtitles and gestures">

**Library** &nbsp; · &nbsp; **Settings**  
Android 13 emulator · Sample videos

</div>

## Key features

- **Playback engine** — Media3 and NextLib (FFmpeg) with HW, HW+ and multi-core SW decoding, codec compatibility caching and automatic decoder fallback.
- **Per-video resume** — Room stores your position for each video. Tap the floating Resume button on the home screen to continue watching.
- **Formats and subtitles** — MP4, MKV, H.264, HEVC (10-bit/HDR), VP8, VP9, AV1, FFmpeg audio codecs and selectable audio and subtitle tracks. Codec and HDR support depend on the device.
- **Viewing modes** — Choose `AUTO`, `FIT`, `FILL_CROP`, `STRETCH` or `ORIGINAL`.
- **Controls** — Gestures, screen lock, playback speed, A–B repeat, bookmarks (add, jump, remove), sleep timer, picture-in-picture and background media service.
- **Equalizer & Offline Backup** — 10-band EQ with custom presets, auto audio-route switching, per-video memory, and local JSON backup/restore for settings, playlists, favourites and bookmarks.
- **Localization & Appearance** — English, Malayalam and Hindi strings, Material 3, customizable accent themes and compact smoked-glass playback controls.

## Permissions

Video access lets DM Player build your local library. The packaged app declares `ACCESS_NETWORK_STATE` to check connectivity status. It does not request `INTERNET`.

## Tech stack

| Component | Technology |
| --- | --- |
| Interface | Kotlin, Jetpack Compose, Material 3 |
| Playback | AndroidX Media3 `1.11.2`, NextLib `1.11.1-0.19.0` |
| Local storage | Room `2.8.0`, Preferences DataStore `1.3.0` |
| Thumbnails | Coil `2.7.0` |
| Android | minSdk 24 · targetSdk 36 · compileSdk 36 |
| Release build | R8 and resource shrinking |

## Build from source

Install JDK 21, Gradle 8.11.1 and Android SDK Platform 36. Set `ANDROID_HOME` to your SDK directory. Source archive version: `v7.10.57` (Build `124`). From the repository root, run the following in a clean workspace.

```sh
python3 check_source.py
unzip DM-Player-Android.zip -d build_src
cd build_src/PlayForge-Android
gradle :app:assembleDebug
```

You can also open the extracted project in Android Studio. Find debug APKs in `app/build/outputs/apk/debug/`. The [release workflow](.github/workflows/build-apk.yml) only falls back to debug signing when explicitly passed `-PallowDebugRelease=true` and a release keystore is absent.

## Development

The [source archive](DM-Player-Android.zip) contains the Android project. Inside `app/src/main/java/com/afeef123/playforge/`, start with these files.

| Area | Files |
| --- | --- |
| Launch and playback | `MainActivity.kt`, `PlayerActivity.kt`, `ui/screens/PlayerScreen.kt` |
| Codec selection | `decoder/DecoderEngine.kt` |
| Library and resume | `data/VideoRepository.kt`, `data/db/PlayForgeDatabase.kt` |
| Settings and navigation | `ui/screens/SettingsScreen.kt`, `ui/screens/AboutScreen.kt` |

[Contribute or report an issue](CONTRIBUTING.md) · [Run the playback checks](TESTING.md) · [Review dependency notices](THIRD_PARTY.md)

## License

The original DM Player source code by Muhammed Afeef is available under the [MIT License](LICENSE). Third-party components retain their own licenses. This grant covers neither third-party assets nor rights to the DM Player brand.

Maintained by [Muhammed Afeef](https://github.com/afeef123).
