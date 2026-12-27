#!/usr/bin/env python3
"""Offline sRGB palette proof. Input JSON, optional self-contained HTML. Python 3.9+."""
import argparse
import html
import json
import math
import re
import sys
from pathlib import Path


def describe(value):
    if not isinstance(value, str) or not re.fullmatch(r"#[0-9a-fA-F]{6}", value):
        raise ValueError(f"Expected opaque sRGB #RRGGBB, got {value!r}")
    rgb = [int(value[i:i+2], 16) for i in (1, 3, 5)]
    def linear(u):
        u /= 255.0
        return u / 12.92 if u <= 0.04045 else ((u + 0.055) / 1.055)**2.4
    r, g, b = map(linear, rgb)
    y = .2126*r + .7152*g + .0722*b
    l = (.4122214708*r + .5363325363*g + .0514459929*b)**(1/3)
    m = (.2119034982*r + .6806995451*g + .1073969566*b)**(1/3)
    s = (.0883024619*r + .2817188376*g + .6299787005*b)**(1/3)
    light = .2104542553*l + .793617785*m - .0040720468*s
    a = 1.9779984951*l - 2.428592205*m + .4505937099*s
    bb = .0259040371*l + .7827717662*m - .808675766*s
    chroma = math.hypot(a, bb)
    hue = (math.degrees(math.atan2(bb, a)) % 360) if chroma > 1e-5 else None
    return dict(hex=value.upper(), rgb=rgb, luminance=y, oklch=[round(light, 4),
                round(chroma, 4), None if hue is None else round(hue, 1)])


def check(data):
    if not isinstance(data, dict) or not isinstance(data.get("colors"), dict):
        raise ValueError("Provide a colors object")
    colors = {key: describe(value) for key, value in data["colors"].items()}
    if len(colors) < 2 or any(not key.strip() for key in colors):
        raise ValueError("Supply at least two named colors")
    tests = data.get("pairs")
    if not isinstance(tests, list) or not tests:
        raise ValueError("List real foreground/background pairs and roles")
    rows = []
    for item in tests:
        if not isinstance(item, list) or len(item) != 3:
            raise ValueError("Pair must be [foreground, background, text|large|ui]")
        fg, bg, use = item
        threshold = {"text": 4.5, "large": 3, "ui": 3}[use]
        low, high = sorted(colors[k]["luminance"] for k in (fg, bg))
        ratio = (high + .05) / (low + .05)
        rows.append(dict(fg=fg, bg=bg, use=use, ratio=ratio, minimum=threshold, passed=ratio >= threshold))
    return dict(colors=colors, pairs=rows, passed=all(row["passed"] for row in rows))


def board(result):
    esc = html.escape
    cards = []
    for name, c in result["colors"].items():
        swatch = c["hex"]
        cards.append(f'<article><div style="background:{swatch}"></div><b dir="auto">{esc(name)}</b> '
                     f'{swatch}<br>RGB {" / ".join(map(str,c["rgb"]))}<br>OKLCH '
                     f'{" / ".join("–" if x is None else str(x) for x in c["oklch"])}</article>')
    rows = []
    for pair in result["pairs"]:
        a, b = pair["fg"], pair["bg"]
        fg, bg = result["colors"][a]["hex"], result["colors"][b]["hex"]
        label = "PASS" if pair["passed"] else "REVISE"
        ratio = math.floor(pair["ratio"]*100)/100
        rows.append(f'<p><span style="color:{fg};background:{bg}">Sample · عيّنة</span> '
                    f'<bdi>{esc(a)}</bdi> / <bdi>{esc(b)}</bdi> · {pair["use"]} · {ratio:.2f}∶1 '
                    f' (≥ {pair["minimum"]}) <strong>{label}</strong></p>')
    return ('''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Palette proof</title><style>body{font:16px/1.65 system-ui;margin:5%;color:#232623;background:#faf9f5}
main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(16rem,100%),1fr));gap:18px}
div{height:8rem;border:1px solid #8886;margin-bottom:8px}span{display:inline-block;padding:.6rem 1.4rem;margin:.2rem .6rem .2rem 0}
p{border-block-end:1px solid #7774;padding-bottom:1rem}*{print-color-adjust:exact;overflow-wrap:anywhere}</style>
<h1>Palette proof · اختبار الألوان</h1><main>''' + "".join(cards) + "</main><h2>Pairs · التباين</h2>" +
            "".join(rows) + "<small>Opaque sRGB only. Ratios truncated for display. Verify the rendered context.</small></html>")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("palette", type=Path)
    parser.add_argument("--html", type=Path)
    args = parser.parse_args()
    try:
        result = check(json.loads(args.palette.read_text(encoding="utf-8-sig")))
        if args.html:
            if args.html.suffix.lower() != ".html" or args.html.resolve() == args.palette.resolve():
                raise ValueError("Select a separate .html file")
            with args.html.open("x", encoding="utf-8") as target:
                target.write(board(result))
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if result["passed"] else 1
    except (OSError, ValueError, TypeError, KeyError) as err:
        parser.error(str(err))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())
