# -*- coding: utf-8 -*-
"""GEA 城市分会主席招募 X展架 终稿（严格对照参考图结构，60x160cm）"""
import pymupdf as fitz
import os, random

W, H = 510, 1360
NAVY = (0.043, 0.122, 0.227)
NAVY_D = (0.016, 0.055, 0.11)
NAVY2 = (0.082, 0.19, 0.35)
GOLD = (0.851, 0.643, 0.255)
GOLDL = (0.957, 0.851, 0.627)
GOLDD = (0.63, 0.45, 0.14)
WHITE = (1, 1, 1)
GRAY = (0.80, 0.85, 0.92)
SHADOW = (0.0, 0.03, 0.08)
F = "china-s"
A = "/home/user/NotionNext/gea_docs/assets/"
OUT = u"/home/user/GEA文件包（正式版V1.0）/"
os.makedirs(OUT, exist_ok=True)

doc = fitz.open()
page = doc.new_page(width=W, height=H)

# ============ 背景：深蓝渐变 + 金色光斑 ============
N = 70
for i in range(N):
    t = i / (N - 1)
    # 顶部略亮、中部最深、底部回暖一点
    base = tuple(NAVY[j] * (1 - t) + NAVY_D[j] * t for j in range(3))
    page.draw_rect(fitz.Rect(0, H * i / N - 1, W, H * (i + 1) / N + 1), color=None, fill=base)
random.seed(7)
for _ in range(46):
    x, y = random.uniform(0, W), random.uniform(0, H * 0.4)
    r = random.uniform(0.8, 3.2)
    page.draw_circle(fitz.Point(x, y), r, color=None, fill=GOLD, fill_opacity=random.uniform(0.06, 0.22))
for _ in range(18):
    x, y = random.uniform(0, W), random.uniform(H * 0.75, H)
    page.draw_circle(fitz.Point(x, y), random.uniform(0.8, 2.5), color=None, fill=GOLD, fill_opacity=random.uniform(0.05, 0.15))
page.draw_rect(fitz.Rect(0, 0, W, 6), color=None, fill=GOLD)
page.draw_rect(fitz.Rect(0, H - 6, W, H), color=None, fill=GOLD)

def tlen(t, s, f=F):
    return fitz.get_text_length(t, fontname=f, fontsize=s)

def ctext(y, text, size, color, fontname=F, bold=False, shadow=False):
    x = (W - tlen(text, size, fontname)) / 2
    if shadow:
        for dx, dy in ((1.3, 1.3), (1.0, 1.0)):
            page.insert_text((x + dx, y + dy), text, fontname=fontname, fontsize=size, fill=SHADOW)
    offs = ((0, 0), (0.45, 0), (0, 0.45), (0.45, 0.45)) if bold else ((0, 0),)
    for dx, dy in offs:
        page.insert_text((x + dx, y + dy), text, fontname=fontname, fontsize=size, fill=color)

def ltext(x, y, text, size, color, bold=False, fontname=F):
    offs = ((0, 0), (0.35, 0), (0, 0.35), (0.35, 0.35)) if bold else ((0, 0),)
    for dx, dy in offs:
        page.insert_text((x + dx, y + dy), text, fontname=fontname, fontsize=size, fill=color)

def round_rect(r, stroke=GOLD, fill=None, width=1.1, radius=0.14, glow=False):
    if glow:
        try:
            page.draw_rect(fitz.Rect(r.x0 - 1.5, r.y0 - 1.5, r.x1 + 1.5, r.y1 + 1.5),
                           color=stroke, width=2.2, radius=radius, stroke_opacity=0.18)
        except Exception:
            pass
    try:
        page.draw_rect(r, color=stroke, fill=fill, width=width, radius=radius,
                       fill_opacity=0.55 if fill else 1)
    except Exception:
        page.draw_rect(r, color=stroke, fill=fill, width=width)

# ============ 顶部品牌 ============
cx, cy, r0 = W / 2, 40, 12
page.draw_circle(fitz.Point(cx, cy), r0, color=GOLD, width=1.2)
page.draw_line(fitz.Point(cx - r0, cy), fitz.Point(cx + r0, cy), color=GOLD, width=0.7)
page.draw_oval(fitz.Rect(cx - r0 * 0.45, cy - r0, cx + r0 * 0.45, cy + r0), color=GOLD, width=0.7)
page.draw_oval(fitz.Rect(cx - r0, cy - r0 * 0.45, cx + r0, cy + r0 * 0.45), color=GOLD, width=0.7)
ctext(76, u"全 球 创 业 者 联 盟", 20, GOLDL, bold=True)
ctext(93, u"全 球 创 业 资 源 对 接 平 台", 9, GRAY)

