#!/usr/bin/env node
/**
 * Render the theme preview figures used by README.md / README.en.md.
 *
 *   node tools/render-previews.mjs
 *
 * Reads only this repository's own theme files — `themes/inkstone-<id>.json`
 * and `terminal/inkstone-<id>.json` — so every colour in the figures is the
 * colour the plugin actually ships. Writes plain SVG, no dependencies, no
 * network, deterministic output.
 *
 * Output:
 *   docs/preview.svg                   3×2 swatch grid of all six themes
 *   docs/themes/inkstone-<id>.svg      one full card per theme
 */

import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = fileURLToPath(new URL("..", import.meta.url));

/** Display order, matching the README tables. */
const ORDER = [
  { id: "xuanmo", zh: "玄墨", en: "Xuanmo", tone: "DARK" },
  { id: "xuanmo-dimmed", zh: "玄墨 Dimmed", en: "Xuanmo Dimmed", tone: "DARK · DIMMED" },
  { id: "xuanzhi", zh: "宣纸", en: "Xuanzhi", tone: "LIGHT" },
  { id: "xuanzhi-dimmed", zh: "宣纸 Dimmed", en: "Xuanzhi Dimmed", tone: "LIGHT · DIMMED" },
  { id: "canghai", zh: "沧海", en: "Canghai", tone: "DARK" },
  { id: "qingci", zh: "青瓷", en: "Qingci", tone: "LIGHT" },
];

/** ANSI slots, in terminal order. */
const ANSI = [
  "black", "red", "green", "yellow", "blue", "magenta", "cyan", "white",
  "brightBlack", "brightRed", "brightGreen", "brightYellow",
  "brightBlue", "brightMagenta", "brightCyan", "brightWhite",
];

const SERIF = "Songti SC, Noto Serif SC, SimSun, serif";
const SANS = "Segoe UI, PingFang SC, Noto Sans SC, sans-serif";
const MONO = "JetBrains Mono, Cascadia Mono, Consolas, monospace";

const escapeXml = (value) =>
  String(value).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

function load(meta) {
  const theme = JSON.parse(
    readFileSync(join(ROOT, "themes", `inkstone-${meta.id}.json`), "utf8"),
  );
  const terminal = JSON.parse(
    readFileSync(join(ROOT, "terminal", `inkstone-${meta.id}.json`), "utf8"),
  ).terminal;
  return { theme, terminal, tokens: theme.tokens };
}

/** First foreground of a tokenColors rule whose scope matches `wanted`. */
function scopeColor(theme, wanted) {
  for (const rule of theme.tokenColors ?? []) {
    for (const scope of rule.scope ?? []) {
      if (scope === wanted || scope.startsWith(`${wanted}.`)) {
        if (rule.settings?.foreground) return rule.settings.foreground;
      }
    }
  }
  return null;
}

function textNode({ x, y, fill, size, family = SANS, anchor, spacing, weight, preserve }, body) {
  const attrs = [
    `x="${x}"`,
    `y="${y}"`,
    `font-family="${family}"`,
    `font-size="${size}"`,
    `fill="${fill}"`,
  ];
  if (anchor) attrs.push(`text-anchor="${anchor}"`);
  if (spacing) attrs.push(`letter-spacing="${spacing}"`);
  if (weight) attrs.push(`font-weight="${weight}"`);
  if (preserve) attrs.push(`xml:space="preserve"`);
  return `<text ${attrs.join(" ")}>${body}</text>`;
}

function rectNode({ x, y, w, h, fill, stroke, rx = 0, sw = 1 }) {
  const attrs = [`x="${x}"`, `y="${y}"`, `width="${w}"`, `height="${h}"`];
  if (rx) attrs.push(`rx="${rx}"`);
  attrs.push(`fill="${fill}"`);
  if (stroke) attrs.push(`stroke="${stroke}"`, `stroke-width="${sw}"`);
  return `<rect ${attrs.join(" ")}/>`;
}

/** Code sample, one entry per rendered line: [text, paletteKey] segments. */
function codeLines(c) {
  return [
    [["import", c.keyword], [" { inkstone } ", c.fg], ["from", c.keyword], [" './palette'", c.string]],
    [["// one palette, six themes", c.comment]],
    [["const", c.keyword], [" theme = ", c.fg], ["defineTheme", c.function], ["({", c.muted]],
    [["  name", c.fg], [":", c.muted], [" 'xuanmo'", c.string], [",", c.muted]],
    [["  surface", c.type], [":", c.muted], [" ink", c.fg], [".surface", c.type], [".base", c.type], [",", c.muted]],
    [["  action", c.type], [":", c.muted], [" ink", c.fg], [".action", c.type], [",", c.muted]],
    [["  ansi", c.type], [":", c.muted], [" ink", c.fg], [".ansi", c.type], [",", c.muted]],
    [["  accent", c.type], [":", c.muted], [" ink", c.fg], [".action", c.type], [",", c.muted]],
    [["  charts", c.type], [":", c.muted], [" [ink.action, ink.string],", c.fg]],
    [["  comment", c.type], [":", c.muted], [" ink.text.muted,", c.fg]],
    [["  status", c.type], [":", c.muted], [" { error: ink.status.error },", c.fg]],
    [["} satisfies Inkstone);", c.muted]],
    [["", c.fg]],
    [["export default", c.keyword], [" theme", c.fg]],
    [["// six themes, one inkstone", c.comment]],
  ];
}

