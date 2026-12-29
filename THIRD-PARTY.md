# Third-party software

| What | Where it is used | License |
|---|---|---|
| [mpv / libmpv](https://mpv.io) | Plays the channels. The Windows download includes `libmpv-2.dll`; on Linux and macOS it comes from your system. | LGPL-2.1-or-later, with FFmpeg inside under LGPL-3.0 (Windows build) |
| [Blood](https://github.com/anomalyco/blood) | The language, its standard library and its `ui`, `motion`, `image` and `xml` packages, compiled into the app. | MIT, and the notices of what it contains, in `licenses/Blood.txt` |
| [wgpu-native](https://github.com/gfx-rs/wgpu-native) | Draws the interface on Linux, compiled into the app. | MIT, in `licenses/wgpu-native.txt` |
| [Figtree](https://github.com/erikdkennedy/figtree) | The typeface, in `fonts/`. | SIL Open Font License 1.1, in `fonts/OFL.txt` |
| [OpenMono](https://github.com/anomalyco/blood/tree/HEAD/site/vendor/landing-base/public/fonts) | The Blood theme's typeface, converted to TrueType by `tools/fonts.py`. | SIL Open Font License 1.1, in `fonts/OFL-OpenMono.txt` |
| [Anton](https://github.com/googlefonts/AntonFont) | The app's name in the Blood theme. | SIL Open Font License 1.1, in `fonts/OFL-Anton.txt` |

`libmpv-2.dll` is the unmodified LGPL build
[`mpv-dev-lgpl-x86_64-20261227-git-5338090dfa.7z`](https://github.com/zhongfly/mpv-winbuild/releases/tag/2026-12-27-5338090dfa)
from [zhongfly/mpv-winbuild](https://github.com/zhongfly/mpv-winbuild), whose repository has the
scripts and the exact sources it was built from. The texts of its licenses are in `licenses/`. BloodLive loads it when it starts, so you can swap in
your own build by replacing the file.

The interface follows the look of [React Bits](https://reactbits.dev). Its effects were written again
from scratch in Blood; no React Bits code is included. The Blood theme follows [blood-lang.org](https://blood-lang.org) in the same way.

The logo's idea and the photo in `sample.mp4`, which the Picture settings show, were made with ChatGPT.