# ============ 大标题（参考图式两行承诺） ============
ctext(142, u"执掌一座城市，", 34, WHITE, bold=True, shadow=True)
ctext(192, u"链接整个世界", 40, GOLDL, bold=True, shadow=True)

# 金边胶囊
pw, ph = 406, 27
pr = fitz.Rect((W - pw) / 2, 212, (W + pw) / 2, 212 + ph)
round_rect(pr, radius=0.5, glow=True)
ctext(230.5, u"城市分会主席全球招募 · 一城一授 · 每城限一席", 12.5, GOLD, bold=True)

# ============ 主视觉：金色地球握手 ============
hero = fitz.Rect(0, 252, W, 252 + 296)
page.insert_image(hero, filename=A + "hero_globe.png")
for i in range(13):
    op = 0.55 * (1 - i / 12)
    page.draw_rect(fitz.Rect(0, hero.y0 + i * 2, W, hero.y0 + i * 2 + 2.2), color=None, fill=NAVY, fill_opacity=op)
    page.draw_rect(fitz.Rect(0, hero.y1 - i * 2 - 2.2, W, hero.y1 - i * 2), color=None, fill=NAVY_D, fill_opacity=op)

# ============ 2x2 金边图标卡片 ============
cards = [
    ("icon_badge_soft.png", u"城市独家授权——", u"总部授权书＋官方徽章＋授牌"),
    ("icon_coins_soft.png", u"持续经营分润——", u"项目结算分润＋会员推荐奖励"),
    ("icon_shield_soft.png", u"总部全程赋能——", u"制度工具包·培训·品牌支持"),
    ("icon_network_soft.png", u"全球资源网络——", u"206国资源库·全球主席圈层"),
]
cw, ch, gap = 227, 70, 12
x0 = (W - cw * 2 - gap) / 2
y0 = 562
for i, (ic, t, s) in enumerate(cards):
    rx = x0 + (i % 2) * (cw + gap)
    ry = y0 + (i // 2) * (ch + 12)
    rr = fitz.Rect(rx, ry, rx + cw, ry + ch)
    round_rect(rr, fill=NAVY2, glow=True)
    page.insert_image(fitz.Rect(rx + 4, ry + 5, rx + 64, ry + 65), filename=A + ic)
    ltext(rx + 66, ry + 31, t, 13.5, GOLDL, bold=True)
    ltext(rx + 66, ry + 51, s, 8.8, WHITE)

# ============ 金色飘带：主席的权力 ============
def ribbon(y, title, w=330, fs=16):
    x_a, x_b = (W - w) / 2, (W + w) / 2
    page.draw_polyline([fitz.Point(x_a + 12, y), fitz.Point(x_b, y), fitz.Point(x_b - 12, y + 30),
                        fitz.Point(x_a, y + 30), fitz.Point(x_a + 12, y)], color=None, fill=GOLD)
    page.draw_polyline([fitz.Point(x_a + 12, y), fitz.Point(x_a - 7, y + 9), fitz.Point(x_a, y + 30)], color=None, fill=GOLDD)
    page.draw_polyline([fitz.Point(x_b, y), fitz.Point(x_b + 7, y + 21), fitz.Point(x_b - 12, y + 30)], color=None, fill=GOLDD)
    tw = tlen(title, fs)
    for dx in (0, 0.4):
        page.insert_text(((W - tw) / 2 + dx, y + 21), title, fontname=F, fontsize=fs, fill=NAVY_D)
    return y + 30

ry_end = ribbon(744, u"主席真正的权力与底气")
layers = [
    (u"第一层", u"城市经营权——", u"组建分会·发展会员·主持项目对接"),
    (u"第二层", u"制度执行权——", u"19项制度＋26份执行文件全套武装"),
    (u"第三层", u"全球网络权——", u"总部资源库＋206国全球主席圈层"),
]
y = ry_end + 30
for i, (lv, t, s) in enumerate(layers):
    ltext(44, y, lv, 13, GOLD, bold=True)
    ltext(96, y, t, 13, GOLDL, bold=True)
    ltext(96 + tlen(t, 13) + 2, y, s, 11, WHITE)
    if i < 2:
        page.draw_line(fitz.Point(44, y + 10), fitz.Point(W - 44, y + 10), color=(0.22, 0.3, 0.45), width=0.5)
    y += 32

ctext(y + 8, u"从申请到授牌，总部15个工作日内答复，帮你把一座城市真正管起来", 11, GOLD, bold=True)

# ============ 困境区 + 二维码白卡 ============
sy = y + 36
ltext(40, sy, u"你是否也遇到过这些困境？", 17, WHITE, bold=True)

pains = [(u"人脉很多", u"成交很少"), (u"合作像赌局", u"没有保障"),
         (u"项目出了事", u"没人兜底"), (u"分钱就扯皮", u"伤了感情")]
pcw, pch = 142, 56
px0, py0 = 36, sy + 16
for i, (t, s) in enumerate(pains):
    rx = px0 + (i % 2) * (pcw + 10)
    ryy = py0 + (i // 2) * (pch + 10)
    rr = fitz.Rect(rx, ryy, rx + pcw, ryy + pch)
    round_rect(rr, stroke=(0.5, 0.37, 0.15), fill=NAVY2)
    ccx, ccy = rx + 22, ryy + pch / 2
    page.draw_circle(fitz.Point(ccx, ccy), 9, color=GOLD, width=1.0)
    page.draw_line(fitz.Point(ccx - 3.5, ccy - 3.5), fitz.Point(ccx + 3.5, ccy + 3.5), color=GOLD, width=1.3)
    page.draw_line(fitz.Point(ccx + 3.5, ccy - 3.5), fitz.Point(ccx - 3.5, ccy + 3.5), color=GOLD, width=1.3)
    ltext(rx + 38, ryy + 24, t, 12, GOLDL, bold=True)
    ltext(rx + 38, ryy + 43, s, 10.5, WHITE)

# 白色二维码卡（参考图右侧样式）
qx0, qy0 = px0 + 2 * pcw + 10 + 12, sy + 10
qr_w, qr_h = W - 36 - qx0, 2 * pch + 10 + 12
qrr = fitz.Rect(qx0, qy0, qx0 + qr_w, qy0 + qr_h)
try:
    page.draw_rect(qrr, color=None, fill=WHITE, radius=0.1)
except Exception:
    page.draw_rect(qrr, color=None, fill=WHITE)
t1 = u"GEA总部·分会授权中心"
ltext(qx0 + (qr_w - tlen(t1, 8.2)) / 2, qy0 + 14, t1, 8.2, (0.12, 0.12, 0.12), bold=True)
qs = min(qr_w - 16, qr_h - 44)
page.insert_image(fitz.Rect(qx0 + (qr_w - qs) / 2, qy0 + 20, qx0 + (qr_w + qs) / 2, qy0 + 20 + qs),
                  filename=A + "qr_wechat.png")
t2 = u"扫二维码，立即申请"
ltext(qx0 + (qr_w - tlen(t2, 8.5)) / 2, qy0 + qr_h - 9, t2, 8.5, (0.12, 0.12, 0.12), bold=True)

# ============ 金条宣言 ============
gy = py0 + 2 * pch + 10 + 22
page.draw_rect(fitz.Rect(0, gy, W, gy + 32), color=None, fill=GOLD)
msg = u"GEA 不帮你攒圈子，帮你建立一座城市的信任与成交体系"
tw = tlen(msg, 13)
for dx in (0, 0.4):
    page.insert_text(((W - tw) / 2 + dx, gy + 21.5), msg, fontname=F, fontsize=13, fill=NAVY_D)

# ============ 三个胶囊按钮 ============
btns = [u"扫码申请主席", u"现场咨询合作", u"领取全套制度文件"]
bw2, bh2, bg2 = 142, 27, 12
bx0 = (W - bw2 * 3 - bg2 * 2) / 2
by = gy + 48
for i, b in enumerate(btns):
    rr = fitz.Rect(bx0 + i * (bw2 + bg2), by, bx0 + i * (bw2 + bg2) + bw2, by + bh2)
    round_rect(rr, radius=0.5)
    tw = tlen(b, 11)
    ltext(rr.x0 + (bw2 - tw) / 2, by + 18.5, b, 11, GOLD, bold=True)

ctext(by + 48, u"适合：有资源的创业者 · 企业家 · 商协会负责人", 11.5, WHITE, bold=True)

# ============ 底部：麦穗 + 金色大字 ============
lr = fitz.Rect(W / 2 - 135, by + 56, W / 2 + 150, by + 56 + 140)
page.insert_image(lr, filename=A + "laurel_soft.png")
ctext(by + 150, u"从一纸授权，到一城生意，一站式打通", 16.5, GOLDL, bold=True, shadow=True)

ctext(H - 22, u"发布单位：全球创业者联盟（GEA）总部 · 2019年成立于美国旧金山 · 面向全球206个国家与地区", 7.5, (0.55, 0.62, 0.72))

print("bottom check:", by + 150, "/", H)
doc.save(OUT + u"GEA主席招募X展架·终稿（60x160cm印刷版）.pdf")
pm = page.get_pixmap(dpi=360)
pm.save(OUT + u"GEA主席招募X展架·终稿.png")
print("saved", pm.width, pm.height)
