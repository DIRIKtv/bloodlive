# Changelog

Every release of BloodLive is listed here, newest first. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow
[Semantic Versioning](https://semver.org/).

## [0.5.1] - 2026-12-28

### Fixed

- **Every channel after the first stayed black** when the noise filter, brightness, contrast, color or gamma was changed, until the app was started again. The Windows download's copy of mpv has no such filters and refused to show a picture with them.
- **The noise filter, brightness, contrast, color and gamma work on Windows.** They did nothing there until now. All systems use the same new filters.
- A picture filter that cannot be used no longer takes the picture with it.

### Changed

- The downloads include the license texts of mpv, FFmpeg, Blood and wgpu-native.

## [0.5.0] - 2026-12-28

### Added

- **Arrange the player yourself.** Settings has a Player page with a small copy of the player's bar. Drag any button to the left, middle, right or top, change the order, or take it off. Jump back, jump ahead, slow replay, stop, search, guide and home are there to add.
- **Change how the player looks:** button size and shape, a shade, floating panels or nothing behind the buttons, how solid that is, the color of the play button and bars, and the thickness of the time bar. The channel name, programme, picture quality and a clock can each be shown or hidden.
- **Switch the effects off:** buttons that grow under the pointer, and the sparks of a click, in the player only or everywhere.
- **Room for channel names in the guide.** Drag the edge between names and programmes, or use the slider under Settings > Look. A new setting puts long names on two lines.
- Double-click the picture for full screen. This and pausing with a click can be switched off.

### Changed

- The player's controls get smaller in a narrow window instead of crowding each other, and stay in reach while the channel list is open. Menus open above the button you press.
- The controls settings moved from Playback to the new Player page.
- Built with Blood 0.0.26.

### Fixed

- The line for comparing pictures moves smoothly with every picture setting. It used to restart the picture's filters at each step.
- A white outline no longer runs around the edge of the screen in full screen.

## [0.4.0] - 2026-12-28

### Added

- **A category filter in the guide.** The button above the channels shows one category, your favorites or recent channels.
- **See what the picture settings do.** Settings has a Picture page with a sample you can drag a line across, the original on one side and your picture on the other. In the player, press X to do the same on what you are watching.
- Picture settings: three strengths of sharpening, a noise filter, brightness, contrast, color, gamma, deinterlacing, and the picture shape to start with.
- Playback settings: how far a jump goes, how much to buffer, whether to reconnect, whether to continue where you left off and whether to play the next episode.
- Sound settings: the output device, extra volume, stereo or mono, and a preferred language.
- Subtitle settings: turn them on by themselves, and a preferred language.
- Control settings: how long the controls stay on screen, and the mouse wheel for volume.

### Changed

- **A new logo:** a drop cut by one groove, with a play arrow inside.

### Fixed

- Sharpening did nothing on 1080p channels. It now works up to 1080p.
- Category names keep the letters your provider uses, so "NCAAW" no longer turns into "Ncaaw".
- mpv's own bar no longer appears over the picture when you move through a video.

## [0.3.1] - 2026-12-27

### Fixed

- On demand no longer closes the app. Film and series titles with accented or non-Latin letters in certain places made it crash as soon as the list arrived.

### Changed

- **Smooth scrolling on every page.** The mouse wheel now glides at your screen's full speed and eases to a stop, instead of jumping with each notch, and one notch moves about as far as it does in a browser. With "Reduce motion" on, pages still move at once.
- Scrolling no longer drops to a low frame rate when the mouse itself stays still.
- Very long film and series lists open without a pause.
- Posters and logos you fly past are not downloaded, so the ones you stop at show up sooner.

## [0.3.0] - 2026-12-27

### Added

- **Pause and rewind live TV**, 30 minutes back unless you choose otherwise. B goes back 15 seconds, N shows them again in slow motion, and G goes live.
- **Catch-up.** Programmes that already aired play from the guide, on channels whose provider keeps them.
- **Films and series** from Xtream logins, with details, "Continue watching" and the next episode by itself.
- **Several channels at once**, up to four, with sound from the one you point at.
- **Recording:** now, later from the guide, or every showing of a programme, with time to spare at both ends.
- **A small window** that stays on top. Press W in the player.
- Search through the whole guide, films and series as well as channels.
- Hiding categories, with **Edit** beside "Categories".
- Tidy names: "US| ESPN ᴴᴰ" shows as "ESPN" with a small HD mark.
- Even loudness, an audio delay kept for each channel, sharpening, and smoother upscaling.
- Subtitle size, color, height and a dark plate behind the words.
- An ambient glow on the black bars around the picture.
- A stream health page, a warning before your provider's stream limit, and a countdown before your subscription ends.
- Updates inside the app, checked against their published checksum. Looking for them once a day is off until you switch it on.
- Backups in one file, and a shared folder that keeps several computers the same.
- Opening BloodLive when the computer starts, and resuming the last channel.
- A command line: `--play`, `--list`, `--record`, `--source`, `--fullscreen` and `--float`. See `--help`.

### Changed

- Clicking a programme in the guide opens its details, with Watch, Record and catch-up, instead of changing the channel.
- Left and Right in the player move 15 seconds. They change channels only when rewinding is switched off. Page Up and Page Down always change channels.
- Settings are sorted into tabs.

### Known limits

- Bookings are recorded only while BloodLive is open. Keeping the computer awake meanwhile works on Windows only.
- The new features were tried on Windows. The Linux and macOS versions are checked automatically by drawing the pages and playing a clip.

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

[0.5.1]: https://github.com/DIRIKtv/bloodlive/releases/tag/v0.5.1
[0.5.0]: https://github.com/DIRIKtv/bloodlive/releases/tag/v0.5.0
[0.4.0]: https://github.com/DIRIKtv/bloodlive/releases/tag/v0.4.0
[0.3.1]: https://github.com/DIRIKtv/bloodlive/releases/tag/v0.3.1
[0.3.0]: https://github.com/DIRIKtv/bloodlive/releases/tag/v0.3.0
[0.2.1]: https://github.com/DIRIKtv/bloodlive/releases/tag/v0.2.1
[0.2.0]: https://github.com/DIRIKtv/bloodlive/releases/tag/v0.2.0
[0.1.0]: https://github.com/DIRIKtv/bloodlive/releases/tag/v0.1.0
