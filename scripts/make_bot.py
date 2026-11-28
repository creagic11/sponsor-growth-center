"""Draws the Growth Analyst robot (an original design) as a looping, floating animated GIF.
Usage: python3 scripts/make_bot.py  ->  assets/analyst-bot.gif and assets/analyst-bot.png (still frame)
Drawn at 4x and scaled down for smooth edges. The robot sits on a round navy-blue badge so the GIF
needs no transparency (GIF transparency gives jagged edges)."""
import math
from PIL import Image, ImageDraw, ImageFilter

S = 4            # supersampling
OUT = 160        # final size in px
N = 36           # frames per loop
MS = 70          # ms per frame -> ~2.5 s loop
W = OUT * S

def lerp(a, b, t): return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(len(a)))

def badge():
    im = Image.new('RGB', (W, W), (7, 11, 42))
    d = ImageDraw.Draw(im)
    # vertical gradient navy -> royal blue
    for y in range(W):
        d.line([(0, y), (W, y)], fill=lerp((22, 34, 120), (8, 12, 52), y / W))
    # soft glow behind the robot
    glow = Image.new('L', (W, W), 0)
    ImageDraw.Draw(glow).ellipse([W * .18, W * .12, W * .82, W * .76], fill=150)
    glow = glow.filter(ImageFilter.GaussianBlur(W * .09))
    im = Image.composite(Image.new('RGB', (W, W), (40, 110, 255)), im, glow)
    return im

def rr(d, box, r, **kw): d.rounded_rectangle([round(v) for v in box], radius=round(r), **kw)

def frame(i):
    t = i / N
    bob = math.sin(2 * math.pi * t) * W * .028          # float up and down
    tilt_eye = math.sin(2 * math.pi * t * 2) * W * .006  # eyes glance
    blink = 1.0
    if 0.62 < t < 0.70: blink = max(0.12, abs(t - 0.66) / 0.04)  # one blink per loop
    glow_on = 0.55 + 0.45 * (0.5 + 0.5 * math.sin(2 * math.pi * t * 2))
    im = badge(); d = ImageDraw.Draw(im)
    cx = W / 2; top = W * .22 + bob

    # shadow on the "floor" shrinks as the robot rises
    sw = W * (.30 - .03 * math.sin(2 * math.pi * t))
    sh = Image.new('L', (W, W), 0)
    ImageDraw.Draw(sh).ellipse([cx - sw / 2, W * .86, cx + sw / 2, W * .9], fill=120)
    sh = sh.filter(ImageFilter.GaussianBlur(W * .012))
    im = Image.composite(Image.new('RGB', (W, W), (3, 5, 24)), im, sh); d = ImageDraw.Draw(im)

    # antenna: stem + glowing orb
    d.line([cx, top - W * .02, cx, top - W * .09], fill=(200, 220, 255), width=round(W * .014))
    orb = lerp((90, 160, 255), (120, 255, 240), glow_on)
    g = Image.new('L', (W, W), 0)
    ImageDraw.Draw(g).ellipse([cx - W * .05, top - W * .15, cx + W * .05, top - W * .05], fill=int(200 * glow_on))
    g = g.filter(ImageFilter.GaussianBlur(W * .02))
    im = Image.composite(Image.new('RGB', (W, W), orb), im, g); d = ImageDraw.Draw(im)
    d.ellipse([cx - W * .028, top - W * .128, cx + W * .028, top - W * .072], fill=orb)

    # side "ear" pods
    for sx in (-1, 1):
        rr(d, [cx + sx * W * .235 - W * .035, top + W * .10, cx + sx * W * .235 + W * .035, top + W * .22], W * .03, fill=(0, 92, 230))

    # head: rounded square shell with a dark visor
    rr(d, [cx - W * .23, top, cx + W * .23, top + W * .32], W * .1, fill=(236, 242, 255))
    rr(d, [cx - W * .23, top + W * .2, cx + W * .23, top + W * .32], W * .1, fill=(205, 218, 245))  # lower shade
    rr(d, [cx - W * .23, top, cx + W * .23, top + W * .26], W * .1, fill=(236, 242, 255))
    rr(d, [cx - W * .18, top + W * .055, cx + W * .18, top + W * .225], W * .075, fill=(10, 20, 70))
    # visor shine
    d.arc([cx - W * .16, top + W * .065, cx + W * .02, top + W * .2], 200, 250, fill=(70, 100, 190), width=round(W * .01))

    # eyes: cyan rounded bars that blink
    eh = W * .065 * blink; ey = top + W * .14
    for ex in (-W * .075, W * .075):
        rr(d, [cx + ex - W * .03 + tilt_eye, ey - eh / 2, cx + ex + W * .03 + tilt_eye, ey + eh / 2], min(W * .03, eh / 2), fill=(70, 235, 255))
    # smile
    d.arc([cx - W * .045 + tilt_eye, ey + W * .005, cx + W * .045 + tilt_eye, ey + W * .06], 20, 160, fill=(70, 235, 255), width=round(W * .012))

    # neck + floating body (a rounded capsule with a chest light), hands float beside it
    by = top + W * .35
    rr(d, [cx - W * .05, top + W * .30, cx + W * .05, by + W * .02], W * .02, fill=(160, 180, 225))
    rr(d, [cx - W * .14, by, cx + W * .14, by + W * .2], W * .09, fill=(236, 242, 255))
    rr(d, [cx - W * .14, by + W * .12, cx + W * .14, by + W * .2], W * .07, fill=(205, 218, 245))
    rr(d, [cx - W * .14, by, cx + W * .14, by + W * .15], W * .09, fill=(236, 242, 255))
    d.ellipse([cx - W * .03, by + W * .06, cx + W * .03, by + W * .12], fill=lerp((0, 117, 255), (60, 220, 255), glow_on))
    wave = math.sin(2 * math.pi * t + 1.2) * W * .02
    for sx, off in ((-1, wave), (1, -wave)):
        hx = cx + sx * W * .2
        d.ellipse([hx - W * .045, by + W * .05 + off, hx + W * .045, by + W * .14 + off], fill=(0, 117, 255))
    # thruster glow under the body
    th = Image.new('L', (W, W), 0)
    ImageDraw.Draw(th).ellipse([cx - W * .06, by + W * .2, cx + W * .06, by + W * .27], fill=int(170 * glow_on))
    th = th.filter(ImageFilter.GaussianBlur(W * .02))
    im = Image.composite(Image.new('RGB', (W, W), (90, 200, 255)), im, th)

    # round badge mask
    m = Image.new('L', (W, W), 0); ImageDraw.Draw(m).ellipse([0, 0, W - 1, W - 1], fill=255)
    bg = Image.new('RGB', (W, W), (7, 11, 42))
    im = Image.composite(im, bg, m)
    return im.resize((OUT, OUT), Image.LANCZOS)

frames = [frame(i) for i in range(N)]
pal = frames[0].quantize(colors=255, method=Image.Quantize.MEDIANCUT)
q = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f in frames]
q[0].save('assets/analyst-bot.gif', save_all=True, append_images=q[1:], duration=MS, loop=0, optimize=True, disposal=1)
frames[0].save('assets/analyst-bot.png', optimize=True)
print('ok')
