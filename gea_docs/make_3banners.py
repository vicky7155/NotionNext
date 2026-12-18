# -*- coding: utf-8 -*-
"""GEA 城市分会主席招募 X展架 三方案（60x160cm 印刷版）
A 王者视角·悬念版   B 权益直给·数字版   C 痛点共鸣版
文字全矢量 => 印刷清晰。
"""
import pymupdf as fitz
import os
from PIL import Image

W, H = 510, 1360
NAVY = (0.043, 0.122, 0.227)
NAVY_D = (0.016, 0.055, 0.11)
NAVY2 = (0.078, 0.188, 0.345)
GOLD = (0.851, 0.643, 0.255)
GOLDL = (0.957, 0.851, 0.627)
GOLDD = (0.63, 0.45, 0.14)
WHITE = (1, 1, 1)
GRAY = (0.80, 0.85, 0.92)
F = "china-s"

ASSET = "/home/user/NotionNext/gea_docs/assets/"
OUT = u"/home/user/GEA文件包（正式版V1.0）/"
os.makedirs(OUT, exist_ok=True)


def new_page(doc):
    return doc.new_page(width=W, height=H)

def grad_bg(page, y0=0, y1=H, c0=NAVY, c1=NAVY_D):
    N = 60
    for i in range(N):
        t = i / (N - 1)
        c = tuple(c0[j] * (1 - t) + c1[j] * t for j in range(3))
        yy0 = y0 + (y1 - y0) * i / N
        page.draw_rect(fitz.Rect(0, yy0 - 1, W, y0 + (y1 - y0) * (i + 1) / N + 1), color=None, fill=c)

def strips(page):
    page.draw_rect(fitz.Rect(0, 0, W, 6), color=None, fill=GOLD)
    page.draw_rect(fitz.Rect(0, H - 6, W, H), color=None, fill=GOLD)

def ctext(page, y, text, size, color, fontname=F, bold=False):
    tw = fitz.get_text_length(text, fontname=fontname, fontsize=size)
    x = (W - tw) / 2
    offs = ((0, 0), (0.4, 0), (0, 0.4), (0.4, 0.4)) if bold else ((0, 0),)
    for dx, dy in offs:
        page.insert_text((x + dx, y + dy), text, fontname=fontname, fontsize=size, fill=color)

def ltext(page, x, y, text, size, color, bold=False, fontname=F):
    offs = ((0, 0), (0.35, 0), (0, 0.35), (0.35, 0.35)) if bold else ((0, 0),)
    for dx, dy in offs:
        page.insert_text((x + dx, y + dy), text, fontname=fontname, fontsize=size, fill=color)

def emblem(page, cx, cy, r, col=GOLD):
    page.draw_circle(fitz.Point(cx, cy), r, color=col, width=1.3)
    page.draw_line(fitz.Point(cx - r, cy), fitz.Point(cx + r, cy), color=col, width=0.8)
    page.draw_oval(fitz.Rect(cx - r * 0.45, cy - r, cx + r * 0.45, cy + r), color=col, width=0.8)
    page.draw_oval(fitz.Rect(cx - r, cy - r * 0.45, cx + r, cy + r * 0.45), color=col, width=0.8)

def qr_card(page, cx, top, w=130, label=u"扫码申请 · 即刻对接"):
    hgt = w + 26
    r = fitz.Rect(cx - w / 2, top, cx + w / 2, top + hgt)
    try:
        page.draw_rect(r, color=None, fill=WHITE, radius=0.07)
    except Exception:
        page.draw_rect(r, color=None, fill=WHITE)
    page.insert_image(fitz.Rect(r.x0 + 7, r.y0 + 6, r.x1 - 7, r.y0 + 6 + (w - 14)),
                      filename=ASSET + "qr_wechat.png")
    tw = fitz.get_text_length(label, fontname=F, fontsize=9.5)
    for dx in (0, 0.3):
        page.insert_text((cx - tw / 2 + dx, r.y1 - 8), label, fontname=F, fontsize=9.5, fill=(0.1, 0.1, 0.1))
    return r

def footer(page, y=H - 24):
    ctext(page, y, u"发布单位：全球创业者联盟（GEA）总部 · 最终解释权归联盟总部所有", 8, (0.5, 0.57, 0.68))

