[English](README.md) | [简体中文](README.zh-CN.md)

# 墨观 Inkstone for Orca

**Six Chinese traditional colour themes for [Orca](https://orca.dev)** — three light, three dark — built from a single semantic palette, so the Orca interface, code editor and agent terminal share the same ink.

[![Orca Plugins](https://img.shields.io/badge/Orca_Plugins-Install_One--Click-c34435?style=flat-square)](https://orca.dev/plugins/wahaha1024/inkstone-orca)
[![Version](https://img.shields.io/badge/version-0.5.3-c34435?style=flat-square)](https://github.com/wahaha1024/inkstone-orca/releases)
[![Stars](https://img.shields.io/github/stars/wahaha1024/inkstone-orca?style=flat-square&color=c34435)](https://github.com/wahaha1024/inkstone-orca/stargazers)
[![License: MIT](https://img.shields.io/badge/license-MIT-c34435?style=flat-square)](LICENSE)
[![Inkstone](https://img.shields.io/badge/Ecosystem-Inkstone_%E5%A2%A8%E8%A7%82-c34435?style=flat-square)](https://github.com/wahaha1024/inkstone)

![墨观 Inkstone — six themes](images/cover.png)

## Why Inkstone

- **Unified UI & agent terminal** — every app theme ships with a matching ANSI terminal palette derived from the same semantic tokens, so code, chat panes and agent CLI output sit in one cohesive workspace.
- **Standard and Dimmed variants** — inspired by traditional Chinese pigments (pine-soot ink, warm xuan paper, celadon glaze, mineral blues), with lower-glare Dimmed variants for softer rooms and longer sessions.
- **Content-only, zero overhead** — a pure data plugin (`execution: "data"`). No plugin code runs; it installs in one click from the Orca plugin directory.

## The six themes

| Theme | Mode | Imagery & best for | Palette |
| --- | --- | --- | --- |
| **Inkstone Xuanmo** (玄墨) | Dark | Pine-soot ink & cinnabar — long night coding sessions | [Palette](docs/themes/inkstone-xuanmo.svg) |
| **Inkstone Xuanmo Dimmed** (玄墨 Dimmed) | Dark | Softer, deeper ink — dim rooms, low-glare focus | [Palette](docs/themes/inkstone-xuanmo-dimmed.svg) |
| **Inkstone Xuanzhi** (宣纸) | Light | Warm xuan paper & mineral washes — daylight coding | [Palette](docs/themes/inkstone-xuanzhi.svg) |
| **Inkstone Xuanzhi Dimmed** (宣纸 Dimmed) | Light | Aged book-page gray — glare-free afternoon light | [Palette](docs/themes/inkstone-xuanzhi-dimmed.svg) |
| **Inkstone Canghai** (沧海) | Dark | Deep-sea twilight & mineral teal — a calm cool canvas | [Palette](docs/themes/inkstone-canghai.svg) |
| **Inkstone Qingci** (青瓷) | Light | Moon-white Ru ware celadon — crisp, minimal light desks | [Palette](docs/themes/inkstone-qingci.svg) |

## Previews

### Xuanmo (玄墨) · Ink Dark

![Xuanmo](images/xuanmo.png)

Pine-soot ink underfoot, cinnabar for annotations. The dark canvas gives the brightness back to your code, and red is kept for what needs to be seen — built for long nights.

### Xuanmo Dimmed (玄墨 Dimmed) · Soft Ink Dark

![Xuanmo Dimmed](images/xuanmo-dimmed.png)

The same ink with the lights turned down. A deeper canvas, ink that never turns gray, and pigments that give up half a step of saturation — for softer rooms.

### Xuanzhi (宣纸) · Warm Paper Light

![Xuanzhi](images/xuanzhi.png)

Raw xuan paper, pine-soot ink, mineral washes. Warm paper, cool ink, and mineral colours in between; keywords use a softened cinnabar that reads as a brush annotation, not an alarm.

### Xuanzhi Dimmed (宣纸 Dimmed) · Aged Paper Light

![Xuanzhi Dimmed](images/xuanzhi-dimmed.png)

Aged paper in warm gray, with ink a shade deeper. Like an old book page in afternoon light: the paper stops glaring, the pigments fade half a step, but every hue is still recognizable.

### Canghai (沧海) · Deep Sea Dark

![Canghai](images/canghai.png)

Deep-sea twilight, blue-green minerals, a single touch of vermilion. A cool canvas that stays quiet without going flat.

### Qingci (青瓷) · Celadon Light

![Qingci](images/qingci.png)

Moon-white glaze, blue-gray ink, sky-after-rain. Like a Ru ware bowl: the colour sits under the glaze and never competes with the text — for daylight and light desks.

## Install

### Option 1: Orca plugin directory (recommended)

Open the [Inkstone plugin page](https://orca.dev/plugins/wahaha1024/inkstone-orca) and click **Open in Orca**, or open Orca → **Settings → Plugins** and search for `Inkstone`, then click **Install**. The first time you use the community catalog, add it once with **Add marketplace**: URL `https://github.com/stablyai/orca-community-plugins.git`, Ref `main`.

### Option 2: Git URL

In Orca, go to **Settings → Plugins → Add plugin → From a Git URL** and enter:

```text
https://github.com/wahaha1024/inkstone-orca#v0.5.3
```

## Activation & recommended setup

1. **App theme** — **Settings → Appearance**, pick a light and a dark theme:
   - Light: `Inkstone Xuanzhi`, `Inkstone Xuanzhi Dimmed`, or `Inkstone Qingci`
   - Dark: `Inkstone Xuanmo`, `Inkstone Xuanmo Dimmed`, or `Inkstone Canghai`
2. **Terminal palette** — **Settings → Terminal**, choose the matching `Inkstone *` terminal theme so agent CLI output aligns with the UI.
3. **Fonts** (optional) — Inkstone pairs well with Maple Mono CN, IBM Plex Mono or JetBrains Mono for code and terminals, and LXGW WenKai for prose and CJK text.

## Inkstone ecosystem

This plugin is part of the broader [墨观 Inkstone](https://github.com/wahaha1024/inkstone) project, bringing Chinese traditional colour palettes to editors, terminals and AI agent environments. If you enjoy Inkstone for Orca, a star on either repository is appreciated.

## Development & license

Licensed under [MIT](LICENSE). Preview assets are generated from this repository's own `themes/*.json` and `terminal/*.json`, so the visuals always reflect the exact shipped colours:

```bash
node tools/render-previews.mjs        # SVG palette cards in docs/themes/
python3 tools/render-store-images.py  # store cover, icon and screenshots in images/
```
