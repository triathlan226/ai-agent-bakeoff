import os
import pathlib
import win32com.client
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION
from pptx.chart.data import CategoryChartData

BASE_DIR = pathlib.Path(__file__).resolve().parent
FONT_NAME = "Microsoft JhengHei"

# Brand Palette: AeroRice 稻翼科技
C_DEEP_GREEN = RGBColor(0x15, 0x3B, 0x2E)
C_MID_GREEN = RGBColor(0x2E, 0x7D, 0x52)
C_LIGHT_GREEN = RGBColor(0xE8, 0xF3, 0xEC)
C_GOLD = RGBColor(0xE0, 0x9F, 0x3E)
C_GOLD_SOFT = RGBColor(0xFB, 0xF1, 0xDC)
C_CREAM = RGBColor(0xF7, 0xF5, 0xEE)
C_WHITE = RGBColor(0xFF, 0xFF, 0xFF)
C_DARK = RGBColor(0x1F, 0x29, 0x33)
C_MUTED = RGBColor(0x52, 0x60, 0x6D)
C_BORDER = RGBColor(0xD9, 0xE2, 0xDC)
C_ALERT = RGBColor(0xC0, 0x56, 0x21)


def set_slide_bg(slide, color):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_textbox(slide, left, top, width, height, text, font_size=14, bold=False, color=C_DARK, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = Inches(0.06)
    tf.margin_right = Inches(0.06)
    tf.margin_top = Inches(0.04)
    tf.margin_bottom = Inches(0.04)
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.name = FONT_NAME
    run.font.size = Pt(font_size)
    run.font.bold = bold
    run.font.color.rgb = color
    return tb


def add_header(slide, kicker, title, slide_num):
    # Top accent bar
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.10))
    bar.fill.solid()
    bar.fill.fore_color.rgb = C_DEEP_GREEN
    bar.line.fill.background()

    add_textbox(slide, Inches(0.7), Inches(0.32), Inches(6.0), Inches(0.32), kicker, font_size=11, bold=True, color=C_MID_GREEN)
    add_textbox(slide, Inches(0.7), Inches(0.62), Inches(10.8), Inches(0.62), title, font_size=26, bold=True, color=C_DEEP_GREEN)

    # Bottom footer
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.7), Inches(6.95), Inches(11.933), Inches(0.018))
    line.fill.solid()
    line.fill.fore_color.rgb = C_BORDER
    line.line.fill.background()

    add_textbox(slide, Inches(0.7), Inches(7.02), Inches(8.0), Inches(0.32), "稻翼科技 AeroRice｜Pre-A 輪募資簡報（Confidential）", font_size=10, color=C_MUTED)
    add_textbox(slide, Inches(11.0), Inches(7.02), Inches(1.633), Inches(0.32), f"{slide_num} / 6", font_size=10, bold=True, color=C_DEEP_GREEN, align=PP_ALIGN.RIGHT)


def add_rounded_card(slide, left, top, width, height, fill_color=C_WHITE, border_color=C_BORDER, radius=0.05):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.adjustments[0] = radius
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if border_color:
        shape.line.color.rgb = border_color
        shape.line.width = Pt(1.25)
    else:
        shape.line.fill.background()
    return shape


