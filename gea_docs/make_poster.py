# -*- coding: utf-8 -*-
"""GEA 城市分会主席全球招募海报（程序化绘制，文字精准）"""
import pymupdf as fitz

W, H = 540, 872
NAVY = (0.043, 0.122, 0.227)      # #0B1F3A
NAVY2 = (0.078, 0.188, 0.345)     # #143058
GOLD = (0.851, 0.643, 0.255)      # #D9A441
GOLDL = (0.957, 0.851, 0.627)     # #F4D9A0
WHITE = (1, 1, 1)
GRAY = (0.78, 0.83, 0.90)
F = "china-s"

doc = fitz.open()
page = doc.new_page(width=W, height=H)

# ===== 背景 =====
page.draw_rect(fitz.Rect(0, 0, W, H), color=None, fill=NAVY)
page.draw_rect(fitz.Rect(0, 0, W, 270), color=None, fill=NAVY2)
page.draw_rect(fitz.Rect(0, 0, W, 5), color=None, fill=GOLD)
page.draw_rect(fitz.Rect(0, H - 5, W, H), color=None, fill=GOLD)

def ctext(y, text, size, color, fontname=F):
    tw = fitz.get_text_length(text, fontname=fontname, fontsize=size)
    x = (W - tw) / 2
    page.insert_text((x, y), text, fontname=fontname, fontsize=size, fill=color)

def ctext_bold(y, text, size, color):
    """居中加粗：微偏移双重绘制，避免黑描边"""
    tw = fitz.get_text_length(text, fontname=F, fontsize=size)
    x = (W - tw) / 2
    for dx, dy in ((0, 0), (0.35, 0), (0, 0.35), (0.35, 0.35)):
        page.insert_text((x + dx, y + dy), text, fontname=F, fontsize=size, fill=color)

# ===== 顶部标识区 =====
ctext(42, "G E A  |  GLOBAL  ENTREPRENEURS  ALLIANCE", 10, GOLD, fontname="helv")
ctext_bold(86, u"全 球 创 业 者 联 盟", 26, WHITE)

page.draw_rect(fitz.Rect(70, 112, W - 70, 196), color=GOLD, width=1.2)
ctext_bold(152, u"城市分会主席", 34, GOLDL)
ctext(182, u"—— 全 球 招 募 ——", 15, WHITE)

ctext(222, u"让每一位创业者，都能找到一个可以信任的人", 13, WHITE)
ctext(246, u"2019年成立于美国旧金山 · 面向全球206个国家与地区 · 规则先于规模", 9, GRAY)

# ===== 分区函数 =====
def section(y, title):
    page.draw_rect(fitz.Rect(40, y - 10, 48, y - 2), color=None, fill=GOLD)
    for dx in (0, 0.3):
        page.insert_text((56 + dx, y), title, fontname=F, fontsize=15, fill=GOLDL)
    page.draw_line(fitz.Point(40, y + 8), fitz.Point(W - 40, y + 8), color=(0.25, 0.35, 0.5), width=0.6)
    return y + 28

def lines(y, items, lh=19, size=10.5):
    for it in items:
        page.insert_text((56, y), u"· " + it, fontname=F, fontsize=size, fill=WHITE)
        y += lh
    return y

# ===== 你的使命 =====
y = section(300, u"你的使命")
y = lines(y, [
 u"组建并领导城市分会，发展与服务当地会员",
 u"登记与初审本地项目与资源，对接总部智能匹配",
 u"执行联盟统一制度与26份标准执行文件",
 u"达成城市月度经营指标，主持运营台账管理",
])

# ===== 招募条件 =====
y = section(y + 14, u"招募条件")
y = lines(y, [
 u"认同联盟文化与「规则先于规模」，诚信记录良好",
 u"具备本地创业者资源与组织运营能力",
 u"成为联盟正式会员并通过总部资格审查",
 u"缴纳分会信用保障金，签署《城市分会授权协议》",
])

# ===== 你将获得 =====
y = section(y + 14, u"你将获得")
y = lines(y, [
 u"城市独家授权：一城一授，总部授权书＋官方徽章",
 u"分会分润：城市项目结算分润与推荐奖励",
 u"总部赋能：全套制度工具包、培训与品牌支持",
 u"荣誉体系：联盟授勋推荐，进入全球主席圈层",
])

# ===== 申请流程 =====
y = section(y + 14, u"申请流程")
steps = [u"提交申请", u"资格审查", u"签署授权", u"缴存保障金", u"授牌成立"]
bx, bw, bh, gap = 42, 82, 30, 11.5
for i, s in enumerate(steps):
    x0 = bx + i * (bw + gap)
    r = fitz.Rect(x0, y - 8, x0 + bw, y - 8 + bh)
    page.draw_rect(r, color=GOLD, width=0.9)
    tw = fitz.get_text_length(s, fontname=F, fontsize=10)
    page.insert_text((x0 + (bw - tw) / 2, y + 11), s, fontname=F, fontsize=10, fill=GOLDL)
    if i < len(steps) - 1:
        page.insert_text((x0 + bw + 2, y + 10), u"→", fontname=F, fontsize=10, fill=GOLD)

# ===== 底部 =====
fy = y + 48
page.draw_rect(fitz.Rect(40, fy, W - 40, fy + 92), color=None, fill=NAVY2)
page.draw_rect(fitz.Rect(40, fy, W - 40, fy + 92), color=GOLD, width=0.8)
ctext_bold(fy + 26, u"一城一授 · 每城限一席 · 虚位以待", 13, GOLDL)
ctext(fy + 48, u"申请咨询：GEA联盟总部运营管理中心", 10, WHITE)
ctext(fy + 66, u"官网：www.gea-alliance.org（示例）　邮箱：join@gea.org（示例）", 9, GRAY)
ctext(fy + 83, u"留言「城市＋姓名」即刻申请", 9.5, GRAY)

ctext(H - 18, u"发布单位：全球创业者联盟（GEA）总部 · 最终解释权归联盟总部所有", 8, (0.55, 0.62, 0.72))

doc.save(u"/tmp/gea_poster.pdf")
pm = page.get_pixmap(dpi=220)
pm.save(u"/home/user/GEA文件包（正式版V1.0）/GEA城市分会主席全球招募海报.png")
print("poster saved", pm.width, "x", pm.height)
