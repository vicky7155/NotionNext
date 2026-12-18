# -*- coding: utf-8 -*-
"""GEA 城市分会主席招募 X展架 V2（参考深蓝金大气风格，60x160cm 印刷版）
文字全部矢量绘制 => 印刷无限清晰；主视觉AI底图；真实二维码合成。
"""
import pymupdf as fitz
import math

W, H = 510, 1360
NAVY = (0.043, 0.122, 0.227)       # #0B1F3A
NAVY_D = (0.016, 0.055, 0.11)      # 深
NAVY2 = (0.078, 0.188, 0.345)
GOLD = (0.851, 0.643, 0.255)       # #D9A441
GOLDL = (0.957, 0.851, 0.627)      # #F4D9A0
GOLDD = (0.63, 0.45, 0.14)
WHITE = (1, 1, 1)
GRAY = (0.80, 0.85, 0.92)
F = "china-s"

ASSET = "/home/user/NotionNext/gea_docs/assets/"
OUT_DIR = u"/home/user/GEA文件包（正式版V1.0）/"
import os
os.makedirs(OUT_DIR, exist_ok=True)

doc = fitz.open()
page = doc.new_page(width=W, height=H)

# ================= 背景：垂直渐变 =================
N = 80
for i in range(N):
    t = i / (N - 1)
    c = tuple(NAVY[j] * (1 - t) + NAVY_D[j] * t for j in range(3))
    page.draw_rect(fitz.Rect(0, H * i / N - 1, W, H * (i + 1) / N + 1), color=None, fill=c)
page.draw_rect(fitz.Rect(0, 0, W, 6), color=None, fill=GOLD)
page.draw_rect(fitz.Rect(0, H - 6, W, H), color=None, fill=GOLD)

def ctext(y, text, size, color, fontname=F, bold=False):
    tw = fitz.get_text_length(text, fontname=fontname, fontsize=size)
    x = (W - tw) / 2
    if bold:
        for dx, dy in ((0, 0), (0.4, 0), (0, 0.4), (0.4, 0.4)):
            page.insert_text((x + dx, y + dy), text, fontname=fontname, fontsize=size, fill=color)
    else:
        page.insert_text((x, y), text, fontname=fontname, fontsize=size, fill=color)

def text_at(x, y, text, size, color, bold=False, fontname=F):
    if bold:
        for dx, dy in ((0, 0), (0.35, 0), (0, 0.35), (0.35, 0.35)):
            page.insert_text((x + dx, y + dy), text, fontname=fontname, fontsize=size, fill=color)
    else:
        page.insert_text((x, y), text, fontname=fontname, fontsize=size, fill=color)

# ================= 顶部品牌区 =================
# 金色地球徽标
cx, cy, r = W / 2, 46, 15
page.draw_circle(fitz.Point(cx, cy), r, color=GOLD, width=1.4)
page.draw_line(fitz.Point(cx - r, cy), fitz.Point(cx + r, cy), color=GOLD, width=0.9)
page.draw_oval(fitz.Rect(cx - r * 0.45, cy - r, cx + r * 0.45, cy + r), color=GOLD, width=0.9)
page.draw_oval(fitz.Rect(cx - r, cy - r * 0.45, cx + r, cy + r * 0.45), color=GOLD, width=0.9)

ctext(88, u"全 球 创 业 者 联 盟", 24, GOLDL, bold=True)
ctext(108, "GEA  |  GLOBAL  ENTREPRENEURS  ALLIANCE", 8.5, GRAY, fontname="helv")

# ================= 大标题 =================
ctext(162, u"城市分会主席", 46, GOLDL, bold=True)
ctext(198, u"全  球  招  募", 22, WHITE, bold=True)

# 金框胶囊
pill_w, pill_h = 350, 26
pr = fitz.Rect((W - pill_w) / 2, 216, (W + pill_w) / 2, 216 + pill_h)
try:
    page.draw_rect(pr, color=GOLD, width=1.1, radius=0.5)
except Exception:
    page.draw_rect(pr, color=GOLD, width=1.1)
ctext(234, u"一城一授 · 每城限一席 · 虚位以待", 13, GOLD, bold=True)

ctext(262, u"让每一位创业者，都能找到一个可以信任的人", 11.5, WHITE)

# ================= 主视觉 =================
hero = fitz.Rect(0, 276, W, 276 + 342)
page.insert_image(hero, filename=ASSET + "hero_globe.png")
# 上下渐隐融入背景
for i in range(14):
    op = 0.55 * (1 - i / 13)
    page.draw_rect(fitz.Rect(0, 276 + i * 2, W, 276 + i * 2 + 2.2), color=None, fill=NAVY, fill_opacity=op)
    page.draw_rect(fitz.Rect(0, 618 - i * 2 - 2.2, W, 618 - i * 2), color=None, fill=NAVY_D, fill_opacity=op)

