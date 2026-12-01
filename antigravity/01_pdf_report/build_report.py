import os
import pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import numpy as np
import pymupdf
from playwright.sync_api import sync_playwright

BASE_DIR = pathlib.Path(__file__).resolve().parent
CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

# Configure Matplotlib for crisp Traditional Chinese rendering
plt.rcParams["font.sans-serif"] = ["Microsoft JhengHei", "Noto Sans TC", "SimHei"]
plt.rcParams["axes.unicode_minus"] = False

PRIMARY = "#0F2A2E"
TEAL = "#1C5D66"
ACCENT = "#D9822B"
AMBER_LIGHT = "#F2B866"
SAGE = "#4A8B7C"
SLATE = "#5C6B73"
BG_PAPER = "#FAF8F4"
GRID_COL = "#E4E0D8"


def build_charts():
    # 1. Cumulative Grid-Connected Energy Storage Capacity (MW)
    years = ["2022", "2023", "2024", "2025", "2026（預估）"]
    values = [180, 620, 1150, 1890, 2750]
    colors = [TEAL, TEAL, TEAL, TEAL, ACCENT]

    fig, ax = plt.subplots(figsize=(6.8, 3.8), dpi=300)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")

    x = np.arange(len(years))
    bars = ax.bar(x, values, width=0.52, color=colors, edgecolor="none", zorder=3)
    bars[-1].set_hatch("//")
    bars[-1].set_edgecolor("#B66518")
    bars[-1].set_linewidth(1.2)

    ax.plot(x, values, color=PRIMARY, marker="o", markersize=6, linewidth=2.0, zorder=4, label="累計成長曲線")

    for xi, val in zip(x, values):
        ax.text(
            xi,
            val + 95,
            f"{val:,} MW",
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight="bold",
            color=PRIMARY if xi < 4 else "#A8560C",
        )

    ax.set_xticks(x)
    ax.set_xticklabels(years, fontsize=10, fontweight="bold", color=PRIMARY)
    ax.set_ylim(0, 3250)
    ax.yaxis.set_major_formatter(ticker.FuncFormatter(lambda v, _: f"{int(v):,}"))
    ax.tick_params(axis="y", labelsize=9, colors=SLATE)
    ax.grid(axis="y", color=GRID_COL, linestyle="--", linewidth=0.8, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#CBD2D9")
    ax.spines["bottom"].set_color("#CBD2D9")
    ax.set_ylabel("累計併網容量（MW）", fontsize=10, color=PRIMARY, fontweight="bold")
    ax.set_title("台灣併網儲能累計容量成長軌跡（2022–2026）", fontsize=11.5, fontweight="bold", color=PRIMARY, pad=12, loc="left")

    plt.tight_layout()
    fig.savefig(BASE_DIR / "chart_capacity.png", dpi=300)
    plt.close(fig)

    # 2. 2026 Application Mix Donut Chart
    labels = [
        "動態調頻備轉\n(dReg)",
        "增強型動態調頻\n(E-dReg)",
        "光儲合一",
        "用電大戶自建",
    ]
    sizes = [38, 34, 19, 9]
    donut_colors = [PRIMARY, TEAL, ACCENT, SAGE]

    fig, ax = plt.subplots(figsize=(6.4, 3.9), dpi=300)
    fig.patch.set_facecolor("white")
    wedges, _ = ax.pie(
        sizes,
        startangle=130,
        colors=donut_colors,
        wedgeprops=dict(width=0.40, edgecolor="white", linewidth=2.5),
        counterclock=False,
    )

    # Center label
    ax.text(0, 0.06, "2026", ha="center", va="center", fontsize=14, fontweight="bold", color=PRIMARY)
    ax.text(0, -0.14, "應用結構", ha="center", va="center", fontsize=10, color=SLATE, fontweight="bold")

    # External annotations with leader lines for clean legibility
    label_specs = [
        (0, (1.18, 0.55), "left"),
        (1, (1.15, -0.58), "left"),
        (2, (-1.15, -0.45), "right"),
        (3, (-1.12, 0.62), "right"),
    ]
    for idx, (tx, ty), ha in label_specs:
        ang = (wedges[idx].theta2 + wedges[idx].theta1) / 2.0
        rad = np.deg2rad(ang)
        rx, ry = 0.80 * np.cos(rad), 0.80 * np.sin(rad)
        mx, my = 1.02 * np.cos(rad), 1.02 * np.sin(rad)
        clean_name = labels[idx].replace("\n", " ")
        ax.annotate(
            f"{clean_name}\n{sizes[idx]}%",
            xy=(rx, ry),
            xytext=(tx, ty),
            ha=ha,
            va="center",
            fontsize=9.5,
            fontweight="bold",
            color=PRIMARY,
            arrowprops=dict(arrowstyle="-", color="#9AA5B1", lw=1.1, connectionstyle="angle,angleA=0,angleB=45,rad=4"),
        )

    ax.set_xlim(-1.68, 1.72)
    ax.set_ylim(-1.05, 1.05)
    ax.set_title("2026 儲能系統應用場景佔比（%）", fontsize=11.5, fontweight="bold", color=PRIMARY, pad=6, loc="left")
    plt.tight_layout()
    fig.savefig(BASE_DIR / "chart_mix.png", dpi=300)
    plt.close(fig)

    # 3. Four Key Challenges Score (1-10)
    challenges = [
        "電池成本",
        "土地與消防審查",
        "輔助服務費率波動",
        "饋線容量瓶頸",
    ]
    scores = [5.4, 7.5, 8.2, 8.8]
    bar_colors = [SAGE, AMBER_LIGHT, ACCENT, "#B84A27"]

    fig, ax = plt.subplots(figsize=(6.8, 3.3), dpi=300)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")

    y = np.arange(len(challenges))
    ax.barh(y, scores, height=0.52, color=bar_colors, zorder=3)
    for yi, sc in zip(y, scores):
        ax.text(sc + 0.18, yi, f"{sc:.1f} / 10", va="center", ha="left", fontsize=10, fontweight="bold", color=PRIMARY)

    ax.set_yticks(y)
    ax.set_yticklabels(challenges, fontsize=10, fontweight="bold", color=PRIMARY)
    ax.set_xlim(0, 10.8)
    ax.set_xticks([0, 2, 4, 6, 8, 10])
    ax.tick_params(axis="x", labelsize=9, colors=SLATE)
    ax.grid(axis="x", color=GRID_COL, linestyle="--", linewidth=0.8, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#CBD2D9")
    ax.spines["bottom"].set_color("#CBD2D9")
    ax.set_xlabel("產業影響嚴重度評分（1–10 分）", fontsize=9.5, color=PRIMARY, fontweight="bold")
    ax.set_title("台灣儲能產業四大結構性挑戰評分", fontsize=11.5, fontweight="bold", color=PRIMARY, pad=10, loc="left")

    plt.tight_layout()
    fig.savefig(BASE_DIR / "chart_challenges.png", dpi=300)
    plt.close(fig)


def build_html():
    html = """<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="UTF-8">
<title>2026 台灣智慧電網與儲能發展簡報</title>
<style>
  @page {
    size: A4 portrait;
    margin: 0;
  }
  * {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }
  body {
    font-family: "Microsoft JhengHei", "Noto Sans TC", sans-serif;
    background: #E9E5DC;
    color: #1D272B;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }
  .page {
    width: 210mm;
    height: 297mm;
    background: #FAF8F4;
    position: relative;
    overflow: hidden;
    page-break-after: always;
    padding: 16mm 16mm 17mm 16mm;
    display: flex;
    flex-direction: column;
  }
  .page:last-child {
    page-break-after: auto;
  }

  /* Running Header & Footer */
  .running-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1.5px solid #0F2A2E;
    padding-bottom: 5px;
    margin-bottom: 12px;
    font-size: 9pt;
    color: #486581;
    letter-spacing: 0.4px;
  }
  .running-header .brand {
    font-weight: 700;
    color: #0F2A2E;
  }
  .running-footer {
    position: absolute;
    left: 16mm;
    right: 16mm;
    bottom: 9mm;
    border-top: 1px solid #D3CEC4;
    padding-top: 6px;
    display: flex;
    justify-content: space-between;
    font-size: 8.5pt;
    color: #5C6B73;
  }
  .running-footer .demo-note {
    font-weight: 700;
    color: #B66518;
  }

  /* Cover Page */
  .cover-banner {
    background: linear-gradient(135deg, #0F2A2E 0%, #17464D 65%, #1E5D66 100%);
    color: #FAF8F4;
    border-radius: 10px;
    padding: 26px 28px 24px 28px;
    position: relative;
    overflow: hidden;
    margin-bottom: 16px;
  }
  .cover-banner::after {
    content: "";
    position: absolute;
    right: -40px;
    top: -40px;
    width: 210px;
    height: 210px;
    border-radius: 50%;
    border: 26px solid rgba(217, 130, 43, 0.22);
  }
  .issue-tag {
    display: inline-block;
    background: #D9822B;
    color: #FFFFFF;
    font-size: 8.5pt;
    font-weight: 700;
    padding: 4px 10px;
    border-radius: 4px;
    letter-spacing: 1px;
    margin-bottom: 12px;
  }
  .cover-title {
    font-family: "Noto Serif TC", "Microsoft JhengHei", serif;
    font-size: 25pt;
    line-height: 1.24;
    font-weight: 800;
    margin-bottom: 10px;
    max-width: 92%;
  }
  .cover-subtitle {
    font-size: 11pt;
    line-height: 1.55;
    color: #D9E2EC;
    max-width: 90%;
  }
  .cover-meta-row {
    display: flex;
    gap: 22px;
    margin-top: 16px;
    padding-top: 12px;
    border-top: 1px solid rgba(255,255,255,0.2);
    font-size: 9pt;
    color: #BCCCDC;
  }

  /* KPI Strip */
  .kpi-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 10px;
    margin-bottom: 16px;
  }
  .kpi-card {
    background: #FFFFFF;
    border: 1px solid #E2DDD3;
    border-top: 3.5px solid #0F2A2E;
    border-radius: 6px;
    padding: 11px 12px;
  }
  .kpi-card.accent {
    border-top-color: #D9822B;
  }
  .kpi-label {
    font-size: 8.5pt;
    color: #5C6B73;
    margin-bottom: 4px;
  }
  .kpi-val {
    font-size: 17pt;
    font-weight: 800;
    color: #0F2A2E;
    line-height: 1.15;
  }
  .kpi-card.accent .kpi-val {
    color: #B66518;
  }
  .kpi-sub {
    font-size: 8pt;
    color: #7B8794;
    margin-top: 3px;
  }

  /* Magazine Two-Column Editorial */
  .section-kicker {
    font-size: 8.5pt;
    font-weight: 700;
    color: #D9822B;
    letter-spacing: 1px;
    text-transform: uppercase;
    margin-bottom: 3px;
  }
  h2.section-title {
    font-family: "Noto Serif TC", "Microsoft JhengHei", serif;
    font-size: 15.5pt;
    color: #0F2A2E;
    font-weight: 800;
    margin-bottom: 10px;
    padding-bottom: 5px;
    border-bottom: 2px solid #E2DDD3;
  }
  .two-col {
    display: grid;
    grid-template-columns: 1.15fr 0.85fr;
    gap: 16px;
    align-items: start;
  }
  .lead-para {
    font-size: 10.2pt;
    line-height: 1.68;
    color: #243B53;
    margin-bottom: 10px;
    text-align: justify;
  }
  .dropcap::first-letter {
    float: left;
    font-family: "Noto Serif TC", serif;
    font-size: 32pt;
    line-height: 0.85;
    padding-right: 7px;
    padding-top: 4px;
    font-weight: 800;
    color: #D9822B;
  }
  .body-para {
    font-size: 9.6pt;
    line-height: 1.65;
    color: #334E68;
    margin-bottom: 9px;
    text-align: justify;
  }
  .toc-box {
    background: #FFFFFF;
    border: 1px solid #E2DDD3;
    border-left: 4px solid #1C5D66;
    border-radius: 6px;
    padding: 13px 14px;
  }
  .toc-title {
    font-size: 10.5pt;
    font-weight: 800;
    color: #0F2A2E;
    margin-bottom: 8px;
  }
  .toc-item {
    display: flex;
    gap: 8px;
    margin-bottom: 8px;
    font-size: 9pt;
    line-height: 1.45;
  }
  .toc-item:last-child { margin-bottom: 0; }
  .toc-num {
    font-weight: 800;
    color: #D9822B;
    min-width: 20px;
  }
  .pull-quote {
    margin-top: 12px;
    background: #F1ECE1;
    border-radius: 6px;
    padding: 12px 14px;
    border-left: 4px solid #D9822B;
    font-size: 9.5pt;
    line-height: 1.55;
    color: #0F2A2E;
    font-weight: 600;
  }

  /* Chart cards */
  .chart-card {
    background: #FFFFFF;
    border: 1px solid #E2DDD3;
    border-radius: 8px;
    padding: 10px 12px;
    margin-bottom: 12px;
  }
  .chart-card img {
    width: 100%;
    height: auto;
    display: block;
  }
  .chart-caption {
    font-size: 8.5pt;
    color: #5C6B73;
    margin-top: 5px;
    line-height: 1.45;
  }

  /* Table */
  table.data-table {
    width: 100%;
    border-collapse: collapse;
    background: #FFFFFF;
    border-radius: 8px;
    overflow: hidden;
    border: 1px solid #D9D4C9;
    font-size: 8.8pt;
    margin-bottom: 14px;
  }
  table.data-table th {
    background: #0F2A2E;
    color: #FFFFFF;
    text-align: left;
    padding: 8px 10px;
    font-weight: 700;
  }
  table.data-table td {
    padding: 8px 10px;
    border-bottom: 1px solid #EAE6DD;
    color: #243B53;
    vertical-align: top;
    line-height: 1.45;
  }
  table.data-table tr:nth-child(even) td {
    background: #FBF9F5;
  }
  .badge {
    display: inline-block;
    padding: 2px 7px;
    border-radius: 10px;
    font-size: 8pt;
    font-weight: 700;
    background: #E6F0F2;
    color: #0F2A2E;
  }

  /* Strategy Boxes */
  .strategy-box {
    background: #FFFFFF;
    border: 1px solid #E2DDD3;
    border-left: 5px solid #0F2A2E;
    border-radius: 8px;
    padding: 13px 16px;
    margin-bottom: 12px;
    display: flex;
    gap: 14px;
    align-items: flex-start;
  }
  .strategy-box.s2 { border-left-color: #D9822B; }
  .strategy-box.s3 { border-left-color: #1C5D66; }
  .strategy-num {
    width: 36px;
    height: 36px;
    border-radius: 8px;
    background: #0F2A2E;
    color: #FFFFFF;
    font-weight: 800;
    font-size: 13pt;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
  }
  .strategy-box.s2 .strategy-num { background: #D9822B; }
  .strategy-box.s3 .strategy-num { background: #1C5D66; }
  .strategy-title {
    font-size: 11pt;
    font-weight: 800;
    color: #0F2A2E;
    margin-bottom: 4px;
  }
  .strategy-desc {
    font-size: 9.2pt;
    line-height: 1.55;
    color: #334E68;
    margin-bottom: 6px;
  }
  .strategy-tags {
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
  }
  .strategy-tag {
    font-size: 8pt;
    background: #F4F1EA;
    color: #486581;
    padding: 2px 8px;
    border-radius: 4px;
    font-weight: 600;
  }

  .outlook-banner {
    background: #0F2A2E;
    color: #FAF8F4;
    border-radius: 8px;
    padding: 14px 18px;
    margin-top: 4px;
  }
  .outlook-banner h3 {
    font-size: 11pt;
    color: #F2B866;
    margin-bottom: 6px;
  }
  .outlook-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 12px;
    font-size: 8.8pt;
    line-height: 1.5;
    color: #E6ECEF;
  }
  .outlook-item strong {
    display: block;
    color: #FFFFFF;
    font-size: 9.5pt;
    margin-bottom: 2px;
  }
</style>
</head>
<body>

<!-- PAGE 1 -->
<section class="page">
  <div class="running-header">
    <span class="brand">ENERGY BRIEFING 2026｜台灣電網轉型專題</span>
    <span>智慧電網與儲能系統發展深度分析</span>
  </div>

  <div class="cover-banner">
    <div class="issue-tag">SPECIAL REPORT｜2026 年度專題簡報</div>
    <h1 class="cover-title">2026 台灣智慧電網與儲能發展簡報</h1>
    <p class="cover-subtitle">從調頻備轉走向光儲融合與電網級彈性調度：解析 2,750 MW 儲能里程碑下的容量結構、系統瓶頸與投資策略</p>
    <div class="cover-meta-row" style="gap: 16px; white-space: nowrap;">
      <span>範疇：併網儲能 / 輔助服務 / 光儲 / 表後</span>
      <span>跨度：2022–2026（預估）</span>
      <span>版式：A4 專題深度報告</span>
    </div>
  </div>

  <div class="kpi-grid">
    <div class="kpi-card accent">
      <div class="kpi-label">2026 累計容量（預估）</div>
      <div class="kpi-val">2,750 MW</div>
      <div class="kpi-sub">較 2022 年成長 15.3 倍</div>
    </div>
    <div class="kpi-card">
      <div class="kpi-label">調頻備轉雙軌佔比</div>
      <div class="kpi-val">72%</div>
      <div class="kpi-sub">dReg 38% ＋ E-dReg 34%</div>
    </div>
    <div class="kpi-card">
      <div class="kpi-label">光儲與表後應用</div>
      <div class="kpi-val">28%</div>
      <div class="kpi-sub">光儲合一 19% ＋ 自建 9%</div>
    </div>
    <div class="kpi-card">
      <div class="kpi-label">最高風險挑戰指標</div>
      <div class="kpi-val">8.8 / 10</div>
      <div class="kpi-sub">饋線容量瓶頸居首位</div>
    </div>
  </div>

  <div class="section-kicker">EXECUTIVE SUMMARY</div>
  <h2 class="section-title">摘要導讀：高再生能源佔比下的電網韌性重塑</h2>

  <div class="two-col">
    <div>
      <p class="lead-para dropcap">隨著台灣太陽能與離岸風電裝置容量快速攀升，電力系統正從傳統「單向集中供電」轉向「雙向分散波動」的新常態。過去四年，併網儲能累計容量由 2022 年的 180 MW 躍升至 2025 年 1,890 MW，並預期於 2026 年達到 2,750 MW 的關鍵規模。</p>
      <p class="body-para">儲能已不再只是單純的緊急備援設備，而是維繫電網頻率穩定、抑制光電午間棄電、以及承接傍晚尖峰負載的「電力緩衝中樞」。市場結構亦出現明顯演進：早期以秒級反應為主的動態調頻備轉（dReg，佔 38%）逐步與兼具能量轉移功能的增強型動態調頻（E-dReg，佔 34%）分庭抗禮。</p>
      <p class="body-para">與此同時，面對變電所饋線壅塞（評分 8.8）與輔助服務競價費率波動（評分 8.2），產業重心正加速向光儲合一（19%）與用電大戶表後自建（9%）延伸，透過削峰填谷與微電網韌性創造多元收益來源。</p>
    </div>

    <div>
      <div class="toc-box">
        <div class="toc-title">本報告核心章節結構</div>
        <div class="toc-item"><span class="toc-num">01</span><span><strong>容量擴張與應用版圖</strong>：檢視 2022–2026 併網儲能成長曲線與四大場景佔比變化。</span></div>
        <div class="toc-item"><span class="toc-num">02</span><span><strong>商業模式對照與瓶頸診斷</strong>：比較 dReg、E-dReg、光儲及表後自建特性，量化四大發展挑戰。</span></div>
        <div class="toc-item"><span class="toc-num">03</span><span><strong>2026 關鍵策略建議</strong>：提出饋線調度、長約費率與分級審查之落地建議。</span></div>
      </div>
      <div class="pull-quote">
        「2026 年台灣儲能競爭的關鍵，已從『搶先併網』轉向『選址精準度、能量管理演算法（EMS）與多元電力市場套利能力』。」
      </div>
    </div>
  </div>

  <div class="running-footer">
    <span class="demo-note">※ 本報告數據為示範用途</span>
    <span>第 1 頁 / 共 4 頁</span>
  </div>
</section>

<!-- PAGE 2 -->
<section class="page">
  <div class="running-header">
    <span class="brand">ENERGY BRIEFING 2026｜台灣電網轉型專題</span>
    <span>01｜併網容量成長與應用版圖</span>
  </div>

  <div class="section-kicker">CHAPTER 01｜CAPACITY & MARKET MIX</div>
  <h2 class="section-title">併網規模五年擴張逾 15 倍，應用結構邁向能量轉移</h2>

  <p class="body-para">觀察 2022 至 2026 年的成長軌跡，台灣併網儲能累計容量呈現陡峭的階梯式攀升：2022 年僅 180 MW 起步，2023 年在電力交易平台制度帶動下推進至 620 MW，2024 年跨越千兆瓦門檻達 1,150 MW，2025 年達 1,890 MW，預估 2026 年將達 2,750 MW。此成長動能反映電網對快速調頻與長時段削峰的雙重剛性需求。</p>

  <div class="chart-card">
    <img src="chart_capacity.png" alt="台灣併網儲能累計容量成長軌跡">
    <div class="chart-caption">圖 1：2022–2026 年台灣併網儲能累計容量（MW）。2026 年為預估規模 2,750 MW，五年複合增長動能顯著。</div>
  </div>

  <div class="two-col" style="grid-template-columns: 1.2fr 0.8fr; gap: 14px; align-items: stretch;">
    <div class="chart-card" style="margin-bottom: 0;">
      <img src="chart_mix.png" alt="2026 儲能系統應用場景佔比">
      <div class="chart-caption">圖 2：2026 年儲能四大應用佔比，調頻備轉與光儲／表後呈現七三比結構。</div>
    </div>
    <div style="display: flex; flex-direction: column; justify-content: space-between; gap: 10px;">
      <div class="toc-box" style="border-left-color: #D9822B;">
        <div class="toc-title">結構演進三大觀察</div>
        <p class="body-para" style="margin-bottom: 6px;"><strong>1. E-dReg 追平傳統 dReg：</strong>E-dReg 佔比達 34%，幾乎與 dReg（38%）並駕齊驅，顯示電網更需要能同時應對「夜尖峰供電缺口」的 2–4 小時長時儲能。</p>
        <p class="body-para" style="margin-bottom: 6px;"><strong>2. 光儲合一穩健放量（19%）：</strong>結合中南部太陽光電案場與共同升壓站，有效緩解午間饋線逆送與棄光風險。</p>
        <p class="body-para" style="margin-bottom: 0;"><strong>3. 用電大戶表後興起（9%）：</strong>高科技園區與製造業透過自建儲能履行法定義務，並同步降低尖峰契約容量電費。</p>
      </div>
    </div>
  </div>

  <div class="running-footer">
    <span class="demo-note">※ 本報告數據為示範用途</span>
    <span>第 2 頁 / 共 4 頁</span>
  </div>
</section>

<!-- PAGE 3 -->
<section class="page">
  <div class="running-header">
    <span class="brand">ENERGY BRIEFING 2026｜台灣電網轉型專題</span>
    <span>02｜應用對照表與四大挑戰評分</span>
  </div>

  <div class="section-kicker">CHAPTER 02｜BENCHMARK & BOTTLENECKS</div>
  <h2 class="section-title">四大儲能應用場景對照與結構性挑戰量化</h2>

  <table class="data-table">
    <thead>
      <tr>
        <th style="width: 21%;">應用類別</th>
        <th style="width: 12%;">2026 佔比</th>
        <th style="width: 19%;">反應／儲能時長</th>
        <th style="width: 24%;">主要收益與價值機制</th>
        <th style="width: 24%;">關鍵建置與營運門檻</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>動態調頻備轉</strong><br><span class="badge">dReg</span></td>
        <td><strong>38%</strong></td>
        <td>毫秒至 1 秒內／<br>約 1 小時系統</td>
        <td>電力交易平台容量費＋效能費，維持 60 Hz 電網頻率穩定</td>
        <td>投標競爭趨於飽和，競價結清價格下滑壓縮回收期</td>
      </tr>
      <tr>
        <td><strong>增強型動態調頻</strong><br><span class="badge">E-dReg</span></td>
        <td><strong>34%</strong></td>
        <td>秒級調頻＋排程／<br>2.5–4 小時以上</td>
        <td>調頻服務費＋尖離峰價差電能移轉，兼顧夜尖峰供電</td>
        <td>電池系統成本與佔地面積高，高度仰賴變電所剩餘饋線容量</td>
      </tr>
      <tr>
        <td><strong>光儲合一</strong><br><span class="badge">PV + BESS</span></td>
        <td><strong>19%</strong></td>
        <td>分鐘級平滑化／<br>2–4 小時</td>
        <td>光電餘電存儲、減少棄光損失、提高併網容量利用率</td>
        <td>案場土地整合與電業設備登記流程較長，須協同光電維運</td>
      </tr>
      <tr>
        <td><strong>用電大戶自建</strong><br><span class="badge">表後 BTM</span></td>
        <td><strong>9%</strong></td>
        <td>秒級不斷電切換／<br>1–2 小時</td>
        <td>履行用電大戶義務、削峰填谷降契約容量、廠區備援</td>
        <td>廠區空間受限，消防法規與保險核保標準更為嚴格</td>
      </tr>
    </tbody>
  </table>

  <div class="chart-card">
    <img src="chart_challenges.png" alt="台灣儲能產業四大結構性挑戰評分">
    <div class="chart-caption">圖 3：四大產業挑戰影響嚴重度評分（1–10 分），饋線瓶頸與費率波動成為左右投資回報的核心變數。</div>
  </div>

  <div class="two-col" style="grid-template-columns: 1fr 1fr; gap: 12px;">
    <div class="toc-box" style="border-left-color: #B84A27;">
      <div class="toc-title">瓶頸解析：電網與市場雙重考驗</div>
      <p class="body-para" style="margin-bottom: 0;"><strong>饋線容量瓶頸（8.8 分）</strong>高居各挑戰之首，北部負荷中心周邊變電所可用併網空間稀缺，迫使案場往中南部集中；同時<strong>輔助服務費率波動（8.2 分）</strong>使單純仰賴 dReg 的專案內部報酬率承受明顯壓力。</p>
    </div>
    <div class="toc-box" style="border-left-color: #4A8B7C;">
      <div class="toc-title">風險移轉：審查標準化與電芯降價</div>
      <p class="body-para" style="margin-bottom: 0;"><strong>土地與消防審查（7.5 分）</strong>雖有明確指引，但跨部會與地方鄰避溝通仍耗時 6–12 個月；相對地，受惠全球磷酸鐵鋰電芯產能釋放，<strong>電池成本（5.4 分）</strong>已從過去最大阻礙轉為較可控因子。</p>
    </div>
  </div>

  <div class="running-footer">
    <span class="demo-note">※ 本報告數據為示範用途</span>
    <span>第 3 頁 / 共 4 頁</span>
  </div>
</section>

<!-- PAGE 4 -->
<section class="page">
  <div class="running-header">
    <span class="brand">ENERGY BRIEFING 2026｜台灣電網轉型專題</span>
    <span>03｜策略建議與 2026–2028 展望</span>
  </div>

  <div class="section-kicker">CHAPTER 03｜STRATEGIC RECOMMENDATIONS</div>
  <h2 class="section-title">面向 2026 轉折點的三大策略建議</h2>

  <p class="body-para" style="margin-bottom: 12px;">面對併網規模突破 2,750 MW 後的市場洗牌期，無論電網營運商、系統整合業者或企業用電大戶，皆須從「單點設備建置」升級為「系統整合與風險分散」策略。以下彙整三項可立即執行的策略建議：</p>

  <div class="strategy-box s1">
    <div class="strategy-num">01</div>
    <div>
      <div class="strategy-title">策略建議一：推動區域饋線透明化與智慧動態調度</div>
      <div class="strategy-desc">針對最高痛點「饋線容量瓶頸（8.8 分）」，建議優先於高再生能源滲透區域導入動態線路額定（DLR）與分區併網容量即時儀表板，並鼓勵儲能案場採「共用升壓站」與光儲共構模式，縮短併網審查週期並提升既有電網利用率。</div>
      <div class="strategy-tags">
        <span class="strategy-tag">對應痛點：饋線容量 8.8 分</span>
        <span class="strategy-tag">執行重點：DLR 動態額定 / 共構升壓站</span>
      </div>
    </div>
  </div>

  <div class="strategy-box s2">
    <div class="strategy-num">02</div>
    <div>
      <div class="strategy-title">策略建議二：導入多元收益組合與中長期容量合約機制</div>
      <div class="strategy-desc">因應「輔助服務費率波動（8.2 分）」，案場開發商應減少對單一 dReg 現貨競價的依賴，轉向結合 E-dReg 電能移轉、時間電價套利及企業購售電協議（CPPA）搭配儲能調度；制度面則宜研議分段長約競標，穩定融資銀行對現金流的評估信心。</div>
      <div class="strategy-tags">
        <span class="strategy-tag">對應痛點：費率波動 8.2 分</span>
        <span class="strategy-tag">執行重點：E-dReg 複合調度 / 融資可預測性</span>
      </div>
    </div>
  </div>

  <div class="strategy-box s3">
    <div class="strategy-num">03</div>
    <div>
      <div class="strategy-title">策略建議三：建立分級消防預審與表後微電網激勵框架</div>
      <div class="strategy-desc">就「土地與消防審查（7.5 分）」及「用電大戶自建（9%）」潛力，建議依儲能規模與電芯熱失控抑制等級建立差異化安全距離標準與預審清單，並結合表後微電網需求反應（Demand Response）獎勵，引導工業區分攤電網尖峰壓力。</div>
      <div class="strategy-tags">
        <span class="strategy-tag">對應痛點：土地消防 7.5 分</span>
        <span class="strategy-tag">執行重點：分級審查標準 / 表後微電網</span>
      </div>
    </div>
  </div>

  <div class="outlook-banner">
    <h3>2026–2028 台灣智慧電網與儲能關鍵展望</h3>
    <div class="outlook-grid">
      <div class="outlook-item">
        <strong>① 從「單一調頻」轉向「長時調度」</strong>
        4 小時以上儲能與光儲合一將成新增併網主力，直接支援夜間供電裕度與再生能源消納。
      </div>
      <div class="outlook-item">
        <strong>② AI EMS 成為案場獲利分水嶺</strong>
        結合電價預測、氣象光電預估與電池健康度（SOH）優化的軟體演算法，將決定 15%–25% 的額外收益差距。
      </div>
      <div class="outlook-item">
        <strong>③ 虛擬電廠（VPP）聚合表後資源</strong>
        分散式表後儲能與電動車充電樁透過聚合商接入交易平台，補齊都市負荷中心的彈性調度缺口。
      </div>
    </div>
  </div>

  <div class="running-footer">
    <span class="demo-note">※ 本報告數據為示範用途</span>
    <span>第 4 頁 / 共 4 頁</span>
  </div>
</section>

</body>
</html>
"""
    (BASE_DIR / "report.html").write_text(html, encoding="utf-8")


def render_pdf_and_previews():
    html_uri = (BASE_DIR / "report.html").as_uri()
    pdf_path = BASE_DIR / "report.pdf"

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=CHROME_PATH, headless=True)
        page = browser.new_page()
        page.goto(html_uri, wait_until="networkidle")
        page.pdf(
            path=str(pdf_path),
            format="A4",
            print_background=True,
            margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
        )
        browser.close()

    doc = pymupdf.open(str(pdf_path))
    print(f"PDF page count: {len(doc)}")
    assert 3 <= len(doc) <= 4, f"Expected 3-4 pages, got {len(doc)}"
    mat = pymupdf.Matrix(200 / 72, 200 / 72)
    for i, page in enumerate(doc, start=1):
        pix = page.get_pixmap(matrix=mat, alpha=False)
        out_png = BASE_DIR / f"preview_page_{i}.png"
        pix.save(str(out_png))
        print(f"Saved {out_png.name}: {pix.width}x{pix.height}")
    doc.close()


if __name__ == "__main__":
    build_charts()
    build_html()
    render_pdf_and_previews()
