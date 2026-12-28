#!/usr/bin/env python3
"""A Friendly Robot Trying to Bake Bread.

Draws a 1024x1024 PNG using only the Python standard library:
a flour-dusted robot proudly holding a lopsided sourdough loaf.
No text appears in the image.
"""
import math
import os
import random
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def set_px(x, y, color):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(color)


def blend_px(x, y, color, alpha):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        for k in range(3):
            px[i + k] = int(px[i + k] * (1 - alpha) + color[k] * alpha)


def rect(x0, y0, x1, y1, color):
    for y in range(max(0, y0), min(H, y1)):
        row = y * W * 3
        for x in range(max(0, x0), min(W, x1)):
            i = row + x * 3
            px[i:i + 3] = bytes(color)


def rounded_rect(x0, y0, x1, y1, r, color):
    rect(x0 + r, y0, x1 - r, y1, color)
    rect(x0, y0 + r, x1, y1 - r, color)
    for cx, cy in ((x0 + r, y0 + r), (x1 - r, y0 + r),
                   (x0 + r, y1 - r), (x1 - r, y1 - r)):
        ellipse(cx, cy, r, r, color)


def ellipse(cx, cy, rx, ry, color, alpha=1.0):
    for y in range(max(0, cy - ry), min(H, cy + ry + 1)):
        t = (y - cy) / ry if ry else 0
        half = int(rx * math.sqrt(max(0.0, 1 - t * t)))
        for x in range(max(0, cx - half), min(W, cx + half + 1)):
            if alpha >= 1.0:
                set_px(x, y, color)
            else:
                blend_px(x, y, color, alpha)


def circle(cx, cy, r, color, alpha=1.0):
    ellipse(cx, cy, r, r, color, alpha)


def triangle(p1, p2, p3, color, alpha=1.0):
    minx = max(0, min(p1[0], p2[0], p3[0]))
    maxx = min(W - 1, max(p1[0], p2[0], p3[0]))
    miny = max(0, min(p1[1], p2[1], p3[1]))
    maxy = min(H - 1, max(p1[1], p2[1], p3[1]))
    den = (p2[1] - p3[1]) * (p1[0] - p3[0]) + (p3[0] - p2[0]) * (p1[1] - p3[1])
    if den == 0:
        return
    for y in range(miny, maxy + 1):
        for x in range(minx, maxx + 1):
            a = ((p2[1] - p3[1]) * (x - p3[0]) + (p3[0] - p2[0]) * (y - p3[1])) / den
            b = ((p3[1] - p1[1]) * (x - p3[0]) + (p1[0] - p3[0]) * (y - p3[1])) / den
            c = 1 - a - b
            if a >= 0 and b >= 0 and c >= 0:
                if alpha >= 1.0:
                    set_px(x, y, color)
                else:
                    blend_px(x, y, color, alpha)