# ================= 2x2 权益卡片 =================
def icon_medal(x, y, s):
    page.draw_circle(fitz.Point(x, y - s * 0.15), s * 0.55, color=GOLD, width=1.3)
    page.draw_circle(fitz.Point(x, y - s * 0.15), s * 0.28, color=GOLD, width=0.8)
    page.draw_polyline([fitz.Point(x - s * 0.3, y + s * 0.35), fitz.Point(x - s * 0.15, y + s * 0.85),
                        fitz.Point(x, y + s * 0.5)], color=GOLD, width=1.1)
    page.draw_polyline([fitz.Point(x + s * 0.3, y + s * 0.35), fitz.Point(x + s * 0.15, y + s * 0.85),
                        fitz.Point(x, y + s * 0.5)], color=GOLD, width=1.1)

def icon_chart(x, y, s):
    base = y + s * 0.7
    for k, hgt in enumerate((0.5, 0.85, 1.25)):
        bx = x - s * 0.7 + k * s * 0.55
        page.draw_rect(fitz.Rect(bx, base - s * hgt, bx + s * 0.38, base), color=GOLD, width=1.1)
    page.draw_line(fitz.Point(x - s * 0.8, y + s * 0.05), fitz.Point(x + s * 0.55, y - s * 0.75), color=GOLD, width=1.1)
    p = fitz.Point(x + s * 0.55, y - s * 0.75)
    page.draw_polyline([fitz.Point(p.x - s * 0.3, p.y - s * 0.02), p, fitz.Point(p.x - s * 0.05, p.y + s * 0.3)], color=GOLD, width=1.1)

def icon_shield(x, y, s):
    pts = [fitz.Point(x, y - s * 0.8), fitz.Point(x + s * 0.65, y - s * 0.5), fitz.Point(x + s * 0.65, y + s * 0.15),
           fitz.Point(x, y + s * 0.85), fitz.Point(x - s * 0.65, y + s * 0.15), fitz.Point(x - s * 0.65, y - s * 0.5)]
    for a, b in zip(pts, pts[1:] + pts[:1]):
        page.draw_line(a, b, color=GOLD, width=1.3)
    page.draw_polyline([fitz.Point(x - s * 0.28, y), fitz.Point(x - s * 0.05, y + s * 0.28),
                        fitz.Point(x + s * 0.32, y - s * 0.3)], color=GOLD, width=1.4)

def icon_globe(x, y, s):
    page.draw_circle(fitz.Point(x, y), s * 0.75, color=GOLD, width=1.3)
    page.draw_line(fitz.Point(x - s * 0.75, y), fitz.Point(x + s * 0.75, y), color=GOLD, width=0.9)
    page.draw_oval(fitz.Rect(x - s * 0.33, y - s * 0.75, x + s * 0.33, y + s * 0.75), color=GOLD, width=0.9)
    page.draw_oval(fitz.Rect(x - s * 0.75, y - s * 0.33, x + s * 0.75, y + s * 0.33), color=GOLD, width=0.9)