def pill(page, y, text, size=13, w=330, hgt=26, col=GOLD):
    r = fitz.Rect((W - w) / 2, y, (W + w) / 2, y + hgt)
    try:
        page.draw_rect(r, color=col, width=1.1, radius=0.5)
    except Exception:
        page.draw_rect(r, color=col, width=1.1)
    ctext(page, y + hgt / 2 + size * 0.36, text, size, col, bold=True)
    return y + hgt


# ====================================================================
# 方案 A —— 王者视角·悬念版
# ====================================================================
def build_A():
    doc = fitz.open()
    page = new_page(doc)
    grad_bg(page)

    # 全出血人物城市图：中心裁切到 510:830
    src = Image.open(ASSET + "hero_city_figure.png")
    sw, sh = src.size
    target_ar = 510 / 830
    cw = int(sh * target_ar)
    if cw <= sw:
        x0 = (sw - cw) // 2
        crop = src.crop((x0, 0, x0 + cw, sh))
    else:
        ch = int(sw / target_ar)
        crop = src.crop((0, 0, sw, ch))
    crop_path = ASSET + "_cropA.png"
    crop.save(crop_path)
    page.insert_image(fitz.Rect(0, 0, W, 830), filename=crop_path)

    # 顶部压暗 + 品牌
    for i in range(10):
        page.draw_rect(fitz.Rect(0, i * 7, W, i * 7 + 7.5), color=None, fill=NAVY_D, fill_opacity=0.5 * (1 - i / 9))
    emblem(page, W / 2, 40, 13)
    ctext(page, 74, u"全 球 创 业 者 联 盟", 18, GOLDL, bold=True)
    ctext(page, 90, "GEA | GLOBAL ENTREPRENEURS ALLIANCE", 7.5, GRAY, fontname="helv")

    # 底部渐隐进深蓝（文字区）
    for i in range(26):
        t = i / 25
        page.draw_rect(fitz.Rect(0, 560 + i * 10.5, W, 560 + i * 10.5 + 11),
                       color=None, fill=NAVY_D, fill_opacity=min(1.0, t * 1.15))

    # 悬念大标题
    ctext(page, 700, u"这 座 城 市", 52, WHITE, bold=True)
    ctext(page, 768, u"只 授 一 席", 52, GOLDL, bold=True)
    page.draw_line(fitz.Point(165, 796), fitz.Point(W - 165, 796), color=GOLD, width=1.2)
    ctext(page, 826, u"GEA 城市分会主席 · 全球招募", 17, WHITE, bold=True)

    # 三行价值
    vals = [
        (u"城市独家授权", u"总部授权书＋官方徽章＋统一授牌"),
        (u"持续经营分润", u"项目结算分润＋会员推荐奖励"),
        (u"全球资源网络", u"206国资源库 · 全球主席圈层"),
    ]
    y = 880
    for t, s in vals:
        page.draw_circle(fitz.Point(70, y - 5), 3, color=None, fill=GOLD)
        ltext(page, 86, y, t, 16, GOLDL, bold=True)
        ltext(page, 228, y, s, 11.5, WHITE)
        y += 38
    pill(page, y + 2, u"一城一授 · 每城限一席 · 虚位以待")

    # 二维码
    qr_card(page, W / 2, y + 48, 140)
    ctext(page, y + 48 + 166 + 20, u"扫码留言「城市＋姓名」，与总部直接对话", 11, GRAY)
    ctext(page, y + 48 + 166 + 40, u"2019年成立于美国旧金山 · 面向全球206个国家与地区", 9, (0.6, 0.66, 0.76))
    footer(page)
    strips(page)
    doc.save(OUT + u"X展架方案A·王者视角版（60x160cm印刷版）.pdf")
    pm = page.get_pixmap(dpi=330)
    pm.save(OUT + u"X展架方案A·王者视角版.png")
    print("A done", pm.width, pm.height)


