# -*- coding: utf-8 -*-
"""任務 2：稻翼科技 AeroRice 募資簡報（全部為原生可編輯物件）
python-pptx 產生 deck.pptx -> PowerPoint COM 匯出每頁 PNG
"""
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_LABEL_POSITION
from pptx.oxml.ns import qn
from lxml import etree

HERE = Path(__file__).resolve().parent
FONT = "Microsoft JhengHei"

GREEN = RGBColor(0x1E, 0x5B, 0x3A)
GREEN2 = RGBColor(0x2E, 0x7D, 0x4F)
LEAF = RGBColor(0x7F, 0xB0, 0x4A)
GOLD = RGBColor(0xE8, 0xB1, 0x0A)
INK = RGBColor(0x1F, 0x2A, 0x24)
MUTED = RGBColor(0x6A, 0x76, 0x6E)
CREAM = RGBColor(0xF6, 0xF4, 0xEC)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LINE = RGBColor(0xDD, 0xE2, 0xD8)
PALE = RGBColor(0xE9, 0xF1, 0xE4)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]
SW, SH = prs.slide_width, prs.slide_height


def set_font(run, size, color=INK, bold=False):
    f = run.font
    f.size = Pt(size); f.bold = bold; f.color.rgb = color; f.name = FONT
    rPr = run._r.get_or_add_rPr()
    for tag in ("a:ea", "a:cs"):
        el = rPr.find(qn(tag))
        if el is None:
            el = etree.SubElement(rPr, qn(tag))
        el.set("typeface", FONT)


def text(slide, x, y, w, h, lines, size=18, color=INK, bold=False, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP, spacing=1.15, name=None):
    """lines: str 或 [(文字, size, color, bold), ...]，每個元素一段"""
    tb = slide.shapes.add_textbox(x, y, w, h)
    if name: tb.name = name
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.05)
    tf.margin_top = tf.margin_bottom = Inches(0.03)
    tf.vertical_anchor = anchor
    if isinstance(lines, str):
        lines = [(lines, size, color, bold)]
    for i, ln in enumerate(lines):
        if isinstance(ln, str):
            t, s, c, b = ln, size, color, bold
        else:
            d = [ln[0], size, color, bold]
            for k in range(1, len(ln)): d[k] = ln[k]
            t, s, c, b = d
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = spacing
        r = p.add_run(); r.text = t
        set_font(r, s, c, b)
    return tb


def rect(slide, x, y, w, h, fill, shape=MSO_SHAPE.RECTANGLE, line=None, name=None, radius=None):
    s = slide.shapes.add_shape(shape, x, y, w, h)
    if name: s.name = name
    s.fill.solid(); s.fill.fore_color.rgb = fill
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = line; s.line.width = Pt(1)
    s.shadow.inherit = False
    if radius is not None and shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = radius
    return s


def bg(slide, color=CREAM):
    f = slide.background.fill
    f.solid(); f.fore_color.rgb = color


def header(slide, no, kicker, title):
    rect(slide, Inches(0.6), Inches(0.55), Inches(0.08), Inches(0.9), GOLD, name="標題色條")
    text(slide, Inches(0.85), Inches(0.45), Inches(9), Inches(0.4), f"{no:02d}　{kicker}", 13, GREEN2, True)
    text(slide, Inches(0.85), Inches(0.8), Inches(11.5), Inches(0.75), title, 30, INK, True)


def footer(slide, n):
    text(slide, Inches(0.6), Inches(7.0), Inches(8), Inches(0.3), "稻翼科技 AeroRice ｜ Pre-A 輪募資簡報 2026", 10, MUTED)
    text(slide, Inches(11.7), Inches(7.0), Inches(1.05), Inches(0.3), f"{n} / 6", 10, GREEN, True, align=PP_ALIGN.RIGHT)


