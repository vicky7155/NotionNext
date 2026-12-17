# -*- coding: utf-8 -*-
"""GEA 城市分会主席全球招募文案（正式版 docx）"""
import docx
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAVY = RGBColor(0x0B, 0x1F, 0x3A)
GOLD = RGBColor(0xB8, 0x86, 0x25)
RED = RGBColor(0xC0, 0x00, 0x00)

def set_font(run, name_cn, size, bold=False, color=None):
    run.font.name = "Times New Roman"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name_cn)
    run.font.size = Pt(size)
    run.font.bold = bold
    if color is not None:
        run.font.color.rgb = color

def para(doc, text, font="仿宋", size=14, bold=False, color=None,
         align=None, indent=True, space_after=6, line=28):
    p = doc.add_paragraph()
    if align is not None:
        p.alignment = align
    pf = p.paragraph_format
    pf.space_after = Pt(space_after)
    pf.line_spacing = Pt(line)
    if indent:
        pf.first_line_indent = Pt(size * 2)
    r = p.add_run(text)
    set_font(r, font, size, bold, color)
    return p

doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
sec.top_margin, sec.bottom_margin = Cm(2.54), Cm(2.54)
sec.left_margin, sec.right_margin = Cm(2.8), Cm(2.6)

# ===== 文头 =====
para(doc, "全球创业者联盟（GEA）", "黑体", 22, True, NAVY,
     WD_ALIGN_PARAGRAPH.CENTER, indent=False, space_after=0, line=36)
para(doc, "城市分会主席全球招募公告", "黑体", 26, True, RED,
     WD_ALIGN_PARAGRAPH.CENTER, indent=False, space_after=4, line=40)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(2)
r = p.add_run("GEA—总部—2026—招募—001号"); set_font(r, "仿宋", 12)
# 红线
pline = doc.add_paragraph(); pline.paragraph_format.space_after = Pt(12)
pPr = pline._p.get_or_add_pPr()
pbdr = OxmlElement("w:pBdr"); bottom = OxmlElement("w:bottom")
bottom.set(qn("w:val"), "single"); bottom.set(qn("w:sz"), "18")
bottom.set(qn("w:color"), "C00000"); pbdr.append(bottom); pPr.append(pbdr)

def h1(text):
    para(doc, text, "黑体", 16, True, NAVY, indent=False, space_after=6, line=30)

def body(text, **kw):
    para(doc, text, "仿宋", 14, **kw)

def item(text):
    para(doc, text, "仿宋", 14, space_after=4)

# ===== 导语 =====
body("让每一位创业者，都能找到一个可以信任的人。")
body("全球创业者联盟（Global Entrepreneurs Alliance，简称GEA）于2019年在美国旧金山发起成立，是面向全球206个国家与地区的国际创业资源对接组织。联盟以「规则先于规模」为治理原则，依托19项统一管理制度与26份标准执行文件，为全球创业者提供项目与资源的登记、评估、匹配、履约管护与结算复盘的全流程保障服务。")
body("为加快全球城市网络布局，经联盟总部研究决定，现面向全球公开招募城市分会主席。一城一授，每城限一席。诚邀有志之士，与联盟共建全球创业者信任网络。")

# ===== 一、职位定位 =====
h1("一、职位定位")
body("城市分会主席是联盟在授权城市的最高负责人与法定代表，经总部授权设立城市分会，全面主持分会的组织建设、会员发展、项目对接与日常运营，是联盟全球网络中承上启下的核心枢纽。")

# ===== 二、主席职责 =====
h1("二、主席职责")
item("（一）组建并领导城市分会，按照《城市分会设立与授权管理办法》《分会运营管理办法》开展工作；")
item("（二）发展、审核与服务本地会员，执行统一的会员入会与考核制度；")
item("（三）登记与初审本地项目及资源需求，对接总部完成评估与匹配；")
item("（四）组织项目对接活动，执行26份标准执行文件，确保每一单对接全程可追溯；")
item("（五）管理分会运营台账与月度经营报表，达成总部下达的城市经营指标；")
item("（六）维护联盟品牌与声誉，执行合规红线与负面清单，守护联盟信用生态。")

# ===== 三、招募条件 =====
h1("三、招募条件")
item("（一）认同联盟文化与「规则先于规模」的治理理念，个人诚信记录良好，无重大违法违规记录；")
item("（二）在授权城市拥有较强的创业者资源、商业人脉与组织动员能力；")
item("（三）具备企业经营、商会运营或大型组织管理经验者优先；")
item("（四）已成为或愿意成为联盟正式会员，并通过总部资格审查；")
item("（五）能够按《分会信用保障金管理办法》缴存分会信用保障金，并签署《城市分会授权协议》；")
item("（六）能够投入必要的时间与精力，长期深耕本城市分会建设。")

# ===== 四、主席权益 =====
h1("四、主席权益")
item("（一）城市独家授权：一城一授，获总部授权书、官方徽章与统一授牌；")
item("（二）经营分润：依照《收益结算与分润管理办法》享有城市项目结算分润与会员推荐奖励；")
item("（三）总部赋能：免费获得全套19项制度与26份执行文件工具包，享受总部培训、系统与品牌支持；")
item("（四）资源优先：优先对接联盟全球项目与资源库，共享206个国家与地区的网络资源；")
item("（五）荣誉晋升：纳入联盟荣誉与授勋体系，优秀主席可进入全球主席圈层并参与联盟治理。")

# ===== 五、申请流程 =====
h1("五、申请流程")
body("提交申请 → 资格审查 → 面谈评估 → 签署《城市分会授权协议》 → 缴存信用保障金 → 总部授牌，分会成立。")
body("申请人须提交个人简历、本地资源说明及拟任城市分会建设计划书，总部自收到完整材料之日起15个工作日内完成审查并答复。")

# ===== 六、联系方式 =====
h1("六、联系方式")
body("受理单位：全球创业者联盟（GEA）总部运营管理中心")
body("申请邮箱：join@gea.org（示例，请替换为实际邮箱）")
body("官方网站：www.gea-alliance.org（示例，请替换为实际网址）")
body("申请方式：留言「城市＋姓名」，即刻开启申请。")

# ===== 落款 =====
doc.add_paragraph()
para(doc, "全球创业者联盟（GEA）总部", "仿宋", 14, align=WD_ALIGN_PARAGRAPH.RIGHT, indent=False, space_after=0)
para(doc, "2026年9月29日", "仿宋", 14, align=WD_ALIGN_PARAGRAPH.RIGHT, indent=False, space_after=12)
para(doc, "本公告最终解释权归全球创业者联盟总部所有。", "宋体", 10.5, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False)

out = u"/home/user/GEA文件包（正式版V1.0）/GEA城市分会主席全球招募公告.docx"
doc.save(out)
print("saved", out)
