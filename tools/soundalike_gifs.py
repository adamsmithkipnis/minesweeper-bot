"""Draw the branded soundalike animations: a tile opens, the joke plays.

    .venv/bin/python tools/soundalike_gifs.py [--out assets/gifs] [K9 C4 ...]

Each GIF is built from renderer.py's own bevel, smiley, mine and font, so it
looks like it fell out of a board post rather than merely resembling one.
They are meant to travel: a GIF that gets shared outside the game carries
the account's handle on every frame and ends on a card saying where the game
is. The joke comes first and the card is short, because a GIF that reads as
an advert is a GIF nobody shares.

Every frame is drawn from the frame number alone — no randomness — so the
same code always produces the same file.
"""

from __future__ import annotations

import argparse
import math
import os
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import renderer  # noqa: E402

HANDLE = "@playminesweeper.bsky.social"

W = H = 480
FRAME_MS = 80
OUTER = 8
HEADER = (OUTER + 6, OUTER + 6, W - OUTER - 6, OUTER + 74)
STAGE = (OUTER + 6, HEADER[3] + 10, W - OUTER - 6, H - OUTER - 40)
SW, SH = STAGE[2] - STAGE[0], STAGE[3] - STAGE[1]

INTRO = 10          # the tile waits, pulsing, so the square name lands first
PRESS = 3           # pressed in
GAG = 36            # the joke
CARD = 16           # where to play
CARD_HOLD_MS = 1600

FACE = renderer.FACE
BLACK = renderer.TEXT
RED = renderer.LED_ON
YELLOW = renderer.YELLOW
WHITE = "#FFFFFF"
ORANGE = "#FF8C1A"
BROWN = "#A0612A"
BROWN_DARK = "#6B3E17"
TAN = "#E8C39A"
COCOA = "#5A3214"
SMOKE = "#9A9A9A"


def font(size):
    return renderer._font(size)


def ease(t):
    """0..1 in, 0..1 out, slow at both ends."""
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def outlined(draw, xy, text, size, fill=WHITE, anchor="mm", stroke=4):
    draw.text(xy, text, font=font(size), fill=fill, anchor=anchor,
              stroke_width=stroke, stroke_fill=BLACK)


def bubble(draw, cx, cy, text, size, fill=WHITE, ink=BLACK, tail=None):
    """A speech bubble sized to its text. `tail` is the point it speaks from."""
    f = font(size)
    x0, y0, x1, y1 = draw.textbbox((cx, cy), text, font=f, anchor="mm")
    box = (x0 - 14, y0 - 10, x1 + 14, y1 + 10)
    if tail:
        base = cx
        draw.polygon([(base - 10, box[3] - 2), (base + 10, box[3] - 2), tail],
                     fill=fill, outline=BLACK)
    draw.rounded_rectangle(box, radius=12, fill=fill, outline=BLACK, width=3)
    draw.text((cx, cy), text, font=f, fill=ink, anchor="mm")


# ---------------------------------------------------------------------------
# The frame around every animation
# ---------------------------------------------------------------------------

def frame_chrome(square: str, mood: str = "neutral") -> Image.Image:
    img = Image.new("RGB", (W, H), FACE)
    draw = ImageDraw.Draw(img)
    renderer._bevel(draw, (0, 0, W - 1, H - 1), OUTER, raised=True)
    # Header: the square's name where the mine counter would be, smiley right.
    draw.rectangle(HEADER, fill=FACE)
    renderer._bevel(draw, HEADER, 3, raised=False)
    label = (HEADER[0] + 12, HEADER[1] + 10, HEADER[0] + 150, HEADER[3] - 10)
    draw.rectangle(label, fill=renderer.LED_BG)
    draw.text(((label[0] + label[2]) / 2, (label[1] + label[3]) / 2), square,
              font=font(44), fill=RED, anchor="mm")
    face = (HEADER[2] - 64, HEADER[1] + 8, HEADER[2] - 12, HEADER[3] - 8)
    renderer._smiley(draw, face, mood)
    # Stage well.
    renderer._bevel(draw, (STAGE[0] - 4, STAGE[1] - 4, STAGE[2] + 3, STAGE[3] + 3),
                    4, raised=False)
    # The handle on every frame: whoever ends up with this GIF can find us.
    draw.text((W / 2, H - OUTER - 19), HANDLE, font=font(20), fill=BLACK,
              anchor="mm")
    return img