# ============ 1. 封面 ============
s = prs.slides.add_slide(BLANK); bg(s, GREEN)
# 右側稻田意象：原生形狀繪製
rect(s, Inches(7.4), 0, Inches(5.933), SH, GREEN2, name="右側底色")
for i in range(9):  # 稻田行
    y = Inches(4.6 + i * 0.34)
    ln = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(7.4), y, SW, y - Inches(0.6))
    ln.line.color.rgb = LEAF; ln.line.width = Pt(2.2)
sun = rect(s, Inches(11.0), Inches(0.9), Inches(1.3), Inches(1.3), GOLD, MSO_SHAPE.OVAL, name="太陽")
# 無人機
cx, cy = Inches(10.0), Inches(3.2)
rect(s, cx - Inches(1.6), cy - Inches(0.06), Inches(3.2), Inches(0.12), WHITE, name="無人機機臂")
rect(s, cx - Inches(0.55), cy - Inches(0.32), Inches(1.1), Inches(0.62), WHITE, MSO_SHAPE.ROUNDED_RECTANGLE, name="無人機機身", radius=0.3)
rect(s, cx - Inches(0.2), cy - Inches(0.12), Inches(0.4), Inches(0.24), GOLD, MSO_SHAPE.OVAL, name="鏡頭")
for dx in (-1.6, 1.6):
    rect(s, cx + Inches(dx) - Inches(0.6), cy - Inches(0.3), Inches(1.2), Inches(0.14), WHITE, MSO_SHAPE.OVAL, name="螺旋槳")
    rect(s, cx + Inches(dx) - Inches(0.05), cy - Inches(0.24), Inches(0.1), Inches(0.24), WHITE, name="槳軸")
# 噴灑錐（掃描範圍）
cone = s.shapes.add_shape(MSO_SHAPE.ISOSCELES_TRIANGLE, cx - Inches(1.2), cy + Inches(0.3), Inches(2.4), Inches(1.5))
cone.fill.solid(); cone.fill.fore_color.rgb = GOLD
from pptx.oxml.ns import qn as _qn
sf = cone.fill._xPr.find(_qn("a:solidFill"))
clr = sf[0]; a = etree.SubElement(clr, _qn("a:alpha")); a.set("val", "28000")
cone.line.fill.background(); cone.name = "噴灑範圍"

text(s, Inches(0.8), Inches(0.8), Inches(6), Inches(0.4), "PRE-A 輪募資簡報 ｜ 2026", 14, GOLD, True)
text(s, Inches(0.8), Inches(1.9), Inches(6.4), Inches(1.0), "稻翼科技", 54, WHITE, True)
text(s, Inches(0.8), Inches(2.9), Inches(6.4), Inches(0.8), "AeroRice", 40, GOLD, True)
text(s, Inches(0.8), Inches(4.0), Inches(6.2), Inches(1.0),
     "為台灣中小型農場打造的\nAI 無人機精準施肥與病蟲害預警 SaaS 平台", 20, RGBColor(0xE4, 0xEE, 0xE0), spacing=1.3)
rect(s, Inches(0.8), Inches(5.55), Inches(0.9), Inches(0.05), GOLD)
text(s, Inches(0.8), Inches(5.75), Inches(6.2), Inches(0.9),
     [("本輪募資　新台幣 6,000 萬元", 18, WHITE, True), ("讓每一公頃稻田，都有自己的 AI 農藝師", 14, RGBColor(0xC9, 0xDB, 0xC3), False)], spacing=1.35)

