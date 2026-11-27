"""Dominant colors and accent hues per reference. NEEDS PILLOW (pip install pillow).
No Pillow? Use palette.mjs, which needs only ffmpeg and Node.

python3 -I sample_palette.py <folder of key frames>
Key frames are PNGs named <reference>-<n>.png (orchard-1.png, orchard-2.png).
"""
import colorsys, sys
from collections import defaultdict
from pathlib import Path
from PIL import Image

def hex_of(rgb):
    return "#%02x%02x%02x" % tuple(int(v) for v in rgb)

groups = defaultdict(list)
for path in sorted(Path(sys.argv[1]).glob("*.png")):
    groups[path.stem.rsplit("-", 1)[0]].append(path)

for name, paths in groups.items():
    dominant, hues, total = defaultdict(float), defaultdict(list), 0
    for path in paths:
        image = Image.open(path).convert("RGB").resize((160, 100))
        quantized = image.quantize(colors=8, method=Image.Quantize.MEDIANCUT)
        palette = quantized.getpalette()
        for count, index in quantized.getcolors():
            dominant[hex_of(palette[index * 3:index * 3 + 3])] += count
        raw = image.tobytes()
        for i in range(0, len(raw), 3):
            r, g, b = raw[i], raw[i + 1], raw[i + 2]
            total += 1
            h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
            if s > 0.45 and v > 0.35:
                hues[int(h * 12) % 12].append((r, g, b))
    pixels = sum(dominant.values())
    top = sorted(dominant.items(), key=lambda kv: -kv[1])[:6]
    accents = []
    for bucket in sorted(hues.values(), key=len, reverse=True)[:4]:
        if len(bucket) / total >= 0.0015:
            median = [sorted(channel)[len(bucket) // 2] for channel in zip(*bucket)]
            accents.append(f"{hex_of(median)} ({len(bucket) / total:.1%})")
    print(name)
    print("  dominant:", ", ".join(f"{c} {n / pixels:.0%}" for c, n in top))
    print("  accents: ", ", ".join(accents) or "none")
