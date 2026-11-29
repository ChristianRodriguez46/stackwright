"""Contrast ratios (WCAG 2.x) and OKLCH values for hex colors.

python3 colors.py "#f4f1fb:#0b0816" "#b4aacb:#211a3a"   # fg:bg pairs
python3 colors.py --oklch "#8f6bff" "#f59e4b"             # convert
"""
import math, sys

def channels(hex_color):
    h = hex_color.lstrip("#")
    return [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]

def linear(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

def luminance(hex_color):
    r, g, b = (linear(c) for c in channels(hex_color))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

def contrast(fg, bg):
    hi, lo = sorted((luminance(fg), luminance(bg)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)

def oklch(hex_color):
    r, g, b = (linear(c) for c in channels(hex_color))
    l = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b
    m = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    s = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
    l, m, s = (math.copysign(abs(x) ** (1 / 3), x) for x in (l, m, s))
    big_l = 0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s
    a = 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s
    b2 = 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s
    chroma, hue = math.hypot(a, b2), math.degrees(math.atan2(b2, a)) % 360
    return f"oklch({big_l:.3f} {chroma:.3f} {hue:.0f})"

if __name__ == "__main__":
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__.strip())
        sys.exit(0 if args else 2)
    if args[0] == "--oklch":
        for color in args[1:]:
            print(color, oklch(color))
    else:
        for pair in args:
            if pair.count(":") != 1:
                sys.exit(f"expected a fg:bg pair such as #f4f1fb:#0b0816, got: {pair}")
            fg, bg = pair.split(":")
            ratio = contrast(fg, bg)
            verdict = "text" if ratio >= 4.5 else "large text / UI only" if ratio >= 3 else "fails"
            print(f"{fg} on {bg}: {ratio:.2f}:1  {verdict}")