/** Full 1200×760 card, shared by the per-theme pages. */
function cardInner(meta, data) {
  const { theme, terminal, tokens } = data;
  const t = (name, fallback) => tokens[name] ?? fallback;
  const c = {
    keyword: scopeColor(theme, "keyword") ?? t("--foreground", "#000"),
    function: scopeColor(theme, "entity.name.function") ?? t("--foreground", "#000"),
    type: scopeColor(theme, "entity.name.type") ?? t("--foreground", "#000"),
    string: scopeColor(theme, "string") ?? t("--foreground", "#000"),
    comment: scopeColor(theme, "comment") ?? t("--muted-foreground", "#888"),
    fg: t("--foreground", "#000"),
    muted: t("--muted-foreground", "#888"),
  };

  const parts = [];
  parts.push(rectNode({ x: 0, y: 0, w: 1200, h: 760, rx: 14, fill: t("--background", "#000"), stroke: t("--border", "#333") }));
  parts.push(rectNode({ x: 0, y: 0, w: 1200, h: 52, fill: t("--card", "#111") }));
  parts.push(`<line x1="0" y1="52" x2="1200" y2="52" stroke="${t("--border", "#333")}" stroke-width="1"/>`);

  for (const [index, color] of ["--chart-4", "--chart-3", "--chart-2"].entries()) {
    parts.push(`<circle cx="${28 + index * 24}" cy="26" r="6" fill="${t(color, "#555")}"/>`);
  }

  parts.push(
    textNode({ x: 104, y: 32, fill: c.fg, size: 16, family: SERIF },
      `${escapeXml(meta.zh)}<tspan dx="10" font-family="${SANS}" font-size="12" fill="${t("--muted-foreground", "#888")}">${escapeXml(meta.en)}</tspan>`),
  );
  parts.push(textNode({ x: 1172, y: 32, fill: t("--primary", "#fff"), size: 11, family: MONO, anchor: "end", spacing: 1 }, escapeXml(meta.tone)));

  parts.push(rectNode({ x: 0, y: 52, w: 240, h: 708, fill: t("--sidebar", "#151515") }));
  parts.push(`<line x1="240" y1="52" x2="240" y2="760" stroke="${t("--sidebar-border", "#333")}" stroke-width="1"/>`);
  parts.push(rectNode({ x: 12, y: 76, w: 216, h: 40, rx: 8, fill: t("--sidebar-accent", "#222") }));

  const rows = [
    { label: "Spaces", y: 90 },
    { label: "Agents", y: 134 },
    { label: "Files", y: 178 },
    { label: "Changes", y: 222 },
    { label: "Settings", y: 266 },
  ];
  rows.forEach((row, index) => {
    parts.push(rectNode({ x: 26, y: row.y + 2, w: 14, h: 14, rx: 3, fill: t("--sidebar-primary", "#fff") }));
    parts.push(textNode({
      x: 52,
      y: row.y + 6,
      fill: index === 0 ? t("--sidebar-accent-foreground", c.fg) : t("--sidebar-foreground", c.fg),
      size: 13,
    }, escapeXml(row.label)));
  });

  parts.push(rectNode({ x: 240, y: 52, w: 960, h: 548, fill: t("--editor-surface", "#000") }));
  parts.push(rectNode({ x: 256, y: 60, w: 150, h: 26, rx: 6, fill: t("--card", "#111") }));
  parts.push(textNode({ x: 270, y: 78, fill: c.fg, size: 12, family: MONO }, "theme.ts"));
  parts.push(textNode({ x: 436, y: 78, fill: c.muted, size: 12, family: MONO }, "palette.ts"));
  parts.push(textNode({ x: 560, y: 78, fill: c.muted, size: 12, family: MONO }, "ghostty"));

  codeLines(c).forEach((segments, index) => {
    const body = segments
      .map(([value, color]) => `<tspan fill="${color}">${escapeXml(value)}</tspan>`)
      .join("");
    parts.push(textNode({
      x: 272,
      y: 124 + index * 26,
      fill: c.fg,
      size: 12.5,
      family: MONO,
      preserve: true,
    }, body));
  });

  parts.push(rectNode({ x: 240, y: 600, w: 960, h: 160, fill: terminal.background }));
  parts.push(`<line x1="240" y1="600" x2="1200" y2="600" stroke="${t("--border", "#333")}" stroke-width="1"/>`);

  const prompts = [
    { y: 636, fill: terminal.foreground, label: `$ inkstone --theme ${meta.id}` },
    { y: 664, fill: terminal.green, label: "✓ 16 ANSI slots, one palette" },
    { y: 692, fill: terminal.cyan, label: `墨观 Inkstone · ${meta.zh}` },
  ];
  for (const prompt of prompts) {
    parts.push(textNode({ x: 272, y: prompt.y, fill: prompt.fill, size: 12.5, family: MONO, preserve: true }, escapeXml(prompt.label)));
  }

  ANSI.forEach((slot, index) => {
    parts.push(`<circle cx="${272 + index * 34}" cy="728" r="6.5" fill="${terminal[slot]}"/>`);
  });

  return parts.join("\n");
}