def tile_grid(stage: Image.Image, pressed: bool, pulse: float, opened: float = 0):
    """Five by three tiles, the middle one ours."""
    draw = ImageDraw.Draw(stage)
    size = 80
    cols, rows = 5, 3
    gx = (SW - cols * size) // 2
    gy = (SH - rows * size) // 2
    for r in range(rows):
        for c in range(cols):
            box = (gx + c * size, gy + r * size,
                   gx + (c + 1) * size - 1, gy + (r + 1) * size - 1)
            ours = (r, c) == (1, 2)
            if ours and pressed:
                draw.rectangle(box, fill=FACE, outline=renderer.GRID_LINE)
                continue
            draw.rectangle(box, fill=FACE)
            renderer._bevel(draw, box, 6, raised=True)
            if ours and pulse:
                inset = 6
                draw.rectangle((box[0] + inset, box[1] + inset,
                                box[2] - inset, box[3] - inset),
                               outline=renderer.HIGHLIGHT,
                               width=max(1, int(4 * pulse)))
    return draw


def open_stage() -> Image.Image:
    stage = Image.new("RGB", (SW, SH), FACE)
    draw = ImageDraw.Draw(stage)
    step = 80
    for x in range(0, SW, step):
        draw.line((x, 0, x, SH), fill=renderer.GRID_LINE)
    for y in range(0, SH, step):
        draw.line((0, y, SW, y), fill=renderer.GRID_LINE)
    return stage


# ---------------------------------------------------------------------------
# The jokes. Each draws onto a fresh open stage for t in 0..1.
# ---------------------------------------------------------------------------

