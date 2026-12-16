[English](README.md) | [简体中文](README.zh-CN.md)

# 墨观 Inkstone · Orca 主题

六套中国色配色 —— 三浅三深 —— 由同一份语义色板生成，同时绘制 Orca 的界面与终端。版本 0.5.3。

[![Version](https://img.shields.io/badge/version-0.5.3-c34435?style=flat-square)](https://github.com/wahaha1024/inkstone-orca/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-c34435?style=flat-square)](LICENSE)
[![墨观 Inkstone](https://img.shields.io/badge/%E5%A2%A8%E8%A7%82-Inkstone-c34435?style=flat-square)](https://github.com/wahaha1024/inkstone)

![墨观 Inkstone 六套主题](images/cover.png)

## 六个主题

| 主题 | 明暗 | 配色卡 |
| --- | --- | --- |
| Inkstone Xuanmo（玄墨） | 暗 | [看配色](docs/themes/inkstone-xuanmo.svg) |
| Inkstone Xuanmo Dimmed（玄墨 Dimmed） | 暗 | [看配色](docs/themes/inkstone-xuanmo-dimmed.svg) |
| Inkstone Xuanzhi（宣纸） | 浅 | [看配色](docs/themes/inkstone-xuanzhi.svg) |
| Inkstone Xuanzhi Dimmed（宣纸 Dimmed） | 浅 | [看配色](docs/themes/inkstone-xuanzhi-dimmed.svg) |
| Inkstone Canghai（沧海） | 暗 | [看配色](docs/themes/inkstone-canghai.svg) |
| Inkstone Qingci（青瓷） | 浅 | [看配色](docs/themes/inkstone-qingci.svg) |

每个主题都带一份界面主题（界面配色 + 代码高亮）与一份同名终端色板，所以编辑器旁边的终端是同一块墨。

## 每套主题

### 玄墨 Xuanmo · 暗

![玄墨 Xuanmo](images/xuanmo.png)

松烟墨打底，朱砂作批注。深色画布把亮度让给代码，红色只留给需要被看见的地方——适合夜里长时间写代码。

### 玄墨 Dimmed · 暗

![玄墨 Dimmed](images/xuanmo-dimmed.png)

同一方墨，把灯调暗一档。画布更沉、墨色不灰，矿物颜料只退半步饱和度——适合光线柔和的房间。

### 宣纸 Xuanzhi · 浅

![宣纸 Xuanzhi](images/xuanzhi.png)

生宣的暖白底色，松烟写字，青绿设色。纸是暖的、墨是冷的，矿物色在中间过渡；关键字用降彩的鹤顶红，像朱批而不是警告。

### 宣纸 Dimmed · 浅

![宣纸 Dimmed](images/xuanzhi-dimmed.png)

陈纸的暖灰，墨色再深一分。像旧书页在下午的光线里：纸不刺眼，颜料褪了半度，但仍认得出每一种颜色。

### 沧海 Canghai · 暗

![沧海 Canghai](images/canghai.png)

深海暮色作底，青绿矿物铺开，银朱只做海面上的一点反光。冷色画布安静，但不至于单调。

### 青瓷 Qingci · 浅

![青瓷 Qingci](images/qingci.png)

月白釉底，青灰题字，雨过天青。像一件汝窑器：颜色都在釉下，不抢字；适合白天和浅色桌面。

## 安装

在[目录页](https://orca.dev/plugins/wahaha1024/inkstone-orca)点 **Open in Orca**，或在 Orca 里 **Settings → Plugins** 搜 "Inkstone"（首次使用社区目录需先 **Add marketplace** 添加 `https://github.com/stablyai/orca-community-plugins.git`，Ref 填 `main`）。装好后在 **Settings → Appearance** 分别选浅色与深色主题：

- **浅色主题** —— Inkstone Xuanzhi、Inkstone Xuanzhi Dimmed、Inkstone Qingci
- **深色主题** —— Inkstone Xuanmo、Inkstone Xuanmo Dimmed、Inkstone Canghai

终端色板单独选：**Settings → Terminal** 里挑同名主题。

也可以按 Git 仓库直接装：**Settings → Plugins → Add plugin → From a Git URL**，填 `https://github.com/wahaha1024/inkstone-orca#v0.5.3`。

## 许可

MIT，与墨观本身一致。配图由仓库内的 `themes/*.json` 与 `terminal/*.json` 生成：`node tools/render-previews.mjs`（SVG 配色卡）、`python3 tools/render-store-images.py`（插件目录封面、图标与截图）。

## English

Six Chinese-colour themes for Orca — three light, three dark — that paint the interface and the terminal from one semantic palette. Install it from the plugin directory (**Settings → Plugins**, search "Inkstone"), then pick an app theme under **Settings → Appearance** and the matching palette under **Settings → Terminal**. Part of [Inkstone](https://github.com/wahaha1024/inkstone); licensed MIT.

Read this document in English: [README.md](README.md).
