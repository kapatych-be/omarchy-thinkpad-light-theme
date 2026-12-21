# ThinkPad Light · Omarchy

[По-русски](README.ru.md) · [Dark](https://github.com/kapatych-be/omarchy-thinkpad-theme) · [Extras](https://github.com/kapatych-be/omarchy-thinkpad-extras) · [Wallpaper gallery](docs/wallpapers.jpg)

Warm paper, charcoal text and a TrackPoint red accent. Fourteen illustrated desktops pair with the other edition by filename.

![ThinkPad Light · Omarchy](preview.png)

## Install

Tested on Omarchy 4.6.1 on a ThinkPad T14 Gen 1. No ThinkPad hardware or additional widgets required.

> Back up any local changes first. Omarchy replaces the existing directory at `~/.config/omarchy/themes/thinkpad-light/`.

```bash
omarchy theme install https://github.com/kapatych-be/omarchy-thinkpad-light-theme.git
```

Switch back to this edition and cycle its wallpapers

```bash
omarchy theme set thinkpad-light
omarchy theme bg next
```

## What changes

- [colors.toml](colors.toml) — Omarchy generates terminal, Neovim, btop and VS Code colors from this palette.
- [shell.toml](shell.toml) — graphite selection, thin red menu markers, notification accents and a minimal password underline.
- [backgrounds/](backgrounds/) — 14 PNG files at 1920 × 1080, upscaled from 1672 × 941 AI-generated illustrations.
- The dashboard, custom lock screen, cursors and panel widgets are optional and installed separately. [Extras](https://github.com/kapatych-be/omarchy-thinkpad-extras)

| Background | Text | Accent | Selection | Muted |
| --- | --- | --- | --- | --- |
| `#f4f4f2` | `#181a1f` | `#c62828` | `#bcc3cd` | `#626a76` |

## In use

The cover shows Neovim editing `colors.toml` with Aether highlighting on the Office wallpaper. Below, Foot displays the theme palette on Pixel Room. Both screenshots use Omarchy-generated app configs in an isolated Sway session.

![ThinkPad palette in Foot on Pixel Room](docs/terminal.jpg)

**Lock screen on Coffee** · This clock layout requires [ThinkPad Extras](https://github.com/kapatych-be/omarchy-thinkpad-extras).

![Quickshell lock preview on Coffee](docs/lock.jpg)

## Illustrations

![ThinkPad Light — Coffee, Pixel Room, Fuji](docs/highlights.jpg)

[All 14 wallpapers with filenames](docs/wallpapers.jpg)

## Remove

Select another installed theme first, then run

```bash
omarchy theme remove thinkpad-light
```

Independent community theme. No affiliation with Lenovo or IBM. The technical drawings are decorative. [MIT](LICENSE) · [Omarchy](https://github.com/omacom/omarchy) · [Changelog](CHANGELOG.md)

Local checks · `python3 check.py` and `omarchy agent look theme "$PWD"`
