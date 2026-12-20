#!/usr/bin/env python3
"""VoltageRx brand art: the Bolt-X monogram, the VRX wordmark, the boot animation and splash images.

Everything is drawn from plain SVG paths, so the output does not depend on installed fonts.
Usage: vrx_art.py logos OUT | vrx_art.py frames OUT W H | vrx_art.py splash OUT W H
"""
import math, os, sys

YELLOW_A, YELLOW_B = "#FFF06A", "#FEC400"   # VoltageOS yellow, lit to amber
VIOLET_A, VIOLET_B = "#B388FF", "#6A1BFF"   # the Remix stroke

# In a 512 box: the bar runs top-left to bottom-right, the bolt top-right to bottom-left.
BAR = ((122, 96), (390, 416))
BOLT = "M376 64 L226 274 L316 274 L136 448 L288 226 L198 226 Z"
CROSS = (262, 252)                          # where the bolt crosses the bar
BAR_LEN = math.dist(*BAR)

DEFS = f'''<defs>
  <linearGradient id="bolt" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{YELLOW_A}"/><stop offset="1" stop-color="{YELLOW_B}"/>
  </linearGradient>
  <linearGradient id="bar" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{VIOLET_A}"/><stop offset="1" stop-color="{VIOLET_B}"/>
  </linearGradient>
  <radialGradient id="flash"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></radialGradient>
  <filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="18"/></filter>
</defs>'''


def mark(mono=None, bar_drawn=1.0, bolt_drawn=1.0, glow=0.0):
    """The monogram in its 512 box. bar_drawn/bolt_drawn (0..1) draw the strokes in."""
    bar = mono or "url(#bar)"
    bolt = mono or "url(#bolt)"
    (x1, y1), (x2, y2) = BAR
    off = BAR_LEN * (1.0 - bar_drawn)
    out = []
    if bar_drawn > 0:
        out.append(f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{bar}" stroke-width="52" stroke-linecap="round" '
                   f'fill="none" stroke-dasharray="{BAR_LEN:.1f}" stroke-dashoffset="{off:.1f}"/>')
    if bolt_drawn > 0:
        # the bolt strikes from the top: clip it to a growing band
        h = 40 + 430 * bolt_drawn
        out.append(f'<clipPath id="strike"><rect x="0" y="0" width="512" height="{h:.1f}"/></clipPath><g clip-path="url(#strike)">')
        if glow > 0:
            out.append(f'<path d="{BOLT}" fill="{YELLOW_B}" filter="url(#glow)" opacity="{glow:.3f}"/>')
        if mono != "#000000":
            # a dark cut around the bolt, so the crossing reads as an X even in one colour
            out.append(f'<path d="{BOLT}" fill="none" stroke="#000" stroke-width="34" stroke-linejoin="round"/>')
        out.append(f'<path d="{BOLT}" fill="{bolt}" stroke="{bolt}" stroke-width="14" stroke-linejoin="round"/></g>')
    return "".join(out)


def wordmark(color, x, y, h, w=18, opacity=1.0):
    """V R X as slanted strokes, h tall, from (x, y)."""
    s = h / 100.0
    d = ("M8 8 L42 92 L76 8 "
         "M108 92 L108 8 L144 8 A23 23 0 0 1 144 54 L108 54 M136 54 L170 92 "
         "M202 8 L262 92 M262 8 L202 92")
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" '
            f'stroke-linejoin="round" opacity="{opacity:.3f}" transform="translate({x:.1f},{y:.1f}) skewX(-10) scale({s:.4f})"/>')

WORD_W = 270  # wordmark width at h=100, before scaling


def svg(w, h, body, bg=None):
    b = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{DEFS}{b}{body}</svg>\n'


def scene(w, h, bar=1.0, bolt=1.0, glow=0.0, flash=0.0, word=1.0, fade=1.0):
    """The stacked logo centred on a w x h black screen."""
    size = min(w, h) * 0.46                     # the mark's box
    word_h = size * 0.20
    gap = size * 0.10
    total = size + gap + word_h
    mx, my = (w - size) / 2, (h - total) / 2
    k = size / 512
    body = [f'<g opacity="{fade:.3f}">', f'<g transform="translate({mx:.1f},{my:.1f}) scale({k:.5f})">',
            mark(bar_drawn=bar, bolt_drawn=bolt, glow=glow)]
    if flash > 0:
        r = 60 + 220 * flash
        body.append(f'<circle cx="{CROSS[0]}" cy="{CROSS[1]}" r="{r:.1f}" fill="url(#flash)" opacity="{(1 - flash) * 0.9:.3f}"/>')
    body.append('</g>')
    if word > 0:
        ww = WORD_W * word_h / 100
        rise = (1 - word) * word_h * 0.4
        body.append(wordmark("#FFFFFF", (w - ww) / 2, my + size + gap + rise, word_h, 18, word))
    body.append('</g>')
    return svg(w, h, "".join(body), "#000000")