# ============ 2. 痛點 ============
s = prs.slides.add_slide(BLANK); bg(s)
header(s, 2, "PROBLEM　台灣農業痛點", "人老、地小、藥肥憑經驗：中小農場缺的是「精準」")
cards = [
    ("62.7", "歲", "農業經營者平均年齡", "高齡化使人工噴灑與巡田負擔越來越重，缺工問題逐年惡化。"),
    ("1.1", "公頃", "平均每戶耕地面積", "田區小而分散，大型農機與高價方案難以攤提，中小農場被市場忽略。"),
    ("30", "%", "施肥用藥可節省空間", "施肥與用藥多依經驗全面噴灑，成本高且增加環境負荷（試驗估計值）。"),
]
cw, ch, gap = Inches(3.85), Inches(4.3), Inches(0.38)
x0 = (SW - (cw * 3 + gap * 2)) // 2
for i, (num, unit, label, desc) in enumerate(cards):
    x = x0 + i * (cw + gap); y = Inches(1.95)
    rect(s, x, y, cw, ch, WHITE, MSO_SHAPE.ROUNDED_RECTANGLE, line=LINE, name=f"痛點卡{i+1}", radius=0.06)
    rect(s, x, y, cw, Inches(0.12), [GREEN, GREEN2, GOLD][i], name="卡片色條")
    tb = s.shapes.add_textbox(x + Inches(0.4), y + Inches(0.45), cw - Inches(0.8), Inches(1.5))
    tf = tb.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]
    r = p.add_run(); r.text = num; set_font(r, 72, GREEN, True)
    r = p.add_run(); r.text = " " + unit; set_font(r, 24, GOLD, True)
    text(s, x + Inches(0.4), y + Inches(2.0), cw - Inches(0.8), Inches(0.5), label, 20, INK, True)
    rect(s, x + Inches(0.4), y + Inches(2.6), Inches(0.6), Inches(0.04), LINE)
    text(s, x + Inches(0.4), y + Inches(2.8), cw - Inches(0.8), Inches(1.3), desc, 15, MUTED, spacing=1.35)
text(s, Inches(0.6), Inches(6.45), Inches(12), Inches(0.35),
     "註：前兩項為農業普查常見量級之示意引用，第三項為本公司試驗估計；正式募資文件將附最新官方統計來源。", 10.5, MUTED)
footer(s, 2)

# ============ 3. 解決方案流程 ============
s = prs.slides.add_slide(BLANK); bg(s)
header(s, 3, "SOLUTION　解決方案", "四步驟閉環：從空拍到精準噴灑，最快 48 小時完成")
steps = [
    ("01", "無人機巡田", "多光譜相機每週自動航拍，建立田區影像檔案"),
    ("02", "AI 影像辨識", "辨識缺肥、病斑與蟲害熱點，比對歷史資料"),
    ("03", "處方圖與預警", "產生分區施肥處方圖，提前推播病蟲害警示"),
    ("04", "精準變量噴灑", "依處方圖只噴需要的區塊，作業紀錄自動上雲"),
]
bw, bh, ag = Inches(2.6), Inches(2.95), Inches(0.55)
x0 = (SW - (bw * 4 + ag * 3)) // 2
y = Inches(2.05)
for i, (no, t, d) in enumerate(steps):
    x = x0 + i * (bw + ag)
    fill = [GREEN, GREEN2, RGBColor(0x4E, 0x8F, 0x3E), GOLD][i]
    rect(s, x, y, bw, bh, WHITE, MSO_SHAPE.ROUNDED_RECTANGLE, line=LINE, name=f"步驟{no}", radius=0.07)
    c = rect(s, x + Inches(0.3), y + Inches(0.35), Inches(0.85), Inches(0.85), fill, MSO_SHAPE.OVAL, name=f"步驟編號{no}")
    tf = c.text_frame; tf.margin_left = tf.margin_right = 0
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = no; set_font(r, 20, WHITE if i < 3 else INK, True)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    text(s, x + Inches(0.3), y + Inches(1.38), bw - Inches(0.5), Inches(0.5), t, 20, INK, True)
    text(s, x + Inches(0.3), y + Inches(1.95), bw - Inches(0.55), Inches(0.95), d, 13.5, MUTED, spacing=1.3)
    if i < 3:
        ar = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, x + bw + Inches(0.08), y + bh // 2 - Inches(0.22), ag - Inches(0.16), Inches(0.44))
        ar.fill.solid(); ar.fill.fore_color.rgb = GOLD; ar.line.fill.background(); ar.name = f"流程箭頭{i+1}"