/** 500×260 summary card for the 3×2 overview. */
function miniCard(meta, data, x, y) {
  const { terminal, tokens } = data;
  const t = (name, fallback) => tokens[name] ?? fallback;
  const parts = [];
  parts.push(rectNode({ x, y, w: 500, h: 260, rx: 12, fill: t("--background", "#000"), stroke: t("--border", "#333") }));
  parts.push(
    textNode({ x: x + 20, y: y + 34, fill: t("--foreground", "#000"), size: 15, family: SERIF },
      `${escapeXml(meta.zh)}<tspan dx="8" font-family="${SANS}" font-size="11" fill="${t("--muted-foreground", "#888")}">${escapeXml(meta.en)}</tspan>`),
  );
  parts.push(textNode({ x: x + 480, y: y + 34, fill: t("--primary", "#fff"), size: 10, family: MONO, anchor: "end", spacing: 0.6 }, escapeXml(meta.tone)));

  ["--editor-surface", "--foreground", "--chart-4", "--chart-2", "--primary"].forEach((token, index) => {
    parts.push(rectNode({ x: x + 20, y: y + 58 + index * 15, w: 180, h: 8, rx: 4, fill: t(token, "#555") }));
  });

  parts.push(rectNode({ x: x + 300, y: y + 58, w: 180, h: 132, rx: 8, fill: terminal.background, stroke: t("--border", "#333") }));
  [terminal.green, terminal.foreground, terminal.cyan].forEach((color, index) => {
    parts.push(rectNode({ x: x + 312, y: y + 76 + index * 20, w: 140, h: 6, rx: 3, fill: color }));
  });

  ANSI.forEach((slot, index) => {
    const row = index < 8 ? 0 : 1;
    const col = index % 8;
    parts.push(`<circle cx="${x + 20 + col * 16}" cy="${y + 150 + row * 20}" r="4" fill="${terminal[slot]}"/>`);
  });

  return parts.join("\n");
}

function themePage(meta, data) {
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 760" role="img" aria-label="墨观 ${escapeXml(meta.zh)} ${escapeXml(meta.en)}">
${cardInner(meta, data)}
</svg>
`;
}

function overviewPage(entries) {
  const heading = [
    textNode({ x: 64, y: 64, fill: "#e9e3d7", size: 30, family: SERIF }, "墨观 Inkstone"),
    textNode({ x: 64, y: 92, fill: "#8f8899", size: 14 }, "六套中国传统色 · Orca 界面与终端"),
  ].join("\n");

  const cards = entries
    .map(({ meta, data }, index) => {
      const x = 64 + (index % 3) * 526;
      const y = 124 + Math.floor(index / 3) * 288;
      return miniCard(meta, data, x, y);
    })
    .join("\n");

  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1680 708" role="img" aria-label="墨观 Inkstone 六套主题一览">
${rectNode({ x: 0, y: 0, w: 1680, h: 708, fill: "#0e0d13" })}
${heading}
${cards}
</svg>
`;
}

const written = [];
const entries = [];

for (const meta of ORDER) {
  const data = load(meta);
  entries.push({ meta, data });

  const themePath = join(ROOT, "docs", "themes", `inkstone-${meta.id}.svg`);
  mkdirSync(dirname(themePath), { recursive: true });
  writeFileSync(themePath, themePage(meta, data), "utf8");
  written.push(themePath);
}

const overviewPath = join(ROOT, "docs", "preview.svg");
mkdirSync(dirname(overviewPath), { recursive: true });
writeFileSync(overviewPath, overviewPage(entries), "utf8");
written.push(overviewPath);

for (const file of written) console.log(`  ✓ ${file.slice(ROOT.length).replace(/\\/g, "/")}`);