# ====================================================================
# 方案 B —— 权益直给·数字版
# ====================================================================
def build_B():
    doc = fitz.open()
    page = new_page(doc)
    grad_bg(page)

    emblem(page, W / 2, 42, 13)
    ctext(page, 76, u"全 球 创 业 者 联 盟", 18, GOLDL, bold=True)
    ctext(page, 92, "GEA | GLOBAL ENTREPRENEURS ALLIANCE", 7.5, GRAY, fontname="helv")

    ctext(page, 146, u"成为 GEA 城市主席", 30, WHITE, bold=True)
    ctext(page, 196, u"你将得到什么？", 40, GOLDL, bold=True)

    # 徽章主视觉
    page.insert_image(fitz.Rect(W / 2 - 105, 216, W / 2 + 105, 426), filename=ASSET + "hero_badge_soft.png")

    pill(page, 440, u"一城一授 · 每城限一席", 13, 280)

    # 01-04 权益块
    bens = [
        (u"01", u"一座城市的独家授权", u"总部授权书＋官方徽章＋统一授牌，你就是GEA在这座城市的唯一代表"),
        (u"02", u"真金白银的经营分润", u"城市项目结算分润＋会员推荐奖励，制度写明，结算透明"),
        (u"03", u"总部全套作战装备", u"19项制度＋26份执行文件工具包，培训、系统、品牌全支持"),
        (u"04", u"206国的全球资源网络", u"优先对接全球项目资源库，进入全球主席圈层"),
    ]
    y = 500
    for num, t, s in bens:
        r = fitz.Rect(40, y, W - 40, y + 86)
        page.draw_rect(r, color=None, fill=NAVY2, fill_opacity=0.5)
        page.draw_rect(fitz.Rect(40, y, 44, y + 86), color=None, fill=GOLD)
        ltext(page, 58, y + 44, num, 30, GOLD, bold=True, fontname="helv")
        ltext(page, 108, y + 34, t, 16.5, GOLDL, bold=True)
        # 描述自动换行（手动分两行）
        if len(s) > 22:
            cut = len(s) // 2
            # 找最近的标点/逗号
            for k in range(cut, min(len(s), cut + 8)):
                if s[k] in u"，。；＋ ":
                    cut = k + 1
                    break
            ltext(page, 108, y + 56, s[:cut], 10, WHITE)
            ltext(page, 108, y + 72, s[cut:], 10, WHITE)
        else:
            ltext(page, 108, y + 58, s, 10, WHITE)
        y += 98

    # 一行流程
    ctext(page, y + 26, u"申请流程", 15, GOLDL, bold=True)
    steps = [u"提交申请", u"资格审查", u"签署授权", u"缴存保障金", u"授牌成立"]
    bx, bw, bh, gp = 38, 78, 26, 11
    sy = y + 42
    for i, s in enumerate(steps):
        x0 = bx + i * (bw + gp)
        rr = fitz.Rect(x0, sy, x0 + bw, sy + bh)
        page.draw_rect(rr, color=GOLD, width=0.9)
        tw = fitz.get_text_length(s, fontname=F, fontsize=9.5)
        ltext(page, x0 + (bw - tw) / 2, sy + 17.5, s, 9.5, GOLDL)
        if i < 4:
            ltext(page, x0 + bw + 1.5, sy + 17, u"→", 9.5, GOLD)

    # 底部 CTA
    gy = sy + 46
    bar = fitz.Rect(0, gy, W, gy + 32)
    page.draw_rect(bar, color=None, fill=GOLD)
    tw = fitz.get_text_length(u"下一个城市主席，为什么不能是你？", fontname=F, fontsize=15)
    for dx in (0, 0.4):
        page.insert_text(((W - tw) / 2 + dx, gy + 22), u"下一个城市主席，为什么不能是你？", fontname=F, fontsize=15, fill=NAVY_D)

    qr = qr_card(page, W / 2, gy + 48, 126)
    ctext(page, qr.y1 + 20, u"扫码留言「城市＋姓名」· 15个工作日内答复", 10.5, GRAY)
    footer(page)
    strips(page)
    doc.save(OUT + u"X展架方案B·权益直给版（60x160cm印刷版）.pdf")
    pm = page.get_pixmap(dpi=330)
    pm.save(OUT + u"X展架方案B·权益直给版.png")
    print("B done", pm.width, pm.height)


