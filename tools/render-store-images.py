#!/usr/bin/env python3
"""Render Orca store images (cover / icon / screenshots) from the theme JSON.

    python3 tools/render-store-images.py

Needs Pillow and a CJK serif/sans + a mono font (Noto CJK on Linux,
Songti/PingFang on macOS are picked up automatically when present).
Every colour comes from themes/*.json + terminal/*.json, so the store
art always matches what the plugin actually ships.

Output (sizes follow the Orca manifest schema):
    images/cover.png            1600x1000  (cover: 16:10, >=800x500, <=1024 KB)
    images/icon.png              512x512   (icon: square, >=128, <=256 KB)
    images/<theme>.png          1600x1000  (screenshots: >=1280x800, <=1536 KB)
    images/social-preview.png   1280x640   (GitHub repo social preview)
"""

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "images"

ORDER = [
    {"id": "xuanmo", "zh": "玄墨", "en": "Xuanmo", "tone": "DARK",
     "tag": "松烟墨打底，朱砂作批注"},
    {"id": "xuanzhi", "zh": "宣纸", "en": "Xuanzhi", "tone": "LIGHT",
     "tag": "生宣暖白，松烟写字"},
    {"id": "xuanmo-dimmed", "zh": "玄墨 Dimmed", "en": "Xuanmo Dimmed",
     "tone": "DARK · DIMMED", "tag": "同一方墨，把灯调暗一档"},
    {"id": "xuanzhi-dimmed", "zh": "宣纸 Dimmed", "en": "Xuanzhi Dimmed",
     "tone": "LIGHT · DIMMED", "tag": "陈纸暖灰，旧书页的下午光"},
    {"id": "canghai", "zh": "沧海", "en": "Canghai", "tone": "DARK",
     "tag": "深海暮色，银朱一点反光"},
    {"id": "qingci", "zh": "青瓷", "en": "Qingci", "tone": "LIGHT",
     "tag": "月白釉底，雨过天青"},
]

ANSI = ["black", "red", "green", "yellow", "blue", "magenta", "cyan", "white",
        "brightBlack", "brightRed", "brightGreen", "brightYellow",
        "brightBlue", "brightMagenta", "brightCyan", "brightWhite"]

FONT_CANDIDATES = {
    "serif": ["/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc",
              "/System/Library/Fonts/Supplemental/Songti.ttc",
              "/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc"],
    "serif_reg": ["/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc",
                  "/System/Library/Fonts/Supplemental/Songti.ttc"],
    "sans": ["/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
             "/System/Library/Fonts/PingFang.ttc"],
    "sans_bold": ["/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
                  "/System/Library/Fonts/PingFang.ttc"],
    "mono": ["/usr/share/fonts/truetype/noto/NotoSansMono-Regular.ttf",
             "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
             "/System/Library/Fonts/Menlo.ttc"],
}
_cache = {}


def font(kind, size):
    if (kind, size) not in _cache:
        for path in FONT_CANDIDATES[kind]:
            if Path(path).exists():
                _cache[(kind, size)] = ImageFont.truetype(path, size)
                break
        else:
            raise SystemExit(f"no {kind} font found; install Noto CJK fonts")
    return _cache[(kind, size)]


def load(meta):
    theme = json.loads((ROOT / "themes" / f"inkstone-{meta['id']}.json").read_text())
    terminal = json.loads(
        (ROOT / "terminal" / f"inkstone-{meta['id']}.json").read_text())["terminal"]
    return {"meta": meta, "theme": theme, "terminal": terminal, "t": theme["tokens"]}


def scope_color(theme, wanted, fallback):
    for rule in theme.get("tokenColors", []):
        for scope in rule.get("scope", []):
            if scope == wanted or scope.startswith(wanted + "."):
                if rule.get("settings", {}).get("foreground"):
                    return rule["settings"]["foreground"]
    return fallback


def palette(data):
    t, theme = data["t"], data["theme"]
    fg = t["--foreground"]
    return {
        "keyword": scope_color(theme, "keyword", fg),
        "function": scope_color(theme, "entity.name.function", fg),
        "type": scope_color(theme, "entity.name.type", fg),
        "string": scope_color(theme, "string", fg),
        "comment": scope_color(theme, "comment", t["--muted-foreground"]),
        "fg": fg, "muted": t["--muted-foreground"],
    }