# 回饋迴圈箭頭（彎箭頭）

rect(s, x0, Inches(5.55), bw * 4 + ag * 3, Inches(0.95), GREEN, MSO_SHAPE.ROUNDED_RECTANGLE, name="成效條", radius=0.15)
tb = text(s, x0 + Inches(0.4), Inches(5.6), bw * 4 + ag * 3 - Inches(0.8), Inches(0.85),
          [("試驗田目標成效　｜　肥料用量 −25%　｜　病蟲害提早 7 天預警　｜　每公頃作業時間 −60%", 17, WHITE, True)],
          align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
text(s, Inches(0.6), Inches(6.6), Inches(12), Inches(0.3), "註：成效數字為內部試驗目標值，非保證成果。資料持續回饋 AI 模型，形成越用越準的閉環。", 10.5, MUTED)
footer(s, 3)

# ============ 4. 商業模式比較表 ============
s = prs.slides.add_slide(BLANK); bg(s)
header(s, 4, "BUSINESS MODEL　商業模式比較", "年約 SaaS：讓精準農業的成本，小農也負擔得起")
rows = [
    ("比較項目", "傳統人工噴灑", "單次代噴", "稻翼年約 SaaS"),
    ("收費方式", "自備藥肥＋人力", "每次每公頃計價", "每公頃年費，含巡田與噴灑"),
    ("每公頃年成本（估）", "約 2.0 萬元", "約 1.6 萬元", "約 1.2 萬元"),
    ("用藥施肥精準度", "全面噴灑，憑經驗", "全面噴灑，依委託", "AI 處方圖分區變量"),
    ("病蟲害預警", "無，發現時多已擴散", "無", "每週巡田，提前推播"),
    ("數據與履歷紀錄", "紙本或無", "零散", "自動上雲，可產出產銷履歷"),
]
tx, ty, tw = Inches(0.6), Inches(1.85), Inches(12.13)
gt = s.shapes.add_table(len(rows), 4, tx, ty, tw, Inches(4.5))
gt.name = "商業模式比較表"
tbl = gt.table
widths = [Inches(2.83), Inches(2.9), Inches(2.9), Inches(3.5)]
for i, w in enumerate(widths): tbl.columns[i].width = w
for r in range(len(rows)): tbl.rows[r].height = Inches(0.74 if r else 0.7)
for r, row in enumerate(rows):
    for c, val in enumerate(row):
        cell = tbl.cell(r, c)
        cell.margin_left = cell.margin_right = Inches(0.18)
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf = cell.text_frame; tf.word_wrap = True
        p = tf.paragraphs[0]; p.text = ""
        run = p.add_run(); run.text = val
        if r == 0:
            fill = GOLD if c == 3 else GREEN
            set_font(run, 16, INK if c == 3 else WHITE, True)
        elif c == 3:
            fill = PALE; set_font(run, 15, GREEN, True)
        elif c == 0:
            fill = WHITE; set_font(run, 15, INK, True)
        else:
            fill = WHITE if r % 2 else RGBColor(0xF9, 0xFA, 0xF7); set_font(run, 15, MUTED)
        cell.fill.solid(); cell.fill.fore_color.rgb = fill
# 關閉預設表格樣式的條紋
tblPr = tbl._tbl.tblPr
tblPr.set("bandRow", "0"); tblPr.set("firstRow", "1")
text(s, Inches(0.6), Inches(6.5), Inches(12), Inches(0.35), "註：成本為以 1 公頃水稻、一年兩期作估算之示意值，實際依作物與田區條件調整。", 10.5, MUTED)
footer(s, 4)

# ============ 5. 三年營收預測（原生圖表） ============
s = prs.slides.add_slide(BLANK); bg(s)
header(s, 5, "FINANCIALS　三年營收預測", "三年營收成長逾 11 倍，2028 年突破 1.35 億元")
cd = CategoryChartData()
cd.categories = ["2026 年", "2027 年", "2028 年"]
cd.add_series("營收（萬元）", (1200, 4800, 13500))
gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(0.6), Inches(1.75), Inches(8.0), Inches(4.95), cd)
gf.name = "營收預測圖表"
ch_ = gf.chart
ch_.has_legend = False; ch_.has_title = False
ch_.font.size = Pt(14); ch_.font.name = FONT; ch_.font.color.rgb = MUTED
plot = ch_.plots[0]; plot.gap_width = 70
ser = plot.series[0]
for i, col in enumerate([LEAF, GREEN2, GREEN]):
    pt = ser.points[i]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb = col
