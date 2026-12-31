# 🎬 Media Converter CLI

[![CI](https://github.com/Neaterry6/media-converter-cli/actions/workflows/ci.yml/badge.svg)](https://github.com/Neaterry6/media-converter-cli/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

Convert your own audio/video with ffmpeg presets — MP4, WebM, MP3, GIF, thumbnails — batch and dry-run friendly.

Part of the open-source toolkit by [Neaterry6](https://github.com/Neaterry6) — see the profile for the full suite (scrapers, builders, security, screenshot and media tools).

## ✨ Features

- Presets: `mp4`, `webm`, `mp3`, `wav`, `gif`, `thumbnail` (poster frame)
- Batch-convert a whole folder, skip existing outputs
- Resize (`--width 720`), trim (`--start/--duration`), quality (`--crf`)
- `--dry-run` prints exact ffmpeg commands before running
- Clear error with install hint when ffmpeg is missing

## 📦 Install

Requires Python 3.10+.

```bash
pip install git+https://github.com/Neaterry6/media-converter-cli
```

Or from a clone (editable, for development):

```bash
git clone https://github.com/Neaterry6/media-converter-cli
cd media-converter-cli
pip install -e .
```

> **Requirements:** [ffmpeg](https://ffmpeg.org/download.html) on PATH. Convert only media you own or have rights to.

## 🚀 Usage

```bash
media-convert video.mov --preset mp4
media-convert song.wav --preset mp3 --out ./converted
media-convert clip.mp4 --preset gif --width 480 --duration 5
media-convert ./videos --preset webm --dry-run
```

Run `media-convert --help` for every option.

## ⚖️ Responsible use

Only use this tool on sites, media, devices and files you own or have explicit permission to work with. No DRM, paywall or access-control bypass. See [SECURITY.md](SECURITY.md).

## 🛠️ Development

```bash
pip install -e .
python -m unittest discover -s tests -v
```

## 📄 License

MIT © Akewushola Abdulbakri Temitope ([Neaterry6](https://github.com/Neaterry6)) — see [LICENSE](LICENSE).