def build_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # ==========================================================
    # SLIDE 1: Cover
    # ==========================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s1, C_DEEP_GREEN)

    # Decorative geometric rice-field bands (native shapes)
    deco1 = s1.shapes.add_shape(MSO_SHAPE.OVAL, Inches(9.4), Inches(-1.2), Inches(5.2), Inches(5.2))
    deco1.fill.solid()
    deco1.fill.fore_color.rgb = RGBColor(0x1D, 0x4D, 0x3C)
    deco1.line.fill.background()

    deco2 = s1.shapes.add_shape(MSO_SHAPE.OVAL, Inches(10.5), Inches(3.8), Inches(4.0), Inches(4.0))
    deco2.fill.solid()
    deco2.fill.fore_color.rgb = RGBColor(0x25, 0x61, 0x4B)
    deco2.line.fill.background()

    # Gold accent pill
    pill = add_rounded_card(s1, Inches(0.9), Inches(1.25), Inches(3.35), Inches(0.45), fill_color=C_GOLD, border_color=None, radius=0.5)
    add_textbox(s1, Inches(0.9), Inches(1.25), Inches(3.35), Inches(0.45), "PRE-A ROUND｜募資簡報 2026", font_size=12, bold=True, color=C_DEEP_GREEN, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

    add_textbox(s1, Inches(0.9), Inches(2.0), Inches(9.2), Inches(1.0), "稻翼科技 AeroRice", font_size=50, bold=True, color=C_WHITE)
    add_textbox(s1, Inches(0.9), Inches(3.15), Inches(9.2), Inches(1.1), "為台灣中小型農場打造的\nAI 無人機精準施肥與病蟲害預警 SaaS 平台", font_size=26, bold=True, color=C_GOLD)

    # Divider line
    div = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.9), Inches(4.6), Inches(4.5), Inches(0.05))
    div.fill.solid()
    div.fill.fore_color.rgb = C_MID_GREEN
    div.line.fill.background()

    # Key cover tags
    tags = [
        ("目標市場", "台灣 77 萬公頃耕地與中小型農友"),
        ("核心技術", "多光譜影像 AI ＋ 變量處方派飛"),
        ("募資目標", "Pre-A 輪新台幣 6,000 萬元"),
    ]
    for i, (k, v) in enumerate(tags):
        x = Inches(0.9 + i * 3.85)
        card = add_rounded_card(s1, x, Inches(5.15), Inches(3.55), Inches(1.25), fill_color=RGBColor(0x1C, 0x4B, 0x3B), border_color=RGBColor(0x36, 0x7A, 0x60), radius=0.08)
        add_textbox(s1, x + Inches(0.22), Inches(5.32), Inches(3.1), Inches(0.35), k, font_size=12, bold=True, color=C_GOLD)
        add_textbox(s1, x + Inches(0.22), Inches(5.68), Inches(3.1), Inches(0.55), v, font_size=14, bold=False, color=C_WHITE)

    # ==========================================================
    # SLIDE 2: 台灣農業痛點 (3 大字數據卡)
    # ==========================================================
    s2 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s2, C_CREAM)
    add_header(s2, "01｜MARKET PAIN POINTS", "台灣中小型農場面臨的三大結構性痛點", 2)

    add_textbox(s2, Inches(0.7), Inches(1.38), Inches(11.9), Inches(0.45), "全台逾八成農場耕作面積小於 2 公頃，傳統經驗農法在缺工與極端氣候下面臨獲利雙重夾殺。", font_size=15, color=C_MUTED)

    pain_cards = [
        {
            "tag": "痛點一｜勞動力斷層",
            "stat": "64.5 歲",
            "headline": "農民高齡化與季節性缺工",
            "desc": "農村青壯勞力外流，傳統背負式人工施肥與噴藥工資年增 15%，尖峰農忙期更面臨有錢找不到代工的困境。",
            "accent": C_DEEP_GREEN,
            "badge_bg": C_LIGHT_GREEN,
        },
        {
            "tag": "痛點二｜資材過度耗損",
            "stat": "30%–40%",
            "headline": "傳統齊頭式施肥噴藥浪費",
            "desc": "缺乏田間肥力空間差異資訊，農友習慣「全區均勻重肥重藥」，不僅推升肥料農藥成本，更造成土壤酸化與藥殘風險。",
            "accent": C_GOLD,
            "badge_bg": C_GOLD_SOFT,
        },
        {
            "tag": "痛點三｜災損反應滯後",
            "stat": "7–14 天",
            "headline": "人工巡田病蟲害發現延誤",
            "desc": "稻熱病、飛蝨等病蟲害初期肉眼難察覺，等到田邊出現明顯枯黃往往已擴散 1–2 週，導致減產 18%–25%。",
            "accent": C_ALERT,
            "badge_bg": RGBColor(0xFD, 0xED, 0xE6),
        },
    ]

    for i, c in enumerate(pain_cards):
        x = Inches(0.7 + i * 4.08)
        y = Inches(2.08)
        w = Inches(3.78)
        h = Inches(4.55)
        add_rounded_card(s2, x, y, w, h, fill_color=C_WHITE, border_color=C_BORDER, radius=0.05)

        # Top stripe
        stripe = s2.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, Inches(0.12))
        stripe.fill.solid()
        stripe.fill.fore_color.rgb = c["accent"]
        stripe.line.fill.background()

        # Tag badge
        add_rounded_card(s2, x + Inches(0.28), y + Inches(0.35), Inches(2.15), Inches(0.38), fill_color=c["badge_bg"], border_color=None, radius=0.45)
        add_textbox(s2, x + Inches(0.28), y + Inches(0.35), Inches(2.15), Inches(0.38), c["tag"], font_size=11.5, bold=True, color=c["accent"], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

        # Big stat
        add_textbox(s2, x + Inches(0.28), y + Inches(0.95), Inches(3.22), Inches(0.95), c["stat"], font_size=44, bold=True, color=c["accent"])
        # Headline
        add_textbox(s2, x + Inches(0.28), y + Inches(2.02), Inches(3.22), Inches(0.55), c["headline"], font_size=17, bold=True, color=C_DEEP_GREEN)
        # Desc
        add_textbox(s2, x + Inches(0.28), y + Inches(2.65), Inches(3.22), Inches(1.65), c["desc"], font_size=13.5, color=C_MUTED)

    # ==========================================================
    # SLIDE 3: 解決方案 (原生形狀與箭頭 4 步驟流程圖)
    # ==========================================================
    s3 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s3, C_CREAM)
    add_header(s3, "02｜OUR SOLUTION", "稻翼 SaaS 解決方案：AI 驅動的四步驟精準農事閉環", 3)

    add_textbox(s3, Inches(0.7), Inches(1.38), Inches(11.9), Inches(0.45), "農友免買昂貴無人機與軟體，透過 LINE／網頁一鍵預約，將「看天吃飯」轉化為數據化的週期性精準管理。", font_size=15, color=C_MUTED)

    steps = [
        ("01", "多光譜空拍巡檢", "每 10–14 天由合作飛手或自有聯隊執行 15 分鐘自主航線巡田，即時擷取 RGB 與 NDVI 植被光譜影像。", C_DEEP_GREEN),
        ("02", "AI 病害肥力診斷", "雲端農業視覺模型自動辨識氮素缺口、稻熱病早期熱點與雜草分布，4 小時內產出分區處方健康圖。", C_MID_GREEN),
        ("03", "處方圖自動派飛", "一鍵生成植保機「變量噴灑處方圖（VRA）」，只對病灶與缺肥網格精準施作，省藥省肥 32%。", C_GOLD),
        ("04", "成效追蹤與履歷", "施作前後長勢對比與用藥紀錄自動同步產銷履歷平台，協助農會與契作集團溢價收購。", C_DEEP_GREEN),
    ]

    step_w = Inches(2.58)
    step_h = Inches(3.55)
    gap = Inches(0.54)
    start_x = Inches(0.7)
    top_y = Inches(2.15)

    for i, (num, stitle, sdesc, scolor) in enumerate(steps):
        sx = start_x + i * (step_w + gap)
        add_rounded_card(s3, sx, top_y, step_w, step_h, fill_color=C_WHITE, border_color=C_BORDER, radius=0.06)

        # Header band inside step card
        band = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, sx, top_y, step_w, Inches(0.72))
        band.adjustments[0] = 0.08
        band.fill.solid()
        band.fill.fore_color.rgb = scolor
        band.line.fill.background()

        # Circle number badge
        badge = s3.shapes.add_shape(MSO_SHAPE.OVAL, sx + Inches(0.18), top_y + Inches(0.14), Inches(0.44), Inches(0.44))
        badge.fill.solid()
        badge.fill.fore_color.rgb = C_WHITE
        badge.line.fill.background()
        add_textbox(s3, sx + Inches(0.18), top_y + Inches(0.14), Inches(0.44), Inches(0.44), num, font_size=13, bold=True, color=scolor, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

        add_textbox(s3, sx + Inches(0.70), top_y + Inches(0.12), step_w - Inches(0.80), Inches(0.48), stitle, font_size=14.5, bold=True, color=C_WHITE, anchor=MSO_ANCHOR.MIDDLE)
        add_textbox(s3, sx + Inches(0.22), top_y + Inches(0.95), step_w - Inches(0.44), Inches(2.35), sdesc, font_size=13.5, color=C_DARK)

        # Native arrow between steps
        if i < 3:
            ax = sx + step_w + Inches(0.09)
            ay = top_y + Inches(1.52)
            arrow = s3.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, ax, ay, Inches(0.36), Inches(0.42))
            arrow.fill.solid()
            arrow.fill.fore_color.rgb = C_GOLD
            arrow.line.fill.background()

    # Bottom value bar
    vbar = add_rounded_card(s3, Inches(0.7), Inches(5.98), Inches(11.933), Inches(0.72), fill_color=C_LIGHT_GREEN, border_color=C_MID_GREEN, radius=0.15)
    add_textbox(s3, Inches(0.95), Inches(5.98), Inches(11.4), Inches(0.72), "實證田區成效（2025 雲林／彰化 120 場試點）：平均每公頃節省農藥肥料成本 32%、減省巡田工時 75%、稻穀產量提升 11.4%。", font_size=14, bold=True, color=C_DEEP_GREEN, anchor=MSO_ANCHOR.MIDDLE)

    # ==========================================================
    # SLIDE 4: 商業模式比較 (原生表格)
    # ==========================================================
    s4 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s4, C_CREAM)
    add_header(s4, "03｜BUSINESS MODEL COMPARISON", "商業模式比較：稻翼年約 SaaS 創造高黏著與單位經濟優勢", 4)

    add_textbox(s4, Inches(0.7), Inches(1.38), Inches(11.9), Inches(0.45), "相較傳統人力與一次性代噴僅賺取勞務費，稻翼以「每分地年費訂閱」結合演算法處方圖，大幅降低農民導入門檻。", font_size=15, color=C_MUTED)

    rows, cols = 6, 4
    tbl_shape = s4.shapes.add_table(rows, cols, Inches(0.7), Inches(2.05), Inches(11.933), Inches(4.55))
    table = tbl_shape.table
    col_widths = [Inches(2.433), Inches(3.0), Inches(3.0), Inches(3.5)]
    for idx, w in enumerate(col_widths):
        table.columns[idx].width = w

    headers = ["比較維度", "傳統人工噴灑", "單次代噴服務", "稻翼年約 SaaS（推薦）"]
    data_rows = [
        ["收費與合約模式", "按日計酬／人力包工，每次每分地約 NT$ 800–1,200", "按次按面積計費，單次每分地約 NT$ 450–600", "年約訂閱制 NT$ 1,800／分地·年（含定期巡檢＋處方派飛）"],
        ["決策依據與精準度", "依賴老師傅目視經驗，全田均勻重肥重藥", "僅執行「代客噴灑」，無事前偵測與處方圖", "AI 多光譜變量處方（VRA），僅針對缺肥／病灶精準施作"],
        ["病蟲害預警能力", "發現時往往已擴散 7–14 天，錯過防治黃金期", "被動接單，農民發現異常才叫飛手", "每 10 天定期空拍預警，提早 7 天鎖定早期熱點"],
        ["資材與人力成本", "農藥肥料浪費 30%–40%，缺工風險極高", "省去體力負擔，但資材仍全區施作無減量", "綜合農藥肥料成本降 32%，全年省工 75% 以上"],
        ["數據資產與履歷", "紙本或無紀錄，難以對接契作與 ESG", "僅留存飛航軌跡，無作物健康累積資料", "自動彙整作物生長曲線、用藥履歷與碳排減量報告"],
    ]

    for c_idx, h_text in enumerate(headers):
        cell = table.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = C_GOLD if c_idx == 3 else C_DEEP_GREEN
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER if c_idx > 0 else PP_ALIGN.LEFT
        run = p.add_run()
        run.text = h_text
        run.font.name = FONT_NAME
        run.font.size = Pt(14)
        run.font.bold = True
        run.font.color.rgb = C_DEEP_GREEN if c_idx == 3 else C_WHITE

    for r_idx, row_vals in enumerate(data_rows, start=1):
        for c_idx, val in enumerate(row_vals):
            cell = table.cell(r_idx, c_idx)
            cell.fill.solid()
            if c_idx == 3:
                cell.fill.fore_color.rgb = C_LIGHT_GREEN if r_idx % 2 == 1 else RGBColor(0xDC, 0xEC, 0xE2)
            else:
                cell.fill.fore_color.rgb = C_WHITE if r_idx % 2 == 1 else RGBColor(0xF3, 0xF1, 0xEA)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = Inches(0.14)
            cell.margin_right = Inches(0.14)
            cell.margin_top = Inches(0.08)
            cell.margin_bottom = Inches(0.08)
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT
            run = p.add_run()
            run.text = val
            run.font.name = FONT_NAME
            run.font.size = Pt(12.5)
            run.font.bold = (c_idx == 0 or c_idx == 3)
            run.font.color.rgb = C_DEEP_GREEN if c_idx in (0, 3) else C_DARK

    # ==========================================================
    # SLIDE 5: 三年營收預測 (原生 PPT 圖表)
    # ==========================================================
    s5 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s5, C_CREAM)
    add_header(s5, "04｜FINANCIAL PROJECTION", "三年營收預測：SaaS 續約複利與農會通路放量（2026–2028）", 5)

    # Left card holding native chart
    add_rounded_card(s5, Inches(0.7), Inches(1.50), Inches(7.75), Inches(5.15), fill_color=C_WHITE, border_color=C_BORDER, radius=0.04)

    chart_data = CategoryChartData()
    chart_data.categories = ["2026 年", "2027 年", "2028 年"]
    chart_data.add_series("預估年營收（新台幣萬元）", (1200, 4800, 13500))

    chart_frame = s5.shapes.add_chart(
        XL_CHART_TYPE.COLUMN_CLUSTERED,
        Inches(0.95),
        Inches(1.75),
        Inches(7.25),
        Inches(4.65),
        chart_data,
    )
    chart = chart_frame.chart
    chart.has_legend = False
    chart.has_title = True
    chart.chart_title.text_frame.text = "稻翼科技三年營收預測（新台幣萬元）"
    chart.chart_title.text_frame.paragraphs[0].font.name = FONT_NAME
    chart.chart_title.text_frame.paragraphs[0].font.size = Pt(16)
    chart.chart_title.text_frame.paragraphs[0].font.bold = True
    chart.chart_title.text_frame.paragraphs[0].font.color.rgb = C_DEEP_GREEN

    plot = chart.plots[0]
    plot.gap_width = 85
    plot.has_data_labels = True
    series = plot.series[0]
    series.format.fill.solid()
    series.format.fill.fore_color.rgb = C_MID_GREEN
    # Highlight 2028 point in deep green / gold
    series.points[2].format.fill.solid()
    series.points[2].format.fill.fore_color.rgb = C_DEEP_GREEN

    custom_labels = ["1,200 萬", "4,800 萬", "1.35 億"]
    for idx, lbl in enumerate(custom_labels):
        dl = series.points[idx].data_label
        dl.position = XL_LABEL_POSITION.OUTSIDE_END
        dl.text_frame.text = lbl
        dl.text_frame.paragraphs[0].font.name = FONT_NAME
        dl.text_frame.paragraphs[0].font.size = Pt(14)
        dl.text_frame.paragraphs[0].font.bold = True
        dl.text_frame.paragraphs[0].font.color.rgb = C_DEEP_GREEN

    val_axis = chart.value_axis
    val_axis.maximum_scale = 16000
    val_axis.minimum_scale = 0
    val_axis.major_unit = 4000
    val_axis.has_major_gridlines = True
    val_axis.major_gridlines.format.line.color.rgb = RGBColor(0xE2, 0xE8, 0xF0)
    val_axis.tick_labels.font.name = FONT_NAME
    val_axis.tick_labels.font.size = Pt(11)
    val_axis.tick_labels.font.color.rgb = C_MUTED

    cat_axis = chart.category_axis
    cat_axis.tick_labels.font.name = FONT_NAME
    cat_axis.tick_labels.font.size = Pt(13)
    cat_axis.tick_labels.font.bold = True
    cat_axis.tick_labels.font.color.rgb = C_DEEP_GREEN

    # Right column KPI cards
    rev_cards = [
        ("2026 年｜種子轉商業化", "NT$ 1,200 萬", "簽約耕作面積 6,500 分地（650 公頃），驗證 6 家地方農會與稻米產銷班標準交付流程。", C_MID_GREEN),
        ("2027 年｜區域複製期", "NT$ 4,800 萬 (YoY 4x)", "拓展至中南部五大糧倉縣市，累積 2.6 萬分地，高毛利 SaaS 續約收入佔比達 78%。", C_GOLD),
        ("2028 年｜規模獲利期", "NT$ 1.35 億 (3年CAGR 235%)", "導入高附加價值果蔬與茶園模組並輸出東南亞試驗，簽約突破 7.2 萬分地，達成單年損益兩平。", C_DEEP_GREEN),
    ]
    for i, (rtitle, rnum, rdesc, rcol) in enumerate(rev_cards):
        ry = Inches(1.50 + i * 1.78)
        add_rounded_card(s5, Inches(8.72), ry, Inches(3.91), Inches(1.58), fill_color=C_WHITE, border_color=C_BORDER, radius=0.06)
        bar_l = s5.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(8.72), ry, Inches(0.11), Inches(1.58))
        bar_l.fill.solid()
        bar_l.fill.fore_color.rgb = rcol
        bar_l.line.fill.background()

        add_textbox(s5, Inches(8.96), ry + Inches(0.12), Inches(3.55), Inches(0.30), rtitle, font_size=11.5, bold=True, color=C_MUTED)
        add_textbox(s5, Inches(8.96), ry + Inches(0.42), Inches(3.55), Inches(0.42), rnum, font_size=16.5, bold=True, color=rcol)
        add_textbox(s5, Inches(8.96), ry + Inches(0.88), Inches(3.55), Inches(0.62), rdesc, font_size=11.5, color=C_DARK)

    # ==========================================================
    # SLIDE 6: Pre-A 輪募資 6,000 萬與聯絡資訊
    # ==========================================================
    s6 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s6, C_CREAM)
    add_header(s6, "05｜FUNDRAISING & CONTACT", "Pre-A 輪募資計畫：NT$ 6,000 萬資金用途與 18 個月里程碑", 6)

    # Left card: native doughnut chart
    add_rounded_card(s6, Inches(0.7), Inches(1.50), Inches(6.25), Inches(5.15), fill_color=C_WHITE, border_color=C_BORDER, radius=0.04)
    add_textbox(s6, Inches(0.98), Inches(1.72), Inches(5.6), Inches(0.42), "資金用途配置（總額 NT$ 6,000 萬）", font_size=17, bold=True, color=C_DEEP_GREEN)

    fund_data = CategoryChartData()
    fund_data.categories = [
        "AI 模型研發 2,400萬 (40%)",
        "農會通路拓展 1,800萬 (30%)",
        "機隊與維運 1,200萬 (20%)",
        "營運與認證 600萬 (10%)",
    ]
    fund_data.add_series("資金配置", (40, 30, 20, 10))

    d_frame = s6.shapes.add_chart(
        XL_CHART_TYPE.DOUGHNUT,
        Inches(0.90),
        Inches(2.15),
        Inches(5.85),
        Inches(4.30),
        fund_data,
    )
    d_chart = d_frame.chart
    d_chart.has_title = False
    d_chart.has_legend = True
    d_chart.legend.position = XL_LEGEND_POSITION.BOTTOM
    d_chart.legend.include_in_layout = False
    d_chart.legend.font.name = FONT_NAME
    d_chart.legend.font.size = Pt(11)
    d_chart.legend.font.color.rgb = C_DARK

    d_plot = d_chart.plots[0]
    d_plot.has_data_labels = True
    d_series = d_plot.series[0]
    slice_colors = [C_DEEP_GREEN, C_MID_GREEN, C_GOLD, RGBColor(0x9C, 0xB3, 0xC9)]
    amounts = ["40%", "30%", "20%", "10%"]
    for idx, col in enumerate(slice_colors):
        pt = d_series.points[idx]
        pt.format.fill.solid()
        pt.format.fill.fore_color.rgb = col
        dl = pt.data_label
        dl.text_frame.text = amounts[idx]
        p = dl.text_frame.paragraphs[0]
        p.font.name = FONT_NAME
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = C_WHITE if idx in (0, 1) else C_DEEP_GREEN
        for run in p.runs:
            run.font.name = FONT_NAME
            run.font.size = Pt(13)
            run.font.bold = True
            run.font.color.rgb = C_WHITE if idx in (0, 1) else C_DEEP_GREEN

    # Right top: 18-month milestones
    add_rounded_card(s6, Inches(7.20), Inches(1.50), Inches(5.43), Inches(2.85), fill_color=C_WHITE, border_color=C_BORDER, radius=0.05)
    add_textbox(s6, Inches(7.48), Inches(1.70), Inches(4.9), Inches(0.40), "18 個月核心里程碑（Milestones）", font_size=16, bold=True, color=C_DEEP_GREEN)
    milestones = [
        "• M1–M6：擴建多作物（水稻＋玉米＋茶園）光譜影像資料庫至 50 萬筆",
        "• M7–M12：簽約 20 家地方農會與契作集團，達成 15,000 分地訂閱",
        "• M13–M18：取得農藥減量 ESG 碳權方法學驗證，年化營收突破 4,800 萬",
    ]
    for idx, m in enumerate(milestones):
        add_textbox(s6, Inches(7.48), Inches(2.22 + idx * 0.66), Inches(4.9), Inches(0.60), m, font_size=13, color=C_DARK)

    # Right bottom: Contact card
    add_rounded_card(s6, Inches(7.20), Inches(4.55), Inches(5.43), Inches(2.10), fill_color=C_DEEP_GREEN, border_color=None, radius=0.05)
    add_textbox(s6, Inches(7.48), Inches(4.73), Inches(4.9), Inches(0.40), "聯絡我們｜歡迎預約田間實飛展示", font_size=16, bold=True, color=C_GOLD)
    contact_lines = (
        "稻翼科技股份有限公司 AeroRice Inc.\n"
        "共同創辦人暨執行長：林柏翰（Demo Contact）\n"
        "Email：ir@aerorice.tw  ｜  電話：+886-4-2350-8899\n"
        "營運總部：台中市西屯區台灣大道四段 1000 號 12 樓"
    )
    add_textbox(s6, Inches(7.48), Inches(5.18), Inches(4.95), Inches(1.35), contact_lines, font_size=12.5, color=C_WHITE)

    pptx_path = BASE_DIR / "deck.pptx"
    prs.save(str(pptx_path))
    print(f"Saved {pptx_path}")
    return pptx_path


def export_slides_via_powerpoint(pptx_path: pathlib.Path):
    abs_pptx = str(pptx_path.resolve())
    ppt_app = win32com.client.Dispatch("PowerPoint.Application")
    presentation = None
    try:
        presentation = ppt_app.Presentations.Open(abs_pptx, ReadOnly=True, Untitled=False, WithWindow=False)
        print(f"PowerPoint opened {presentation.Slides.Count} slides.")
        for i in range(1, presentation.Slides.Count + 1):
            out_png = str((BASE_DIR / f"preview_slide_{i}.png").resolve())
            presentation.Slides(i).Export(out_png, "PNG", 1920, 1080)
            print(f"Exported preview_slide_{i}.png")
    finally:
        if presentation is not None:
            presentation.Close()
        ppt_app.Quit()


if __name__ == "__main__":
    p = build_deck()
    export_slides_via_powerpoint(p)