plot.has_data_labels = True
dl = plot.data_labels
dl.position = XL_LABEL_POSITION.OUTSIDE_END
dl.font.size = Pt(20); dl.font.bold = True; dl.font.color.rgb = INK; dl.font.name = FONT
for i, lab in enumerate(["1,200 萬", "4,800 萬", "1.35 億"]):
    tf = ser.points[i].data_label.text_frame
    tf.text = lab
    for r in tf.paragraphs[0].runs: set_font(r, 20, INK, True)
    ser.points[i].data_label.position = XL_LABEL_POSITION.OUTSIDE_END
va = ch_.value_axis
va.maximum_scale = 16000; va.minimum_scale = 0; va.major_unit = 4000
va.has_major_gridlines = True
va.major_gridlines.format.line.color.rgb = LINE
va.format.line.fill.background()
va.tick_labels.font.size = Pt(12); va.tick_labels.font.color.rgb = MUTED
va.tick_labels.number_format = '#,##0'; va.tick_labels.number_format_is_linked = False
va.has_title = True
va.axis_title.text_frame.text = "單位：萬元（新台幣）"
for r in va.axis_title.text_frame.paragraphs[0].runs: set_font(r, 12, MUTED)
ca = ch_.category_axis
ca.tick_labels.font.size = Pt(16); ca.tick_labels.font.bold = True; ca.tick_labels.font.color.rgb = INK
ca.format.line.color.rgb = LINE
# 右側說明
kx = Inches(9.0)
kp = [("4.0×", "2027 年成長倍數", "完成中部三縣市、300 戶合作農場"), ("2.8×", "2028 年成長倍數", "擴展至果樹與設施園藝作物"), ("約 11×", "2026→2028 累計成長", "年約續約率目標 85%")]
for i, (n, l, d) in enumerate(kp):
    yy = Inches(1.9 + i * 1.6)
    rect(s, kx, yy, Inches(3.75), Inches(1.4), WHITE, MSO_SHAPE.ROUNDED_RECTANGLE, line=LINE, radius=0.08, name=f"指標卡{i+1}")
    text(s, kx + Inches(0.25), yy + Inches(0.12), Inches(3.3), Inches(0.6), [(n, 28, GREEN, True)])
    text(s, kx + Inches(0.25), yy + Inches(0.72), Inches(3.3), Inches(0.62), [(l, 13.5, INK, True), (d, 11.5, MUTED, False)], spacing=1.1)
footer(s, 5)

# ============ 6. 資金用途與聯絡資訊 ============
s = prs.slides.add_slide(BLANK); bg(s)
header(s, 6, "THE ASK　Pre-A 輪募資", "募資 6,000 萬元：把 AI 農藝師帶進 1,000 座農場")
uses = [("AI 模型研發", 40, 2400), ("市場拓展與業務", 25, 1500), ("無人機機隊與營運", 20, 1200), ("營運周轉金", 15, 900)]
cd = CategoryChartData()
cd.categories = [u[0] for u in uses]
cd.add_series("資金用途", [u[1] / 100 for u in uses])
gf = s.shapes.add_chart(XL_CHART_TYPE.DOUGHNUT, Inches(0.5), Inches(1.75), Inches(4.1), Inches(4.1), cd)
gf.name = "資金用途圖表"
dch = gf.chart; dch.has_legend = False; dch.has_title = False
dplot = dch.plots[0]
cols = [GREEN, GREEN2, LEAF, GOLD]
for i, col in enumerate(cols):
    pt = dplot.series[0].points[i]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb = col
    pt.format.line.color.rgb = CREAM; pt.format.line.width = Pt(2)
