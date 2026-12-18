# -*- coding: utf-8 -*-
"""高端视觉版 X展架：合成真实二维码 + 出 60x160cm 印刷 PDF"""
from PIL import Image
import pymupdf as fitz
import os

A = "/home/user/NotionNext/gea_docs/assets/"
OUT = u"/home/user/GEA文件包（正式版V1.0）/"
os.makedirs(OUT, exist_ok=True)

im = Image.open(A + "luxe_banner.png").convert("RGB")
W, H = im.size
print("banner size:", W, H)

# ---- 1. 自动定位右下白色留白框 ----
px = im.load()
# 在下半部右侧扫描近白像素
xs, ys = [], []
for y in range(int(H * 0.70), H, 2):
    for x in range(int(W * 0.5), W, 2):
        r, g, b = px[x, y]
        if r > 235 and g > 235 and b > 235:
            xs.append(x); ys.append(y)
assert xs, "no white box found"
x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
print("white box:", x0, y0, x1, y1, "size", x1 - x0, y1 - y0)

# ---- 2. 贴二维码（白框内留边距） ----
qr = Image.open(A + "qr_wechat.png").convert("RGB")
side = min(x1 - x0, y1 - y0)
inset = int(side * 0.06)
target = side - inset * 2
qr = qr.resize((target, target), Image.LANCZOS)
cx = (x0 + x1) // 2 - target // 2
cyy = (y0 + y1) // 2 - target // 2
im.paste(qr, (cx, cyy))

# ---- 3. 适配 60:160 比例（上下补深蓝底） ----
target_ar = 60 / 160
need_h = int(W / target_ar)
if need_h > H:
    pad = need_h - H
    top_pad, bot_pad = int(pad * 0.55), pad - int(pad * 0.55)
    # 取上下边缘平均色
    import statistics
    def edge_color(row):
        cs = [px[x, row] for x in range(0, W, 7)]
        return tuple(int(statistics.mean(c[i] for c in cs)) for i in range(3))
    top_c, bot_c = edge_color(1), edge_color(H - 2)
    canvas = Image.new("RGB", (W, need_h), top_c)
    # 顶部渐变带
    from PIL import ImageDraw
    d = ImageDraw.Draw(canvas)
    for i in range(top_pad):
        t = i / max(1, top_pad - 1)
        c = tuple(int(top_c[j] * (1 - t * 0.15)) for j in range(3))
        d.line([(0, i), (W, i)], fill=c)
    for i in range(bot_pad):
        c = bot_c
        d.line([(0, top_pad + H + i), (W, top_pad + H + i)], fill=c)
    canvas.paste(im, (0, top_pad))
    im = canvas
    print("padded to", im.size)

final_png = OUT + u"GEA主席招募X展架·高端视觉版（含二维码）.png"
im.save(final_png, quality=95)

# ---- 4. 生成 60x160cm 印刷 PDF ----
pw, ph = 510, 1360
doc = fitz.open()
page = doc.new_page(width=pw, height=ph)
tmp = A + "_luxe_final_tmp.png"
im.save(tmp)
page.insert_image(fitz.Rect(0, 0, pw, ph), filename=tmp)
doc.save(OUT + u"GEA主席招募X展架·高端视觉版（60x160cm印刷版）.pdf")
print("DONE")
