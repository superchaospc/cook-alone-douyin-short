#!/usr/bin/env python3
"""Render the transparent WAYNE COOK ALONE watermark at final overlay size."""

import argparse
import math
import re
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ASSETS = Path(__file__).resolve().parents[1] / "assets"
SCALE = 2
CREAM = (255, 248, 232)
YELLOW = (255, 211, 41)


def render_ink(text, accent_word, font_path):
    font = ImageFont.truetype(str(font_path), 77 * SCALE)
    stroke = SCALE
    left, top, right, bottom = font.getbbox(text, stroke_width=stroke)
    tile = Image.new("RGBA", (right - left, bottom - top))
    draw = ImageDraw.Draw(tile)
    draw.text((-left, -top), text, font=font, fill=CREAM,
              stroke_width=stroke, stroke_fill=(36, 32, 28))
    if accent_word:
        pattern = r"(?<!\w)" + re.escape(accent_word) + r"(?!\w)"
        for match in re.finditer(pattern, text):
            x = font.getlength(text[:match.start()]) - left
            draw.text((x, -top), match.group(), font=font, fill=YELLOW)
    bounds = tile.getchannel("A").getbbox()
    if bounds is None:
        raise ValueError("Text must contain visible glyphs")
    return tile.crop(bounds)


def watermark(text, accent_word, font_path, opacity, gap):
    ink = render_ink(text, accent_word, font_path)
    rule = 2 * SCALE
    padding = 12 * SCALE
    # Use an even output width so the mark centers on a 1080-pixel frame.
    width = math.ceil((ink.width + 2 * padding) / (2 * SCALE)) * 2 * SCALE
    height = math.ceil((ink.height + 2 * (padding + gap * SCALE + rule)) / SCALE) * SCALE
    layer = Image.new("RGBA", (width, height))
    ink_left = (width - ink.width) // 2
    ink_top = (height - ink.height) // 2
    layer.alpha_composite(ink, (ink_left, ink_top))

    # Pillow's bbox ends are exclusive, but rectangle endpoints are inclusive.
    ink_bottom = ink_top + ink.height
    upper_end = ink_top - gap * SCALE - 1
    lower_start = ink_bottom + gap * SCALE
    draw = ImageDraw.Draw(layer)
    x0, x1 = ink_left, width - 1 - ink_left
    draw.rectangle((x0, upper_end - rule + 1, x1, upper_end), fill="white")
    draw.rectangle((x0, lower_start, x1, lower_start + rule - 1), fill="white")
    # Mirror the two halves around the exact canvas midline, including even widths.
    # The diamond hangs from the bottom rule, leaving the inner gap intact.
    for dy in range(9 * SCALE):
        half_width = min(dy + 1, 9 * SCALE - dy)
        draw.line((width // 2 - half_width, lower_start + dy,
                   width // 2 + half_width - 1, lower_start + dy), fill=YELLOW)
    result = layer.resize((width // SCALE, height // SCALE), Image.Resampling.LANCZOS)
    # Lanczos rings outside hard edges. Keep exactly the specified number of
    # truly transparent scanlines on both sides, including after PNG decoding.
    upper_edge = ink_top // SCALE
    lower_edge = math.ceil(ink_bottom / SCALE)
    for start in (upper_edge - gap, lower_edge):
        result.paste((0, 0, 0, 0), (0, start, result.width, start + gap))
    result.putalpha(result.getchannel("A").point([round(a * opacity) for a in range(256)]))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--text", default="WAYNE COOK ALONE", help="Watermark text")
    parser.add_argument("--accent-word", default="ALONE", help="Whole word to color yellow")
    parser.add_argument("--font", type=Path, default=ASSETS / "Anton-Regular.ttf",
                        help="TrueType font (default: bundled Anton)")
    parser.add_argument("--output", type=Path, default=ASSETS / "wayne-cook-alone-watermark.png",
                        help="Output PNG (default: bundled watermark path)")
    parser.add_argument("--opacity", type=float, default=0.80, help="Overall alpha, 0 to 1")
    parser.add_argument("--gap", type=int, default=13, help="Gap inside each rule in output pixels")
    args = parser.parse_args()
    if not 0 <= args.opacity <= 1 or args.gap < 0:
        parser.error("Opacity must be in [0, 1] and gap must be nonnegative")
    if not args.text.strip() or len(args.text.splitlines()) != 1 or "\n" in args.text or "\r" in args.text:
        parser.error("Provide a single visible line of text")
    try:
        result = watermark(args.text, args.accent_word, args.font, args.opacity, args.gap)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        result.save(args.output, format="PNG")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(f"{args.output} ({result.width} x {result.height}, RGBA)")


if __name__ == "__main__":
    main()
