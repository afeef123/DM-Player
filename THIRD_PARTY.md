# Dependency review

The [MIT License](LICENSE) covers the maintainer’s original code. Dependencies are distributed under their respective terms. This inventory highlights direct dependencies referenced by version 7.10.41. It is not a complete list of transitive libraries or a clearance for binary distribution.

| Component | Declared version | Upstream |
| --- | --- | --- |
| AndroidX Media3 | 1.11.2 | [AndroidX Media](https://github.com/androidx/media) |
| NextLib Media3 extension | 1.11.1-0.19.0 | [NextLib](https://github.com/anilbeesetti/nextlib) · [FFmpeg licensing](https://ffmpeg.org/legal.html) |
| Compose BOM, Room, DataStore | 2024.12.01, 2.8.0, 1.3.0 | [AndroidX](https://github.com/androidx/androidx) |
| Coil | 2.7.0 | [Coil](https://github.com/coil-kt/coil) |
| Kotlin coroutines | 1.11.0 | [Coroutines](https://github.com/Kotlin/kotlinx.coroutines) |

From the extracted project, run `gradle :app:dependencies --configuration releaseRuntimeClasspath` to see resolved versions. Compare them with the libraries packaged for each ABI. Check upstream notices and the actual FFmpeg build flags. Review any requirements for attribution, corresponding source and relinking before redistributing binaries. Keep the in-app notices in AboutScreen.kt aligned with the shipped dependencies.