def code_lines(c, name='xuanmo'):
    return [
        [("import", c["keyword"]), (" { inkstone } ", c["fg"]),
         ("from", c["keyword"]), (" './palette'", c["string"])],
        [("// one palette, six themes", c["comment"])],
        [("const", c["keyword"]), (" theme = ", c["fg"]),
         ("defineTheme", c["function"]), ("({", c["muted"])],
        [("  name", c["fg"]), (":", c["muted"]), (f" '{name}'", c["string"]), (",", c["muted"])],
        [("  surface", c["type"]), (":", c["muted"]), (" ink", c["fg"]),
         (".surface", c["type"]), (".base", c["type"]), (",", c["muted"])],
        [("  action", c["type"]), (":", c["muted"]), (" ink", c["fg"]),
         (".action", c["type"]), (",", c["muted"])],
        [("  ansi", c["type"]), (":", c["muted"]), (" ink", c["fg"]),
         (".ansi", c["type"]), (",", c["muted"])],
        [("  charts", c["type"]), (":", c["muted"]),
         (" [ink.action, ink.string],", c["fg"])],
        [("  status", c["type"]), (":", c["muted"]),
         (" { error: ink.status.error },", c["fg"])],
        [("} satisfies Inkstone);", c["muted"])],
        [("", c["fg"])],
        [("export default", c["keyword"]), (" theme", c["fg"])],
        [("// six themes, one inkstone", c["comment"])],
    ]


def rr(d, box, radius, **kw):
    d.rounded_rectangle(box, radius=radius, **kw)


def text_w(d, s, f):
    return d.textbbox((0, 0), s, font=f)[2]


def draw_code(d, x, y, c, size=21, leading=34, name='xuanmo', limit=None):
    f = font("mono", size)
    for i, segments in enumerate(code_lines(c, name)[:limit]):
        cx = x
        for value, color in segments:
            if value:
                d.text((cx, y + i * leading), value, font=f, fill=color)
                cx += text_w(d, value, f)


def mini_window(d, data, x, y, w, h):
    """Small editor window used on the cover grid."""
    t, meta = data["t"], data["meta"]
    c = palette(data)
    rr(d, (x, y, x + w, y + h), 14, fill=t["--background"], outline=t["--border"], width=2)
    d.rounded_rectangle((x, y, x + w, y + 44), radius=14, fill=t["--card"])
    d.rectangle((x, y + 30, x + w, y + 44), fill=t["--card"])
    d.line((x, y + 44, x + w, y + 44), fill=t["--border"], width=2)
    for i, key in enumerate(("--chart-4", "--chart-3", "--chart-2")):
        cx = x + 24 + i * 22
        d.ellipse((cx - 6, y + 16, cx + 6, y + 28), fill=t[key])
    d.text((x + 96, y + 11), meta["zh"], font=font("serif", 21), fill=t["--foreground"])
    tw = text_w(d, meta["tone"], font("mono", 13))
    d.text((x + w - 18 - tw, y + 15), meta["tone"], font=font("mono", 13),
           fill=t["--primary"])
    # sidebar
    d.rectangle((x + 2, y + 46, x + 92, y + h - 2), fill=t["--sidebar"])
    rr(d, (x + 12, y + 60, x + 82, y + 88), 7, fill=t["--sidebar-accent"])
    for i in range(4):
        ry = y + 66 + i * 34
        d.rounded_rectangle((x + 20, ry, x + 32, ry + 12), radius=3,
                            fill=t["--sidebar-primary"])
        d.rounded_rectangle((x + 40, ry + 3, x + 74, ry + 9), radius=3,
                            fill=t["--sidebar-foreground"])
    draw_code(d, x + 112, y + 62, c, size=15, leading=24, name=meta['id'], limit=7)
    # terminal strip + ANSI dots
    ty = y + h - 52
    d.rectangle((x + 94, ty, x + w - 2, y + h - 2), fill=data["terminal"]["background"])
    d.line((x + 94, ty, x + w - 2, ty), fill=t["--border"], width=2)
    for i, slot in enumerate(ANSI):
        cx = x + 118 + i * 21
        d.ellipse((cx - 5, ty + 21, cx + 5, ty + 31), fill=data["terminal"][slot])