dplot.has_data_labels = False
# 甜甜圈洞大小
hole = dch._chartSpace.find(".//" + qn("c:holeSize"))
if hole is None:
    hole = etree.SubElement(dch._chartSpace.find(".//" + qn("c:doughnutChart")), qn("c:holeSize"))
hole.set("val", "58")
text(s, Inches(0.5), Inches(3.3), Inches(4.1), Inches(1.0), [("6,000", 28, GREEN, True), ("萬元", 13, MUTED, False)], align=PP_ALIGN.CENTER, spacing=1.0)
# 用途明細
lx = Inches(4.9)
for i, (n, pct, amt) in enumerate(uses):
    yy = Inches(1.95 + i * 0.98)
    rect(s, lx, yy + Inches(0.1), Inches(0.28), Inches(0.28), cols[i], MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.2)
    text(s, lx + Inches(0.45), yy, Inches(2.6), Inches(0.45), n, 16, INK, True)
    text(s, lx + Inches(0.45), yy + Inches(0.42), Inches(2.6), Inches(0.4), f"{amt:,} 萬元", 12.5, MUTED)
    text(s, lx + Inches(2.9), yy, Inches(1.0), Inches(0.5), f"{pct}%", 20, GREEN, True, align=PP_ALIGN.RIGHT)
text(s, Inches(0.6), Inches(6.05), Inches(8.2), Inches(0.75),
     [("里程碑：18 個月內服務 1,000 座農場、覆蓋 3,000 公頃，達成損益兩平。", 13.5, INK, True)], spacing=1.2)
# 聯絡卡
cx0 = Inches(9.15)
rect(s, cx0, Inches(1.85), Inches(3.6), Inches(4.85), GREEN, MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06, name="聯絡資訊卡")
text(s, cx0 + Inches(0.35), Inches(2.1), Inches(3.0), Inches(0.4), "CONTACT 聯絡我們", 12, GOLD, True)
text(s, cx0 + Inches(0.35), Inches(2.55), Inches(3.0), Inches(0.9), [("林育禾", 24, WHITE, True), ("共同創辦人暨執行長", 13, RGBColor(0xC9, 0xDB, 0xC3), False)], spacing=1.15)
rect(s, cx0 + Inches(0.35), Inches(3.65), Inches(0.6), Inches(0.04), GOLD)
contact = [("Email", "invest@aerorice.example"), ("電話", "(04) 2200-0000"), ("地址", "台中市西屯區（示意地址）"), ("網站", "www.aerorice.example")]
for i, (k, v) in enumerate(contact):
    yy = Inches(3.85 + i * 0.66)
    text(s, cx0 + Inches(0.35), yy, Inches(3.0), Inches(0.62), [(k, 11, RGBColor(0xA9, 0xC4, 0xA2), True), (v, 13.5, WHITE, False)], spacing=1.05)
footer(s, 6)

out = HERE / "deck.pptx"
prs.save(out)
print("saved", out)

# ---------- PowerPoint COM 匯出 PNG ----------
import win32com.client, pythoncom
pythoncom.CoInitialize()
app = win32com.client.DispatchEx("PowerPoint.Application")
try:
    pres = app.Presentations.Open(str(out), ReadOnly=True, Untitled=False, WithWindow=False)
    for i in range(1, pres.Slides.Count + 1):
        pres.Slides(i).Export(str(HERE / f"preview_slide_{i}.png"), "PNG", 1920, 1080)
    print("slides:", pres.Slides.Count)
    pres.Close()
finally:
    app.Quit()
