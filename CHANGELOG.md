# Changelog

Every release of BloodLive is listed here, newest first. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow
[Semantic Versioning](https://semver.org/).

## [0.2.1] - 2026-12-27

### Fixed

- The picture stopped while the window was being moved or resized, although the sound went on. It now keeps playing, and pages follow the window's size as you drag.
- Enter, Esc and the arrow keys did nothing in the channel search.

## [0.2.0] - 2026-12-27

### Added

- A Blood theme, after [blood-lang.org](https://blood-lang.org): black and crimson, square corners, OpenMono type and striped progress bars. Choose it under **Settings > Look**. The silk and aurora backdrops turn red with it.

### Fixed

- The video froze about three seconds after the mouse stopped moving, and only played while it moved. The small player and the moving backdrops stopped in the same way.

## [0.1.0] - 2026-12-27

The first release.

### Added

- Channels from an M3U link, an M3U file on your computer, or an Xtream login. You can keep several sources, edit them and switch between them.
- Home, with the last channel you watched, recent channels, favorites and the largest categories.
- Live TV, a grid of every channel by category that stays smooth with very long lists.
- A programme guide from XMLTV, plain or gzipped, found through the playlist or given by hand.
- Search from anywhere with Ctrl+K (Cmd+K on a Mac).
- A player with full screen, volume, audio tracks, subtitles, picture shape and a channel list. It shrinks to a corner while you browse.
- A look modelled on React Bits: near-black with charcoal panels and white text, so the only colour comes from your channels. Cards light up under the pointer, the menu's highlight glides, titles arrive letter by letter, and the player's buttons swell. Settings has two optional backdrops, silk and aurora, and "Reduce motion" turns the movement off.
- Downloads for Windows, Linux and macOS.

### Known limits

- Live channels only. Films and series from Xtream providers are not listed yet.
- Logins are saved unencrypted in your settings folder.
- The Linux and macOS versions are checked automatically by drawing every page and playing a clip, not yet by hand on a real desktop.

[0.2.1]: https://github.com/DIRIKtv/bloodlive/releases/tag/v0.2.1
[0.2.0]: https://github.com/DIRIKtv/bloodlive/releases/tag/v0.2.0
[0.1.0]: https://github.com/DIRIKtv/bloodlive/releases/tag/v0.1.0