def thick_line(x0, y0, x1, y1, width, color, alpha=1.0):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    r = max(1, width // 2)
    for s in range(steps + 1):
        x = int(x0 + (x1 - x0) * s / steps)
        y = int(y0 + (y1 - y0) * s / steps)
        circle(x, y, r, color, alpha)


def draw_room():
    # warm wall with a soft vertical gradient
    for y in range(0, 790):
        t = y / 790
        col = (int(250 - 22 * t), int(232 - 30 * t), int(196 - 34 * t))
        rect(0, y, W, y + 1, col)
    # floor boards
    rect(0, 790, W, H, (176, 124, 82))
    for y in range(790, H, 52):
        rect(0, y, W, y + 5, (150, 102, 64))
    for x in range(60, W, 190):
        rect(x, 790, x + 5, H, (158, 110, 70))
    rect(0, 776, W, 792, (210, 170, 124))

    # window with morning light, left
    rounded_rect(70, 84, 330, 404, 18, (146, 98, 62))
    rounded_rect(92, 106, 308, 382, 12, (178, 220, 240))
    circle(252, 168, 34, (255, 236, 160))
    ellipse(150, 180, 52, 20, (255, 255, 255), 0.9)
    ellipse(196, 166, 42, 18, (255, 255, 255), 0.9)
    ellipse(200, 356, 130, 44, (140, 196, 140))
    rect(192, 106, 208, 382, (146, 98, 62))
    rect(92, 236, 308, 252, (146, 98, 62))
    rect(56, 400, 344, 424, (164, 112, 72))
    # little plant on the sill
    triangle((150, 400), (196, 400), (186, 356), (198, 96, 66))
    triangle((150, 400), (160, 356), (186, 356), (198, 96, 66))
    for dx, dy in ((-22, -52), (0, -66), (24, -50), (-12, -38), (14, -36)):
        ellipse(173 + dx, 356 + dy, 16, 10, (86, 158, 92))

    # shelf with jars, right
    rect(700, 196, 968, 216, (150, 102, 64))
    rect(700, 356, 968, 376, (150, 102, 64))
    jars = [(724, 196, 52, 84, (240, 214, 150)), (796, 196, 44, 66, (222, 160, 120)),
            (858, 196, 56, 96, (246, 238, 220)), (726, 356, 48, 74, (196, 216, 200)),
            (792, 356, 58, 88, (240, 200, 140)), (872, 356, 46, 64, (226, 176, 160))]
    for x, shelf_y, w, h, col in jars:
        rounded_rect(x, shelf_y - h, x + w, shelf_y, 10, col)
        rect(x + 4, shelf_y - h - 12, x + w - 4, shelf_y - h, (120, 80, 52))
        ellipse(x + w // 2, shelf_y - h // 2, w // 4, h // 5, (255, 255, 255), 0.35)

    # bunting across the top
    rng = random.Random(3)
    cols = [(232, 110, 96), (246, 190, 92), (120, 184, 150), (110, 160, 216)]
    prev = (0, 36)
    for i in range(1, 13):
        x = i * 86
        y = 36 + int(26 * math.sin(i * 0.9))
        thick_line(prev[0], prev[1], x, y, 4, (150, 110, 80))
        if i < 12:
            triangle((x - 24, y + 2), (x + 24, y + 2), (x, y + 52),
                     cols[i % len(cols)])
        prev = (x, y)
    _ = rng


def draw_counter_and_props():
    # counter the robot stands behind
    rect(90, 812, 934, 852, (196, 142, 92))
    rect(90, 812, 934, 826, (216, 164, 112))
    rect(120, 852, 904, H, (166, 116, 74))
    for x in (300, 500, 700):
        rect(x, 872, x + 8, 1004, (146, 100, 62))
    for cx in (210, 410, 610, 800):
        circle(cx, 900, 9, (110, 74, 46))

    # flour sack, left
    ellipse(196, 780, 74, 52, (238, 226, 202))
    rect(140, 726, 252, 800, (238, 226, 202))
    ellipse(196, 728, 56, 18, (252, 248, 238))
    ellipse(196, 780, 40, 30, (226, 208, 176))
    ellipse(196, 774, 22, 16, (246, 214, 150))
    # rolling pin
    thick_line(286, 796, 420, 770, 30, (222, 178, 126))
    thick_line(262, 802, 292, 794, 16, (170, 116, 72))
    thick_line(414, 772, 444, 764, 16, (170, 116, 72))
    # mixing bowl with dough, right
    ellipse(806, 792, 92, 44, (96, 150, 186))
    ellipse(806, 764, 92, 26, (120, 176, 210))
    ellipse(806, 758, 66, 24, (248, 232, 198))
    ellipse(782, 748, 30, 14, (252, 242, 216))
    thick_line(856, 748, 912, 688, 14, (170, 116, 72))
    # scattered flour on the counter
    rng = random.Random(11)
    for _ in range(70):
        x = rng.randrange(120, 910)
        y = rng.randrange(818, 850)
        ellipse(x, y, rng.randrange(4, 16), rng.randrange(2, 5),
                (255, 252, 244), 0.75)


def draw_robot():
    cx = 512
    metal = (168, 188, 204)
    metal_dark = (116, 138, 160)
    metal_light = (206, 222, 234)

    # legs and feet below the counter line (partly hidden, still drawn)
    rect(cx - 96, 760, cx - 40, 880, metal_dark)
    rect(cx + 40, 760, cx + 96, 880, metal_dark)
    ellipse(cx - 68, 892, 52, 20, metal_dark)
    ellipse(cx + 68, 892, 52, 20, metal_dark)

    # torso with a cheerful apron
    rounded_rect(cx - 158, 452, cx + 158, 800, 56, metal)
    rounded_rect(cx - 158, 452, cx - 96, 800, 40, metal_light)
    rounded_rect(cx - 118, 512, cx + 118, 800, 34, (250, 246, 236))
    rect(cx - 118, 512, cx + 118, 544, (232, 110, 96))
    thick_line(cx - 118, 512, cx - 60, 452, 16, (232, 110, 96))
    thick_line(cx + 118, 512, cx + 60, 452, 16, (232, 110, 96))
    rounded_rect(cx - 62, 664, cx + 62, 756, 16, (242, 234, 216))
    rect(cx - 62, 664, cx + 62, 680, (224, 212, 188))
    # heart on the apron pocket
    circle(cx - 16, 716, 15, (232, 110, 96))
    circle(cx + 16, 716, 15, (232, 110, 96))
    triangle((cx - 29, 722), (cx + 29, 722), (cx, 756), (232, 110, 96))
    # chest dials peeking above the apron
    circle(cx - 52, 486, 17, (250, 246, 236))
    circle(cx + 52, 486, 17, (250, 246, 236))
    thick_line(cx - 52, 486, cx - 40, 474, 5, (200, 84, 70))
    thick_line(cx + 52, 486, cx + 62, 478, 5, (90, 150, 110))
    for i, col in enumerate(((232, 110, 96), (246, 190, 92), (120, 184, 150))):
        circle(cx - 28 + i * 28, 486, 8, col)

    # arms reaching forward to present the loaf
    thick_line(cx - 148, 520, cx - 232, 636, 52, metal)
    thick_line(cx - 232, 636, cx - 168, 716, 46, metal)
    thick_line(cx + 148, 520, cx + 232, 636, 52, metal)
    thick_line(cx + 232, 636, cx + 168, 716, 46, metal)
    circle(cx - 152, 516, 40, metal_dark)
    circle(cx + 152, 516, 40, metal_dark)
    circle(cx - 232, 636, 30, metal_dark)
    circle(cx + 232, 636, 30, metal_dark)
    # oven mitts
    ellipse(cx - 160, 722, 46, 38, (232, 110, 96))
    ellipse(cx + 160, 722, 46, 38, (232, 110, 96))
    ellipse(cx - 196, 700, 20, 26, (232, 110, 96))
    ellipse(cx + 196, 700, 20, 26, (232, 110, 96))
    for mx in (cx - 160, cx + 160):
        for dx in (-24, 0, 24):
            thick_line(mx + dx, 694, mx + dx, 748, 5, (250, 246, 236), 0.7)

    # neck and head
    rect(cx - 42, 408, cx + 42, 462, metal_dark)
    for y in (420, 438):
        rect(cx - 42, y, cx + 42, y + 6, metal)
    ellipse(cx - 168, 300, 30, 52, metal_dark)
    ellipse(cx + 168, 300, 30, 52, metal_dark)
    circle(cx - 168, 300, 15, (246, 190, 92))
    circle(cx + 168, 300, 15, (246, 190, 92))
    rounded_rect(cx - 162, 158, cx + 162, 428, 72, metal)
    rounded_rect(cx - 162, 158, cx - 92, 428, 60, metal_light)
    rounded_rect(cx - 128, 208, cx + 128, 388, 54, (44, 58, 76))
    # happy eyes and smile on the face screen
    ellipse(cx - 56, 282, 25, 34, (140, 232, 220))
    ellipse(cx + 56, 282, 25, 34, (140, 232, 220))
    circle(cx - 48, 268, 9, (255, 255, 255))
    circle(cx + 64, 268, 9, (255, 255, 255))
    for t in range(0, 181, 6):
        ang = math.radians(t)
        x = int(cx + 44 * math.cos(ang))
        y = int(322 + 30 * math.sin(ang))
        circle(x, y, 7, (140, 232, 220))
    ellipse(cx - 98, 330, 20, 12, (248, 150, 140), 0.85)
    ellipse(cx + 98, 330, 20, 12, (248, 150, 140), 0.85)
    # antenna with a warm bulb
    thick_line(cx, 160, cx, 104, 12, metal_dark)
    circle(cx, 92, 26, (255, 214, 120), 0.30)
    circle(cx, 92, 16, (255, 222, 140))
    circle(cx - 5, 86, 5, (255, 252, 235))

    # chef hat, slightly askew
    ellipse(cx - 8, 150, 118, 34, (252, 250, 244))
    circle(cx - 76, 112, 52, (252, 250, 244))
    circle(cx - 6, 88, 62, (252, 250, 244))
    circle(cx + 68, 110, 50, (252, 250, 244))
    rect(cx - 116, 138, cx + 100, 172, (244, 240, 230))
    ellipse(cx - 40, 96, 34, 22, (255, 255, 255), 0.8)


def draw_loaf():
    cx, cy = 512, 700
    # tray
    ellipse(cx, cy + 58, 218, 30, (120, 128, 140))
    ellipse(cx, cy + 50, 218, 30, (158, 166, 178))
    ellipse(cx, cy + 48, 188, 22, (138, 146, 158))
    # lopsided sourdough: big left dome, smaller right bump
    ellipse(cx - 52, cy + 6, 152, 86, (196, 128, 64))
    ellipse(cx + 96, cy + 22, 96, 62, (206, 140, 72))
    ellipse(cx - 66, cy - 26, 118, 58, (222, 158, 84))
    ellipse(cx + 88, cy - 2, 70, 40, (230, 170, 96))
    ellipse(cx - 96, cy - 44, 62, 28, (240, 190, 116), 0.85)
    # scoring slashes
    for dx, dy, ln in ((-118, -34, 62), (-44, -52, 70), (34, -40, 58), (104, -16, 44)):
        thick_line(cx + dx, cy + dy, cx + dx + ln, cy + dy + 18, 11, (250, 228, 184))
        thick_line(cx + dx, cy + dy, cx + dx + ln, cy + dy + 18, 5, (255, 244, 214))
    # flour dusting on the crust
    rng = random.Random(5)
    for _ in range(46):
        x = cx + rng.randrange(-180, 180)
        y = cy + rng.randrange(-70, 30)
        ellipse(x, y, rng.randrange(3, 11), rng.randrange(2, 5),
                (255, 250, 238), 0.65)
    # steam curls
    for sx in (cx - 110, cx - 10, cx + 92):
        for t in range(0, 90, 6):
            x = int(sx + 16 * math.sin(t * 0.09))
            y = cy - 96 - t
            circle(x, y, 8, (255, 255, 255), 0.45)


def draw_flour_dust():
    rng = random.Random(23)
    # dust on the robot: hat, face edge, shoulders, apron
    spots = [(430, 120), (560, 96), (382, 210), (648, 250), (360, 470),
             (664, 486), (452, 580), (586, 626), (500, 700), (420, 760)]
    for x, y in spots:
        for _ in range(7):
            ellipse(x + rng.randrange(-26, 27), y + rng.randrange(-14, 15),
                    rng.randrange(3, 12), rng.randrange(2, 6),
                    (255, 252, 244), 0.8)
    # drifting flour motes in the air
    for _ in range(80):
        x = rng.randrange(40, 984)
        y = rng.randrange(120, 780)
        circle(x, y, rng.choice((2, 3, 4)), (255, 252, 244), 0.5)
    # a proud little flour handprint on the apron
    ellipse(430, 640, 20, 24, (255, 252, 244), 0.85)
    for dx, dy in ((-24, -26), (-8, -34), (9, -34), (24, -24)):
        ellipse(430 + dx, 640 + dy, 7, 13, (255, 252, 244), 0.85)


def write_png(path):
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        raw.extend(px[y * W * 3:(y + 1) * W * 3])

    def chunk(tag, data):
        body = tag + data
        return struct.pack(">I", len(data)) + body + struct.pack(
            ">I", zlib.crc32(body) & 0xFFFFFFFF)

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as fh:
        fh.write(png)
    return len(png)


def main():
    draw_room()
    draw_robot()
    draw_loaf()
    # mitts grip the tray edges, over the crust
    ellipse(352, 736, 40, 32, (232, 110, 96))
    ellipse(672, 736, 40, 32, (232, 110, 96))
    draw_counter_and_props()
    draw_flour_dust()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__))
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "output.png")
    size = write_png(out)
    print(f"wrote {out} ({W}x{H}, {size} bytes)")


if __name__ == "__main__":
    main()