# ====================================================================
# 方案 C —— 痛点共鸣版
# ====================================================================
def build_C():
    doc = fitz.open()
    page = new_page(doc)
    grad_bg(page)

    emblem(page, W / 2, 42, 13)
    ctext(page, 76, u"全 球 创 业 者 联 盟", 18, GOLDL, bold=True)
    ctext(page, 92, "GEA | GLOBAL ENTREPRENEURS ALLIANCE", 7.5, GRAY, fontname="helv")

    # 痛点质问
    ctext(page, 152, u"人脉很多，", 38, WHITE, bold=True)
    ctext(page, 206, u"能信的有几个？", 38, GOLDL, bold=True)

    pains = [
        (u"对接靠感情", u"成不成全看缘分"),
        (u"合作像赌局", u"钱投出去没保障"),
        (u"项目出了事", u"没人兜底没人管"),
        (u"分钱就扯皮", u"朋友做成了仇人"),
    ]
    cw, ch, gap = 215, 58, 14
    x0 = (W - cw * 2 - gap) / 2
    y0 = 236
    for i, (t, s) in enumerate(pains):
        rx = x0 + (i % 2) * (cw + gap)
        ry = y0 + (i // 2) * (ch + 12)
        r = fitz.Rect(rx, ry, rx + cw, ry + ch)
        page.draw_rect(r, color=None, fill=NAVY2, fill_opacity=0.55)
        try:
            page.draw_rect(r, color=(0.45, 0.32, 0.12), width=1.0, radius=0.14)
        except Exception:
            page.draw_rect(r, color=(0.45, 0.32, 0.12), width=1.0)
        # X 图标
        cxx, cyy = rx + 26, ry + ch / 2
        page.draw_circle(fitz.Point(cxx, cyy), 10, color=GOLD, width=1.1)
        page.draw_line(fitz.Point(cxx - 4, cyy - 4), fitz.Point(cxx + 4, cyy + 4), color=GOLD, width=1.4)
        page.draw_line(fitz.Point(cxx + 4, cyy - 4), fitz.Point(cxx - 4, cyy + 4), color=GOLD, width=1.4)
        ltext(page, rx + 44, ry + 25, t, 13.5, GOLDL, bold=True)
        ltext(page, rx + 44, ry + 44, s, 10, WHITE)

    # 金条回答
    gy = y0 + 2 * (ch + 12) + 10
    page.draw_rect(fitz.Rect(0, gy, W, gy + 34), color=None, fill=GOLD)
    tw = fitz.get_text_length(u"GEA：把「信任」变成制度，把合作变成闭环", fontname=F, fontsize=14.5)
    for dx in (0, 0.4):
        page.insert_text(((W - tw) / 2 + dx, gy + 23), u"GEA：把「信任」变成制度，把合作变成闭环", fontname=F, fontsize=14.5, fill=NAVY_D)

    # 地球握手视觉
    hero = fitz.Rect(0, gy + 46, W, gy + 46 + 300)
    page.insert_image(hero, filename=ASSET + "hero_globe.png")
    for i in range(12):
        op = 0.5 * (1 - i / 11)
        page.draw_rect(fitz.Rect(0, hero.y0 + i * 2, W, hero.y0 + i * 2 + 2.2), color=None, fill=NAVY, fill_opacity=op)
        page.draw_rect(fitz.Rect(0, hero.y1 - i * 2 - 2.2, W, hero.y1 - i * 2), color=None, fill=NAVY_D, fill_opacity=op)

    # 招募标题
    ty = hero.y1 + 44
    ctext(page, ty, u"城市分会主席 · 全球招募", 26, GOLDL, bold=True)
    pill(page, ty + 16, u"一城一授 · 每城限一席 · 虚位以待", 12.5, 300, 24)

    checks = [
        u"19项制度＋26份执行文件，每一单全程可追溯",
        u"保障金第三方共管，钱是安全的，人是审过的",
        u"城市独家授权＋经营分润＋206国资源网络",
    ]
    y = ty + 60
    for c in checks:
        page.draw_circle(fitz.Point(58, y - 4), 7, color=GOLD, width=1.1)
        page.draw_polyline([fitz.Point(54.5, y - 4), fitz.Point(57, y - 1.2), fitz.Point(61.5, y - 7)], color=GOLD, width=1.3)
        ltext(page, 74, y, c, 11.5, WHITE)
        y += 27

    qr = qr_card(page, W / 2, y + 8, 128)
    ctext(page, qr.y1 + 19, u"扫码留言「城市＋姓名」· 15个工作日内答复", 10.5, GRAY)
    ctext(page, qr.y1 + 38, u"2019年成立于美国旧金山 · 面向全球206个国家与地区 · 规则先于规模", 8.5, (0.6, 0.66, 0.76))
    footer(page)
    strips(page)
    doc.save(OUT + u"X展架方案C·痛点共鸣版（60x160cm印刷版）.pdf")
    pm = page.get_pixmap(dpi=330)
    pm.save(OUT + u"X展架方案C·痛点共鸣版.png")
    print("C done", pm.width, pm.height)


build_A()
build_B()
build_C()
print("ALL DONE")
