# Inkstone for Orca

Six Chinese-colour themes — three light, three dark — grown from one semantic palette, painting the Orca interface and its terminal together. Version 0.5.2.

[![Version](https://img.shields.io/badge/version-0.5.2-c34435?style=flat-square)](https://github.com/wahaha1024/inkstone-orca/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-c34435?style=flat-square)](LICENSE)
[![Inkstone](https://img.shields.io/badge/Inkstone-%E5%A2%A8%E8%A7%82-c34435?style=flat-square)](https://github.com/wahaha1024/inkstone)

![Inkstone — six themes](images/cover.png)

## The six themes

| Theme | Mode | Palette card |
| --- | --- | --- |
| Inkstone Xuanmo | Dark | [See the palette](docs/themes/inkstone-xuanmo.svg) |
| Inkstone Xuanmo Dimmed | Dark | [See the palette](docs/themes/inkstone-xuanmo-dimmed.svg) |
| Inkstone Xuanzhi | Light | [See the palette](docs/themes/inkstone-xuanzhi.svg) |
| Inkstone Xuanzhi Dimmed | Light | [See the palette](docs/themes/inkstone-xuanzhi-dimmed.svg) |
| Inkstone Canghai | Dark | [See the palette](docs/themes/inkstone-canghai.svg) |
| Inkstone Qingci | Light | [See the palette](docs/themes/inkstone-qingci.svg) |

Every theme ships an app theme (interface colours plus code highlighting) and a matching terminal palette, so the terminal beside the editor is the same ink.

## Each theme

### Xuanmo · Dark

![Xuanmo](images/xuanmo.png)

Pine-soot ink underfoot, cinnabar for annotations. The dark canvas gives the brightness back to your code, and red is kept for what needs to be seen — built for long nights.

### Xuanmo Dimmed · Dark

![Xuanmo Dimmed](images/xuanmo-dimmed.png)

The same ink with the lights turned down. A deeper canvas, ink that never turns gray, and pigments that give up half a step of saturation — for softer rooms.

### Xuanzhi · Light

![Xuanzhi](images/xuanzhi.png)

Raw xuan paper, pine-soot ink, mineral washes. Warm paper, cool ink, and mineral colours in between; keywords use a softened cinnabar that reads as a brush annotation, not an alarm.

### Xuanzhi Dimmed · Light

![Xuanzhi Dimmed](images/xuanzhi-dimmed.png)

Aged paper in warm gray, with ink a shade deeper. Like an old book page in afternoon light: the paper stops glaring, the pigments fade half a step, but every hue is still recognizable.

### Canghai · Dark

![Canghai](images/canghai.png)

Deep-sea twilight, blue-green minerals, a single touch of vermilion. A cool canvas that stays quiet without going flat.

### Qingci · Light

![Qingci](images/qingci.png)

Moon-white glaze, blue-gray ink, sky-after-rain. Like a Ru ware bowl: the colour sits under the glaze and never competes with the text — for daylight and light desks.

## Install

Search "Inkstone" in Orca's plugin directory (**Settings → Plugins**), or open the [directory page](https://orca.dev/plugins/wahaha1024/inkstone-orca) and click **Open in Orca**. Once installed, pick a light and a dark theme under **Settings → Appearance**:

- **Light themes** — Inkstone Xuanzhi, Inkstone Xuanzhi Dimmed, Inkstone Qingci
- **Dark themes** — Inkstone Xuanmo, Inkstone Xuanmo Dimmed, Inkstone Canghai

The terminal palette is chosen separately: **Settings → Terminal**, then a theme of the same name.

You can also install straight from Git: **Settings → Plugins → Add plugin → From a Git URL**, and enter `https://github.com/wahaha1024/inkstone-orca#v0.5.2`.

## License

MIT, the same as Inkstone itself. The figures are generated from this repository's own `themes/*.json` and `terminal/*.json`: `node tools/render-previews.mjs` (SVG palette cards) and `python3 tools/render-store-images.py` (plugin-directory cover, icon and screenshots).

## 简体中文

六套中国色配色（三浅三深），同一份语义色板同时绘制界面与终端。安装与主题说明见 [README.md](README.md)。