def wallpaper(w, h):
    """Default wallpaper: deep violet to black, soft violet and amber light, a faint mark."""
    size = min(w, h) * 0.92
    mx, my = (w - size) / 2, h * 0.60 - size / 2
    k = size / 512
    body = (
        '<defs>'
        '<linearGradient id="wbg" x1="0" y1="0" x2="0.35" y2="1">'
        '<stop offset="0" stop-color="#170A36"/><stop offset="0.5" stop-color="#0A0616"/>'
        '<stop offset="1" stop-color="#020104"/></linearGradient>'
        f'<radialGradient id="wviolet"><stop offset="0" stop-color="{VIOLET_B}" stop-opacity="0.45"/>'
        f'<stop offset="1" stop-color="{VIOLET_B}" stop-opacity="0"/></radialGradient>'
        f'<radialGradient id="wamber"><stop offset="0" stop-color="{YELLOW_B}" stop-opacity="0.09"/>'
        f'<stop offset="1" stop-color="{YELLOW_A}" stop-opacity="0"/></radialGradient>'
        '<filter id="wsoft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="3"/></filter>'
        '</defs>'
        f'<rect width="{w}" height="{h}" fill="url(#wbg)"/>'
        f'<ellipse cx="{w * 0.20:.1f}" cy="{h * 0.10:.1f}" rx="{w * 0.90:.1f}" ry="{h * 0.38:.1f}" fill="url(#wviolet)"/>'
        f'<ellipse cx="{w * 0.50:.1f}" cy="{h * 0.62:.1f}" rx="{size * 0.75:.1f}" ry="{size * 0.75:.1f}" fill="url(#wamber)"/>'
        f'<g opacity="0.13" filter="url(#wsoft)" transform="translate({mx:.1f},{my:.1f}) scale({k:.5f})">{mark(mono=VIOLET_A)}</g>'
    )
    return svg(w, h, body)


def ease_out(t): return 1 - (1 - t) ** 3
def ease_in_out(t): return 3 * t * t - 2 * t * t * t
def span(t, a, b): return min(1.0, max(0.0, (t - a) / (b - a)))

INTRO, LOOP, OUTRO = 72, 120, 24             # frames at 60 fps


def frames(out, w, h):
    parts = {"part0": [], "part1": [], "part2": []}
    for i in range(INTRO):
        t = i / (INTRO - 1)
        parts["part0"].append(scene(w, h,
                                    bar=ease_out(span(t, 0.0, 0.35)),
                                    bolt=ease_out(span(t, 0.30, 0.55)),
                                    flash=span(t, 0.52, 0.85) if t >= 0.52 else 0.0,
                                    word=ease_out(span(t, 0.62, 1.0)),
                                    glow=0.35 * span(t, 0.55, 1.0)))
    for i in range(LOOP):
        g = 0.40 + 0.45 * (0.5 - 0.5 * math.cos(2 * math.pi * i / LOOP))
        parts["part1"].append(scene(w, h, glow=g))
    for i in range(OUTRO):
        parts["part2"].append(scene(w, h, glow=0.35, fade=1 - ease_in_out(i / (OUTRO - 1))))
    for p, svgs in parts.items():
        os.makedirs(os.path.join(out, p), exist_ok=True)
        for n, text in enumerate(svgs):
            open(os.path.join(out, p, f"vrx_{n:05d}.svg"), "w").write(text)
    with open(os.path.join(out, "desc.txt"), "w") as f:
        f.write(f"{w} {h} 60\nc 1 0 part0 #000000\np 0 0 part1 #000000\nc 1 0 part2 #000000\n")


def logos(out):
    os.makedirs(out, exist_ok=True)
    def write(name, text): open(os.path.join(out, name), "w").write(text)
    write("vrx_mark.svg", svg(512, 512, mark()))
    write("vrx_mark_white.svg", svg(512, 512, mark("#FFFFFF")))
    write("vrx_mark_black.svg", svg(512, 512, mark("#000000")))
    write("vrx_lockup.svg", svg(1400, 512, mark() + wordmark("#FFFFFF", 600, 166, 180), "#000000"))
    write("vrx_stacked.svg", scene(1000, 1000))


if __name__ == "__main__":
    cmd, out = sys.argv[1], sys.argv[2]
    if cmd == "logos":
        logos(out)
    elif cmd == "frames":
        frames(out, int(sys.argv[3]), int(sys.argv[4]))
    elif cmd == "wallpaper":
        os.makedirs(out, exist_ok=True)
        w, h = int(sys.argv[3]), int(sys.argv[4])
        open(os.path.join(out, f"wallpaper_{w}x{h}.svg"), "w").write(wallpaper(w, h))
    elif cmd == "splash":
        os.makedirs(out, exist_ok=True)
        w, h = int(sys.argv[3]), int(sys.argv[4])
        open(os.path.join(out, f"splash_{w}x{h}.svg"), "w").write(scene(w, h, glow=0.35))