def seal(d, x, y, size, char="墨"):
    rr(d, (x, y, x + size, y + size), int(size * 0.16), fill="#c34435")
    f = font("serif", int(size * 0.62))
    bbox = d.textbbox((0, 0), char, font=f)
    d.text((x + (size - bbox[2]) / 2 - bbox[0], y + (size - bbox[3]) / 2 - bbox[1]),
           char, font=f, fill="#f7f4ed")


def cover(entries, width=1600, height=1000):
    s = width / 1600
    img = Image.new("RGB", (width, height), "#14131a")
    d = ImageDraw.Draw(img)
    # faint vertical rules on the brand side
    for i in range(1, 7):
        x = int(70 * s + i * 74 * s)
        d.line((x, 0, x, height), fill="#1d1c26", width=1)
    seal(d, int(76 * s), int(84 * s), int(92 * s))
    d.text((int(76 * s), int(216 * s)), "墨观", font=font("serif", int(148 * s)),
           fill="#e9e3d7")
    d.text((int(80 * s), int(392 * s)), "I N K S T O N E",
           font=font("sans_bold", int(40 * s)), fill="#d8574a")
    d.line((int(80 * s), int(468 * s), int(180 * s), int(468 * s)),
           fill="#c34435", width=max(2, int(5 * s)))
    d.text((int(80 * s), int(498 * s)), "六套中国色主题",
           font=font("serif", int(52 * s)), fill="#d4cec4")
    d.text((int(80 * s), int(576 * s)), "三浅 · 三深 · 界面与终端同一色板",
           font=font("sans", int(29 * s)), fill="#ada599")
    d.text((int(80 * s), int(632 * s)), "Six Chinese-colour themes for Orca,",
           font=font("sans", int(26 * s)), fill="#8b8597")
    d.text((int(80 * s), int(672 * s)), "each with a matching terminal palette.",
           font=font("sans", int(26 * s)), fill="#8b8597")
    pill_y = int(756 * s)
    rr(d, (int(80 * s), pill_y, int(520 * s), pill_y + int(58 * s)),
       int(29 * s), outline="#343240", width=max(2, int(2 * s)))
    d.text((int(108 * s), pill_y + int(13 * s)), "Orca 插件目录搜 “Inkstone”",
           font=font("sans", int(26 * s)), fill="#d4cec4")
    names = "玄墨 · 宣纸 · 沧海 · 青瓷"
    d.text((int(80 * s), int(880 * s)), names, font=font("serif_reg", int(30 * s)),
           fill="#8b8597")
    # 2x3 grid of theme windows on the right
    gx, gy = int(620 * s), int(64 * s)
    gw, gh = int(444 * s), int(276 * s)
    gap = int(28 * s)
    for i, data in enumerate(entries):
        x = gx + (i % 2) * (gw + gap)
        y = gy + (i // 2) * (gh + gap)
        mini_window(d, data, x, y, gw, gh)
    return img


def screenshot(data):
    meta, t, term = data["meta"], data["t"], data["terminal"]
    c = palette(data)
    img = Image.new("RGB", (1600, 1000), t["--background"])
    d = ImageDraw.Draw(img)
    # title bar
    d.rectangle((0, 0, 1600, 64), fill=t["--card"])
    d.line((0, 64, 1600, 64), fill=t["--border"], width=2)
    for i, key in enumerate(("--chart-4", "--chart-3", "--chart-2")):
        cx = 36 + i * 30
        d.ellipse((cx - 8, 24, cx + 8, 40), fill=t[key])
    d.text((140, 16), f"{meta['zh']}  {meta['en']}", font=font("serif", 28),
           fill=t["--foreground"])
    tag = meta["tag"]
    d.text((140 + text_w(d, f"{meta['zh']}  {meta['en']}  ", font("serif", 28)), 24),
           tag, font=font("sans", 21), fill=t["--muted-foreground"])
    tw = text_w(d, meta["tone"], font("mono", 17))
    d.text((1560 - tw, 22), meta["tone"], font=font("mono", 17), fill=t["--primary"])
    # sidebar
    d.rectangle((0, 66, 300, 1000), fill=t["--sidebar"])
    d.line((300, 66, 300, 1000), fill=t["--sidebar-border"], width=2)
    rr(d, (18, 92, 282, 146), 10, fill=t["--sidebar-accent"])
    rows = ["Spaces", "Agents", "Files", "Changes", "Terminal", "Settings"]
    for i, label in enumerate(rows):
        ry = 106 + i * 58
        rr(d, (36, ry, 56, ry + 20), 5, fill=t["--sidebar-primary"])
        d.text((72, ry - 2), label, font=font("sans", 23),
               fill=t["--sidebar-accent-foreground"] if i == 0
               else t["--sidebar-foreground"])
    seal(d, 36, 880, 64)
    d.text((116, 892), "墨观 Inkstone", font=font("serif", 26),
           fill=t["--sidebar-foreground"])
    # editor tabs + code
    d.rectangle((302, 66, 1600, 1000), fill=t["--editor-surface"])
    rr(d, (326, 82, 520, 126), 9, fill=t["--card"], outline=t["--border"], width=2)
    d.text((348, 92), "theme.ts", font=font("mono", 21), fill=t["--foreground"])
    d.text((552, 92), "palette.ts", font=font("mono", 21), fill=t["--muted-foreground"])
    d.text((740, 92), "ghostty", font=font("mono", 21), fill=t["--muted-foreground"])
    draw_code(d, 356, 168, c, size=25, leading=42, name=meta['id'])
    # palette rail
    rx = 1210
    d.line((rx - 36, 150, rx - 36, 700), fill=t["--border"], width=2)
    d.text((rx, 150), "PALETTE", font=font("mono", 17), fill=t["--primary"])
    swatches = [("background", t["--background"]), ("foreground", t["--foreground"]),
                ("primary", t["--primary"]), ("chart-2", t["--chart-2"]),
                ("chart-3", t["--chart-3"]), ("chart-4", t["--chart-4"]),
                ("chart-5", t["--chart-5"]), ("terminal", term["background"])]
    for i, (label, color) in enumerate(swatches):
        sy = 196 + i * 62
        rr(d, (rx, sy, rx + 44, sy + 44), 9, fill=color, outline=t["--border"], width=2)
        d.text((rx + 60, sy + 2), label, font=font("sans", 20), fill=t["--foreground"])
        d.text((rx + 60, sy + 26), color, font=font("mono", 16),
               fill=t["--muted-foreground"])
    # terminal
    d.rectangle((302, 742, 1600, 1000), fill=term["background"])
    d.line((302, 742, 1600, 742), fill=t["--border"], width=2)
    lines = [(f"$ inkstone --theme {meta['id']}", term["foreground"]),
             ("16 ANSI slots, one palette", term["green"]),
             (f"墨观 Inkstone · {meta['zh']}", term["cyan"])]
    for i, (label, color) in enumerate(lines):
        d.text((356, 772 + i * 40), label, font=font("sans", 23), fill=color)
    for i, slot in enumerate(ANSI):
        cx = 366 + i * 42
        d.ellipse((cx - 10, 912, cx + 10, 932), fill=term[slot])
    return img


def icon(entries):
    img = Image.new("RGB", (512, 512), "#14131a")
    d = ImageDraw.Draw(img)
    # light paper lower band, ink upper field
    d.rectangle((0, 356, 512, 512), fill="#f7f4ed")
    seal(d, 146, 96, 220)
    for i, data in enumerate(entries):
        cx = 106 + i * 60
        d.ellipse((cx - 17, 404, cx + 17, 438), fill=data["t"]["--primary"])
    d.text((256 - text_w(d, "INKSTONE", font("sans_bold", 30)) / 2, 458),
           "INKSTONE", font=font("sans_bold", 30), fill="#35322d")
    return img


def main():
    OUT.mkdir(exist_ok=True)
    entries = [load(m) for m in ORDER]
    written = []
    cover(entries).save(OUT / "cover.png", optimize=True)
    written.append("cover.png")
    icon(entries).save(OUT / "icon.png", optimize=True)
    written.append("icon.png")
    for data in entries:
        name = f"{data['meta']['id']}.png"
        screenshot(data).save(OUT / name, optimize=True)
        written.append(name)
    cover(entries).resize((1280, 800)).crop((0, 40, 1280, 680)).save(
        OUT / "social-preview.png", optimize=True)
    written.append("social-preview.png")
    for name in written:
        p = OUT / name
        with Image.open(p) as im:
            print(f"  ✓ images/{name}  {im.width}x{im.height}  {p.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
