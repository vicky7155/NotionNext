# -*- coding: utf-8 -*-
"""GEA 城市分会主席招募 X展架（60x160cm 竖版，矢量PDF + 高清PNG）"""
import pymupdf as fitz

W, H = 510, 1360   # 比例 = 60:160
NAVY = (0.043, 0.122, 0.227)
NAVY2 = (0.078, 0.188, 0.345)
GOLD = (0.851, 0.643, 0.255)
GOLDL = (0.957, 0.851, 0.627)
WHITE = (1, 1, 1)
GRAY = (0.78, 0.83, 0.90)
LINE = (0.25, 0.35, 0.5)
F = "china-s"

doc = fitz.open()
page = doc.new_page(width=W, height=H)

# ===== 背景 =====
page.draw_rect(fitz.Rect(0, 0, W, H), color=None, fill=NAVY)
page.draw_rect(fitz.Rect(0, 0, W, 395), color=None, fill=NAVY2)
page.draw_rect(fitz.Rect(0, 0, W, 8), color=None, fill=GOLD)
page.draw_rect(fitz.Rect(0, H - 8, W, H), color=None, fill=GOLD)

def ctext(y, text, size, color, fontname=F):
    tw = fitz.get_text_length(text, fontname=fontname, fontsize=size)
    page.insert_text(((W - tw) / 2, y), text, fontname=fontname, fontsize=size, fill=color)

def ctext_bold(y, text, size, color):
    tw = fitz.get_text_length(text, fontname=F, fontsize=size)
    x = (W - tw) / 2
    for dx, dy in ((0, 0), (0.4, 0), (0, 0.4), (0.4, 0.4)):
        page.insert_text((x + dx, y + dy), text, fontname=F, fontsize=size, fill=color)

# ===== 顶部品牌区 =====
ctext(58, "G E A  |  GLOBAL  ENTREPRENEURS  ALLIANCE", 11, GOLD, fontname="helv")
ctext_bold(108, u"全 球 创 业 者 联 盟", 30, WHITE)

# 主标题框
page.draw_rect(fitz.Rect(52, 140, W - 52, 262), color=GOLD, width=1.6)
page.draw_rect(fitz.Rect(58, 146, W - 58, 256), color=GOLD, width=0.5)
ctext_bold(202, u"城市分会主席", 46, GOLDL)
ctext(240, u"—— 全 球 招 募 ——", 17, WHITE)

ctext_bold(300, u"让每一位创业者，", 16, WHITE)
ctext_bold(326, u"都能找到一个可以信任的人", 16, WHITE)
ctext(362, u"2019年成立于美国旧金山 · 面向全球206个国家与地区", 10.5, GRAY)
ctext(382, u"规 则 先 于 规 模", 11, GOLD)

# ===== 分区 =====
def section(y, title):
    page.draw_rect(fitz.Rect(44, y - 12, 54, y - 2), color=None, fill=GOLD)
    for dx in (0, 0.35):
        page.insert_text((64 + dx, y), title, fontname=F, fontsize=19, fill=GOLDL)
    page.draw_line(fitz.Point(44, y + 10), fitz.Point(W - 44, y + 10), color=LINE, width=0.8)
    return y + 34

def lines(y, items, lh=25, size=12.5):
    for it in items:
        page.insert_text((60, y), u"· " + it, fontname=F, fontsize=size, fill=WHITE)
        y += lh
    return y

y = section(440, u"你的使命")
y = lines(y, [
 u"组建并领导城市分会，发展与服务当地会员",
 u"登记初审本地项目资源，对接总部智能匹配",
 u"执行统一制度与26份标准执行文件",
 u"达成城市经营指标，让每单对接全程可追溯",
])

y = section(y + 22, u"招募条件")
y = lines(y, [
 u"认同「规则先于规模」，诚信记录良好",
 u"具备本地创业者资源与组织运营能力",
 u"成为正式会员并通过总部资格审查",
 u"缴存信用保障金，签署《城市分会授权协议》",
])

y = section(y + 22, u"你将获得")
y = lines(y, [
 u"城市独家授权：总部授权书＋官方徽章＋授牌",
 u"经营分润：项目结算分润与会员推荐奖励",
 u"总部赋能：制度工具包、培训与品牌支持",
 u"全球网络：206国资源库，全球主席圈层",
])

# ===== 申请流程（竖排圆号步骤）=====
y = section(y + 22, u"申请流程")
steps = [u"提交申请（留言「城市＋姓名」）", u"总部资格审查（15个工作日内答复）",
         u"面谈评估 · 签署《城市分会授权协议》", u"缴存分会信用保障金", u"总部授牌，分会正式成立"]
sy = y + 2
for i, s in enumerate(steps):
    cx, cy = 66, sy - 4
    page.draw_circle(fitz.Point(cx, cy), 11, color=GOLD, width=1.2)
    n = str(i + 1)
    nw = fitz.get_text_length(n, fontname="helv", fontsize=12)
    page.insert_text((cx - nw / 2, cy + 4.2), n, fontname="helv", fontsize=12, fill=GOLDL)
    page.insert_text((88, sy), s, fontname=F, fontsize=12.5, fill=WHITE)
    if i < len(steps) - 1:
        page.draw_line(fitz.Point(cx, cy + 13), fitz.Point(cx, cy + 27), color=GOLD, width=1)
    sy += 40

# ===== 底部联系区 =====
fy = sy + 10
page.draw_rect(fitz.Rect(40, fy, W - 40, fy + 150), color=None, fill=NAVY2)
page.draw_rect(fitz.Rect(40, fy, W - 40, fy + 150), color=GOLD, width=1)
ctext_bold(fy + 34, u"一城一授 · 每城限一席 · 虚位以待", 16, GOLDL)
# 二维码占位
qr = fitz.Rect(W / 2 - 38, fy + 50, W / 2 + 38, fy + 126)
page.draw_rect(qr, color=None, fill=WHITE)
tw = fitz.get_text_length(u"二维码", fontname=F, fontsize=11)
page.insert_text(((W - tw) / 2, fy + 92), u"二维码", fontname=F, fontsize=11, fill=(0.3, 0.3, 0.3))
ctext(fy + 141, u"扫码申请 · 或留言「城市＋姓名」", 10.5, GRAY)

ctext(H - 46, u"申请咨询：GEA联盟总部运营管理中心　官网：www.gea-alliance.org（示例）", 9.5, WHITE)
ctext(H - 28, u"发布单位：全球创业者联盟（GEA）总部 · 最终解释权归联盟总部所有", 8.5, (0.55, 0.62, 0.72))

out_pdf = u"/home/user/GEA文件包（正式版V1.0）/GEA城市分会主席招募X展架（60x160cm印刷版）.pdf"
doc.save(out_pdf)
pm = page.get_pixmap(dpi=400)
pm.save(u"/home/user/GEA文件包（正式版V1.0）/GEA城市分会主席招募X展架（60x160cm）.png")
print("banner saved", pm.width, "x", pm.height)