cards = [
    (u"城市独家授权", u"总部授权书＋官方徽章＋授牌", icon_medal),
    (u"经营分润", u"项目结算分润＋会员推荐奖励", icon_chart),
    (u"总部赋能", u"制度工具包·培训·品牌支持", icon_shield),
    (u"全球网络", u"206国资源库·全球主席圈层", icon_globe),
]
cw, ch, gap = 228, 62, 14
x0 = (W - cw * 2 - gap) / 2
y0 = 636
for i, (t, sub, ic) in enumerate(cards):
    rx = x0 + (i % 2) * (cw + gap)
    ry = y0 + (i // 2) * (ch + 12)
    rect = fitz.Rect(rx, ry, rx + cw, ry + ch)
    page.draw_rect(rect, color=None, fill=NAVY2, fill_opacity=0.55)
    try:
        page.draw_rect(rect, color=GOLD, width=1.0, radius=0.12)
    except Exception:
        page.draw_rect(rect, color=GOLD, width=1.0)
    ic(rx + 28, ry + ch / 2, 13)
    text_at(rx + 52, ry + 26, t, 14.5, GOLDL, bold=True)
    text_at(rx + 52, ry + 46, sub, 9, WHITE)

# ================= 金色飘带标题 =================
def ribbon(y, title, w=300):
    x_a, x_b = (W - w) / 2, (W + w) / 2
    page.draw_polyline([fitz.Point(x_a + 10, y), fitz.Point(x_b, y), fitz.Point(x_b - 10, y + 30),
                        fitz.Point(x_a, y + 30), fitz.Point(x_a + 10, y)], color=None, fill=GOLD)
    # 两侧折角
    page.draw_polyline([fitz.Point(x_a + 10, y), fitz.Point(x_a - 6, y + 8), fitz.Point(x_a, y + 30)],
                       color=None, fill=GOLDD)
    page.draw_polyline([fitz.Point(x_b, y), fitz.Point(x_b + 6, y + 22), fitz.Point(x_b - 10, y + 30)],
                       color=None, fill=GOLDD)
    tw = fitz.get_text_length(title, fontname=F, fontsize=17)
    for dx in (0, 0.35):
        page.insert_text(((W - tw) / 2 + dx, y + 21.5), title, fontname=F, fontsize=17, fill=NAVY_D)
    return y + 52

# ---- 主席的使命 ----
y = ribbon(788, u"主 席 的 使 命")
missions = [
    (u"建分会", u"组建并领导城市分会，发展与服务当地会员"),
    (u"接项目", u"登记初审本地项目资源，对接总部智能匹配"),
    (u"守规则", u"执行统一制度与26份标准执行文件，全程可追溯"),
    (u"创业绩", u"达成城市经营指标，主持运营台账与月度复盘"),
]
for i, (tag, txt) in enumerate(missions):
    yy = y + i * 28
    text_at(46, yy, u"第%s项" % u"一二三四"[i], 12.5, GOLD, bold=True)
    text_at(100, yy, txt, 11.5, WHITE)
    if i < 3:
        page.draw_line(fitz.Point(46, yy + 10), fitz.Point(W - 46, yy + 10), color=(0.22, 0.3, 0.45), width=0.5)

# ---- 我们在找这样的人 ----
y = ribbon(y + 4 * 28 + 6, u"我 们 在 找 这 样 的 人")
conds = [
    u"认同「规则先于规模」，诚信记录良好",
    u"具备本地创业者资源与组织运营能力",
    u"成为正式会员并通过总部资格审查",
    u"缴存信用保障金，签署《城市分会授权协议》",
]
for i, c in enumerate(conds):
    yy = y + i * 25
    page.draw_circle(fitz.Point(52, yy - 4), 7, color=GOLD, width=1.1)
    page.draw_polyline([fitz.Point(48.5, yy - 4), fitz.Point(51, yy - 1.2), fitz.Point(55.5, yy - 7)], color=GOLD, width=1.3)
    text_at(68, yy, c, 11.5, WHITE)

# ================= 申请流程 + 二维码 =================
y2 = y + 4 * 25 + 10
block = fitz.Rect(36, y2, W - 36, y2 + 150)
page.draw_rect(block, color=None, fill=NAVY2, fill_opacity=0.5)
try:
    page.draw_rect(block, color=GOLD, width=1.1, radius=0.06)
except Exception:
    page.draw_rect(block, color=GOLD, width=1.1)

text_at(52, y2 + 26, u"申请流程", 15, GOLDL, bold=True)
steps = [u"① 提交申请（留言「城市＋姓名」）", u"② 总部资格审查·15个工作日答复",
         u"③ 面谈评估·签署授权协议", u"④ 缴存分会信用保障金", u"⑤ 总部授牌·分会正式成立"]
for i, s in enumerate(steps):
    text_at(52, y2 + 46 + i * 21, s, 10.5, WHITE)

# 二维码白卡
qr_card = fitz.Rect(W - 36 - 128, y2 + 12, W - 36 - 12, y2 + 142)
try:
    page.draw_rect(qr_card, color=None, fill=WHITE, radius=0.08)
except Exception:
    page.draw_rect(qr_card, color=None, fill=WHITE)
page.insert_image(fitz.Rect(qr_card.x0 + 7, qr_card.y0 + 6, qr_card.x1 - 7, qr_card.y0 + 106),
                  filename=ASSET + "qr_wechat.png")
tw = fitz.get_text_length(u"扫码申请 · 即刻对接", fontname=F, fontsize=9.5)
text_at(qr_card.x0 + (qr_card.width - tw) / 2, qr_card.y0 + 124, u"扫码申请 · 即刻对接", 9.5, (0.1, 0.1, 0.1), bold=True)

# ================= 底部金条宣言 =================
gy = y2 + 160
bar = fitz.Rect(0, gy, W, gy + 34)
page.draw_rect(bar, color=None, fill=GOLD)
tw = fitz.get_text_length(u"GEA 不是又一个圈子，而是让生意真正发生的制度平台", fontname=F, fontsize=13)
for dx in (0, 0.35):
    page.insert_text(((W - tw) / 2 + dx, gy + 22.5), u"GEA 不是又一个圈子，而是让生意真正发生的制度平台",
                     fontname=F, fontsize=13, fill=NAVY_D)

ctext(gy + 54, u"2019年成立于美国旧金山 · 面向全球206个国家与地区 · 规则先于规模", 9.5, GRAY)
ctext(gy + 72, u"发布单位：全球创业者联盟（GEA）总部 · 最终解释权归联盟总部所有", 8, (0.5, 0.57, 0.68))

print("layout bottom =", gy + 74, "/ H =", H)

doc.save(OUT_DIR + u"GEA城市分会主席招募X展架V2（60x160cm印刷版）.pdf")
pm = page.get_pixmap(dpi=400)
pm.save(OUT_DIR + u"GEA城市分会主席招募X展架V2（60x160cm）.png")
print("saved", pm.width, "x", pm.height)