def gag_k9(stage, t, i):
    """A floppy-eared hound: long muzzle, big nose, tongue out between barks."""
    draw = ImageDraw.Draw(stage)
    cx = SW / 2
    rise = ease(t / 0.25)
    cy = SH + 140 - rise * (SH / 2 + 110)      # pops up out of the tile
    barking = t > 0.3 and (i // 3) % 2 == 0
    lift = -6 if barking else 0                # the head jerks up on a bark
    cy += lift
    # Head.
    draw.ellipse((cx - 72, cy - 86, cx + 72, cy + 56), fill=BROWN,
                 outline=BLACK, width=3)
    # Muzzle, sticking out below the head.
    draw.ellipse((cx - 52, cy - 4, cx + 52, cy + 78), fill=TAN,
                 outline=BLACK, width=3)
    # Long droopy ears over the sides of the head, swinging.
    swing = 5 * math.sin(i * 0.9) if t > 0.25 else 0
    for side in (-1, 1):
        ear = [(cx + side * 50, cy - 80),
               (cx + side * 96 + side * swing, cy - 40),
               (cx + side * 100 + side * swing, cy + 40),
               (cx + side * 80 + side * swing, cy + 62),
               (cx + side * 58, cy + 30),
               (cx + side * 48, cy - 40)]
        draw.polygon(ear, fill=BROWN_DARK, outline=BLACK)
        draw.line(ear + [ear[0]], fill=BLACK, width=3, joint="curve")
    # Eyes with brows.
    for side in (-1, 1):
        ex, ey = cx + side * 30, cy - 30
        draw.ellipse((ex - 11, ey - 11, ex + 11, ey + 11), fill=BLACK)
        draw.ellipse((ex - 5, ey - 7, ex + 1, ey - 1), fill=WHITE)
        draw.arc((ex - 16, ey - 28, ex + 16, ey - 8), 200, 340, fill=BLACK,
                 width=4)
    # Nose and mouth.
    draw.ellipse((cx - 22, cy + 4, cx + 22, cy + 32), fill=BLACK)
    draw.ellipse((cx - 12, cy + 8, cx - 2, cy + 15), fill="#555555")
    draw.line((cx, cy + 30, cx, cy + 46), fill=BLACK, width=3)
    if barking:
        draw.chord((cx - 34, cy + 30, cx + 34, cy + 92), 0, 180,
                   fill="#7B1E1E", outline=BLACK, width=3)
        draw.chord((cx - 18, cy + 58, cx + 18, cy + 88), 0, 180,
                   fill="#FF7A9A")
    else:
        for side in (-1, 1):
            draw.arc((cx - 2 + min(side, 0) * 24, cy + 32,
                      cx + 2 + max(side, 0) * 24, cy + 56),
                     0 if side > 0 else 0, 180, fill=BLACK, width=3)
        # Tongue, panting.
        pant = 4 * math.sin(i * 1.3)
        draw.rounded_rectangle((cx - 13, cy + 46, cx + 13, cy + 80 + pant),
                               radius=12, fill="#FF7A9A", outline=BLACK,
                               width=3)
        draw.line((cx, cy + 52, cx, cy + 70 + pant), fill="#D9506F", width=2)
    # Barks, alternating sides, each one bigger than the last.
    if t > 0.3:
        n = int((t - 0.3) / 0.7 * 4)
        side = -1 if n % 2 == 0 else 1
        size = 40 + 4 * n
        outlined(draw, (cx + side * 118, 56 + 8 * (n % 2)), "WOOF!", size,
                 fill=YELLOW)


def gag_c4(stage, t, i):
    draw = ImageDraw.Draw(stage)
    cx, cy = SW / 2, SH / 2 + 20
    if t < 0.5:
        size = 200
        renderer._draw_mine(draw, (cx - size / 2, cy - size / 2,
                                   cx + size / 2, cy + size / 2))
        # The fuse, burning down towards the mine.
        start = (cx + 40, cy - 120)
        end = (cx + 12, cy - 40)
        burn = ease(t / 0.5)
        tip = (start[0] + (end[0] - start[0]) * burn,
               start[1] + (end[1] - start[1]) * burn)
        draw.line((tip, end), fill="#7A5A2E", width=7)
        for k in range(8):
            a = k * math.pi / 4 + i * 0.5
            length = 16 + 8 * ((i + k) % 2)
            draw.line((tip[0], tip[1], tip[0] + math.cos(a) * length,
                       tip[1] + math.sin(a) * length),
                      fill=YELLOW if k % 2 else ORANGE, width=4)
        outlined(draw, (cx, 34), "handle with care…", 30)
    elif t < 0.78:
        grow = ease((t - 0.5) / 0.12)
        for scale, colour in ((1.0, RED), (0.72, ORANGE), (0.45, YELLOW)):
            pts = []
            for k in range(24):
                a = k * math.pi / 12 + 0.1 * math.sin(i)
                rr = (170 if k % 2 == 0 else 95) * scale * grow
                pts.append((cx + math.cos(a) * rr, cy - 20 + math.sin(a) * rr))
            draw.polygon(pts, fill=colour, outline=BLACK)
        outlined(draw, (cx, cy - 20), "KABOOM!", int(30 + 34 * grow),
                 fill=WHITE, stroke=5)
    else:
        clear = ease((t - 0.78) / 0.22)
        for k, (ox, oy) in enumerate(((-90, -40), (80, -60), (-30, 50),
                                      (100, 40), (-120, 60))):
            rr = 70 * (1 - clear) + 10
            draw.ellipse((cx + ox - rr, cy + oy - rr - 20, cx + ox + rr,
                          cy + oy + rr - 20), fill=SMOKE)
        face = 130
        renderer._smiley(draw, (cx - face / 2, cy - face / 2 - 20,
                                cx + face / 2, cy + face / 2 - 20), "cool")
        if clear > 0.4:
            outlined(draw, (cx, SH - 34), "…phew.", 34)


def gag_r2(stage, t, i):
    """Our own droid — a walking tile with an LED eye, not anybody else's."""
    draw = ImageDraw.Draw(stage)
    sway = math.sin(i * 0.55) * 26
    cx, base = SW / 2 + sway, SH - 18
    bw, bh = 120, 120
    body = (cx - bw / 2, base - bh, cx + bw / 2, base)
    # Legs.
    for side in (-1, 1):
        lx = cx + side * (bw / 2 + 6)
        draw.rectangle((lx - 10, base - 90, lx + 10, base), fill=FACE,
                       outline=BLACK, width=2)
        draw.polygon([(lx - 18, base), (lx + 18, base), (lx + 10, base - 14),
                      (lx - 10, base - 14)], fill=renderer.BEVEL_DARK,
                     outline=BLACK)
    draw.rectangle(body, fill=FACE)
    renderer._bevel(draw, body, 6, raised=True)
    draw.rectangle(body, outline=BLACK, width=2)
    # Three LED digits on the chest, counting.
    renderer._counter(draw, (cx - 42, base - 74, cx + 42, base - 34),
                      (i * 7) % 1000)
    # Dome with a turning eye.
    dome = (cx - bw / 2, base - bh - bw / 2, cx + bw / 2, base - bh + bw / 2)
    draw.pieslice(dome, 180, 360, fill="#D8D8D8", outline=BLACK, width=3)
    look = math.sin(i * 0.35) * 30
    ey = base - bh - 28
    draw.ellipse((cx + look - 13, ey - 13, cx + look + 13, ey + 13),
                 fill=renderer.LED_BG, outline=BLACK, width=2)
    if (i // 2) % 3:
        draw.ellipse((cx + look - 7, ey - 7, cx + look + 7, ey + 7), fill=RED)
    # Beeps.
    words = ["BEEP", "BOOP", "BEEP", "BEEP-BOOP"]
    n = int(t * len(words)) % len(words)
    side = -1 if n % 2 == 0 else 1
    bubble(draw, SW / 2 + side * 110, 42, words[n], 30, fill=renderer.LED_BG,
           ink=RED)


def gag_t2(stage, t, i):
    draw = ImageDraw.Draw(stage)
    face = 150
    cy = SH / 2 + 20
    if t < 0.45:
        cx = SW / 2
    elif t < 0.72:
        cx = SW / 2 + ease((t - 0.45) / 0.27) * (SW / 2 + face)
    else:
        # Peeks back in from the right edge.
        cx = SW + face * 0.5 - ease((t - 0.72) / 0.12) * face * 0.55
    renderer._smiley(draw, (cx - face / 2, cy - face / 2, cx + face / 2,
                            cy + face / 2), "cool")
    if t < 0.45:
        bubble(draw, SW / 2, 44, "I'll be back.", 34,
               tail=(SW / 2 - 20, cy - face / 2 + 6))
    elif t > 0.84:
        outlined(draw, (SW / 2 - 40, cy), "…told you.", 40)


def gag_m8(stage, t, i):
    draw = ImageDraw.Draw(stage)
    meet = ease(t / 0.4)
    cy = SH / 2 + 30
    gap = 210 - meet * 150 if t < 0.4 else 62
    clink = t > 0.4
    for side in (-1, 1):
        mx = SW / 2 + side * gap
        tilt = -side * 10 if clink else 0
        mug = (mx - 55, cy - 70 + tilt, mx + 55, cy + 70 + tilt)
        hx = mug[2] if side > 0 else mug[0]
        draw.arc((hx - 34, cy - 40 + tilt, hx + 34, cy + 30 + tilt),
                 -90 if side > 0 else 90, 90 if side > 0 else 270,
                 fill=BLACK, width=14)
        draw.arc((hx - 34, cy - 40 + tilt, hx + 34, cy + 30 + tilt),
                 -90 if side > 0 else 90, 90 if side > 0 else 270,
                 fill=renderer.HIGHLIGHT, width=8)
        draw.rounded_rectangle(mug, radius=10, fill=renderer.HIGHLIGHT,
                               outline=BLACK, width=3)
        draw.ellipse((mug[0] + 4, mug[1] - 12, mug[2] - 4, mug[1] + 14),
                     fill=COCOA, outline=BLACK, width=3)
        for k in range(3):                     # marshmallows
            draw.rounded_rectangle((mug[0] + 18 + k * 24, mug[1] - 8,
                                    mug[0] + 36 + k * 24, mug[1] + 6),
                                   radius=3, fill=WHITE, outline=BLACK)
        # "M" on one mug, "8" on the other, so together they read M8.
        digit = "M" if side < 0 else "8"
        colour = renderer.NUMBER_COLORS[1 if side < 0 else 8]
        draw.text((mx, cy + 14 + tilt), digit, font=font(64),
                  fill=WHITE if side > 0 else YELLOW, anchor="mm",
                  stroke_width=3, stroke_fill=colour)
        # Steam.
        for k in (-1, 1):
            sx = mx + k * 18
            wob = math.sin(i * 0.6 + k) * 6
            draw.line((sx, mug[1] - 20, sx + wob, mug[1] - 48, sx - wob,
                       mug[1] - 76), fill=WHITE, width=4, joint="curve")
    if clink:
        burst = ease((t - 0.4) / 0.1)
        for k in range(8):
            a = k * math.pi / 4
            draw.line((SW / 2 + math.cos(a) * 20 * burst,
                       cy - 60 + math.sin(a) * 20 * burst,
                       SW / 2 + math.cos(a) * 46 * burst,
                       cy - 60 + math.sin(a) * 46 * burst),
                      fill=YELLOW, width=6)
        outlined(draw, (SW / 2, 40), "CHEERS, M8!", 44, fill=YELLOW)


GAGS = {
    "K9": (gag_k9, "Woof woof! A K9 square on PlayMinesweeper: a tile opens "
                   "and a cartoon dog pops out barking WOOF."),
    "C4": (gag_c4, "C4 on PlayMinesweeper: a tile opens on a mine with a "
                   "burning fuse, it goes KABOOM, the smoke clears and the "
                   "smiley in sunglasses says phew."),
    "R2": (gag_r2, "R2 on PlayMinesweeper: a tile opens and a little "
                   "Minesweeper droid with a red LED eye sways and beeps."),
    "T2": (gag_t2, "T2 on PlayMinesweeper: the smiley in sunglasses says "
                   "I'll be back, slides away, then peeks back in."),
    "M8": (gag_m8, "M8 on PlayMinesweeper: two mugs of cocoa marked M and 8 clink "
                   "together and the words Cheers, M8 appear."),
}


def end_card(square: str) -> Image.Image:
    img = frame_chrome(square, "cool")
    stage = Image.new("RGB", (SW, SH), FACE)
    draw = ImageDraw.Draw(stage)
    renderer._draw_mine(draw, (SW / 2 - 50, 10, SW / 2 + 50, 110))
    outlined(draw, (SW / 2, 136), "PlayMinesweeper", 46, fill=YELLOW, stroke=5)
    draw.text((SW / 2, 186), "one board, played by everyone", font=font(24),
              fill=BLACK, anchor="mm")
    draw.text((SW / 2, 222), "on Bluesky — reply to make a move", font=font(24),
              fill=BLACK, anchor="mm")
    img.paste(stage, STAGE[:2])
    return img


def frames_for(square: str):
    gag, _ = GAGS[square]
    frames, durations = [], []
    for i in range(INTRO):
        img = frame_chrome(square)
        stage = Image.new("RGB", (SW, SH), FACE)
        tile_grid(stage, pressed=False, pulse=0.5 + 0.5 * math.sin(i * 0.8))
        img.paste(stage, STAGE[:2])
        frames.append(img)
        durations.append(FRAME_MS)
    for i in range(PRESS):
        img = frame_chrome(square, "neutral")
        stage = Image.new("RGB", (SW, SH), FACE)
        tile_grid(stage, pressed=True, pulse=0)
        img.paste(stage, STAGE[:2])
        frames.append(img)
        durations.append(FRAME_MS)
    for i in range(GAG):
        img = frame_chrome(square, "cool" if i > GAG * 0.8 else "neutral")
        stage = open_stage()
        gag(stage, i / (GAG - 1), i)
        img.paste(stage, STAGE[:2])
        frames.append(img)
        durations.append(FRAME_MS)
    card = end_card(square)
    frames.append(card)
    durations.append(CARD_HOLD_MS)
    return frames, durations


def save_gif(square: str, path: str) -> int:
    frames, durations = frames_for(square)
    paletted = [f.convert("P", palette=Image.ADAPTIVE, colors=64)
                for f in frames]
    paletted[0].save(path, save_all=True, append_images=paletted[1:],
                     duration=durations, loop=0, optimize=True, disposal=1)
    return os.path.getsize(path)


def alt_text(square: str) -> str:
    return GAGS[square][1]


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("squares", nargs="*", default=sorted(GAGS))
    parser.add_argument("--out", default=os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        "assets", "gifs"))
    args = parser.parse_args(argv)
    os.makedirs(args.out, exist_ok=True)
    for square in args.squares:
        square = square.upper()
        path = os.path.join(args.out, f"{square}.gif")
        size = save_gif(square, path)
        print(f"{path}  {size // 1024} KB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
