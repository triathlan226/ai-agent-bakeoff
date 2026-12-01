# -*- coding: utf-8 -*-
"""任務 1：2026 台灣智慧電網與儲能發展簡報
流程：matplotlib 繪製高解析圖表(SVG) -> HTML/CSS 版面 -> Chrome (Playwright) 輸出 A4 PDF -> PyMuPDF 轉 150dpi 預覽圖
"""
import os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASSET = HERE / "assets"
ASSET.mkdir(exist_ok=True)

# ---------- 示範數據（原樣使用，不得修改） ----------
YEARS = ["2022", "2023", "2024", "2025", "2026\n(預估)"]
CAP = [180, 620, 1150, 1890, 2750]
APPS = [("動態調頻備轉（dReg）", 38), ("增強型動態調頻（E-dReg）", 34), ("光儲合一", 19), ("用電大戶自建", 9)]
CHALL = [("饋線容量瓶頸", 8.8), ("輔助服務費率波動", 8.2), ("土地與消防審查", 7.5), ("電池成本", 5.4)]

NAVY = "#0B2540"; TEAL = "#0F8B8D"; AMBER = "#F2A541"; CORAL = "#E4572E"; INK = "#1D2B36"; MUTED = "#6B7A86"; GRID = "#E3E8EC"

fm.fontManager.addfont(r"C:\Windows\Fonts\msjh.ttc")
fm.fontManager.addfont(r"C:\Windows\Fonts\msjhbd.ttc")
plt.rcParams.update({
    "font.family": "Microsoft JhengHei",
    "axes.unicode_minus": False,
    "svg.fonttype": "path",
})


def chart_capacity():
    fig, ax = plt.subplots(figsize=(7.2, 4.1), dpi=300)
    colors = [TEAL] * 4 + [AMBER]
    bars = ax.bar(range(5), CAP, color=colors, width=0.56, zorder=3)
    bars[4].set_hatch("////"); bars[4].set_edgecolor("white"); bars[4].set_linewidth(0)
    for i, v in enumerate(CAP):
        ax.text(i, v + 70, f"{v:,}", ha="center", va="bottom", fontsize=12.5, fontweight="bold", color=INK)
    # 年增率徽章：放在 x 軸下方、兩根長條之間，避免與數值重疊
    for i in range(1, 5):
        g = (CAP[i] / CAP[i - 1] - 1) * 100
        ax.annotate(f"+{g:.0f}%", xy=(i - 0.5, 0), xycoords=("data", "axes fraction"), xytext=(0, -15),
                    textcoords="offset points", ha="center", va="top", fontsize=9.5, color=CORAL, fontweight="bold",
                    bbox=dict(boxstyle="round,pad=0.28", fc="white", ec=CORAL, lw=0.8), annotation_clip=False)
    ax.set_xticks(range(5)); ax.set_xticklabels(YEARS, fontsize=11, color=INK, va="top")
    ax.set_ylim(0, 3100)
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda x, _: f"{int(x):,}"))
    ax.tick_params(axis="y", labelsize=9.5, colors=MUTED, length=0)
    ax.tick_params(axis="x", length=0, pad=6)
    ax.grid(axis="y", color=GRID, lw=1, zorder=0)
    for s_ in ["top", "right", "left"]:
        ax.spines[s_].set_visible(False)
    ax.spines["bottom"].set_color("#B9C3CB")
    fig.tight_layout()
    fig.savefig(ASSET / "chart_capacity.svg", transparent=True)
    plt.close(fig)


def chart_apps():
    fig, ax = plt.subplots(figsize=(1.75, 1.75), dpi=300)
    vals = [v for _, v in APPS]
    cols = [NAVY, TEAL, AMBER, CORAL]
    wedges, _ = ax.pie(vals, colors=cols, startangle=90, counterclock=False,
                       wedgeprops=dict(width=0.38, edgecolor="white", linewidth=1.5))
    import math
    for w, v in zip(wedges, vals):
        ang = math.radians((w.theta1 + w.theta2) / 2)
        r = 0.82
        ax.text(r * math.cos(ang), r * math.sin(ang), f"{v}%", ha="center", va="center",
                fontsize=7, fontweight="bold", color="white")
    ax.text(0, 0.10, "2026", ha="center", va="center", fontsize=10, fontweight="bold", color=INK)
    ax.text(0, -0.2, "應用佔比", ha="center", va="center", fontsize=6.5, color=MUTED)
    ax.set_aspect("equal")
    fig.tight_layout(pad=0.2)
    fig.savefig(ASSET / "chart_apps.svg", transparent=True)
    plt.close(fig)


def chart_challenges():
    fig, ax = plt.subplots(figsize=(7.2, 3.2), dpi=300)
    labels = [c for c, _ in CHALL][::-1]
    vals = [v for _, v in CHALL][::-1]
    cols = [TEAL if v < 7 else (AMBER if v < 8.5 else CORAL) for v in vals]
    ax.barh(range(4), [10] * 4, color="#EEF2F4", height=0.56, zorder=1)
    ax.barh(range(4), vals, color=cols, height=0.56, zorder=2)
    for i, v in enumerate(vals):
        ax.text(v - 0.15, i, f"{v:.1f}", va="center", ha="right", fontsize=12.5, color="white", fontweight="bold", zorder=3)
    ax.set_yticks(range(4)); ax.set_yticklabels(labels, fontsize=11.5, color=INK)
    ax.set_xlim(0, 10); ax.set_xticks(range(0, 11, 2))
    ax.tick_params(axis="x", labelsize=9.5, colors=MUTED, length=0)
    ax.tick_params(axis="y", length=0)
    ax.set_xlabel("嚴重程度評分（1–10 分）", fontsize=10, color=MUTED)
    for s in ["top", "right", "left", "bottom"]:
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig(ASSET / "chart_challenges.svg", transparent=True)
    plt.close(fig)


chart_capacity(); chart_apps(); chart_challenges()

# ---------- 衍生數值（由示範數據計算） ----------
cagr = ((CAP[-1] / CAP[0]) ** (1 / 4) - 1) * 100
mult = CAP[-1] / CAP[0]
add26 = CAP[-1] - CAP[-2]

html = (HERE / "report_template.html").read_text(encoding="utf-8")
html = html.replace("{{CAGR}}", f"{cagr:.1f}").replace("{{MULT}}", f"{mult:.1f}").replace("{{ADD26}}", f"{add26:,}")
(HERE / "report.html").write_text(html, encoding="utf-8")

from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome")
    pg = b.new_page()
    errors = []
    pg.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    pg.goto((HERE / "report.html").as_uri())
    pg.wait_for_load_state("networkidle")
    pg.evaluate("document.fonts.ready")
    pg.pdf(path=str(HERE / "report.pdf"), format="A4", print_background=True,
           margin=dict(top="0", bottom="0", left="0", right="0"), prefer_css_page_size=True)
    b.close()
    print("console errors:", errors)

import fitz
doc = fitz.open(HERE / "report.pdf")
print("pages:", doc.page_count, "size(pt):", doc[0].rect)
for i, page in enumerate(doc, 1):
    page.get_pixmap(dpi=150).save(HERE / f"preview_page_{i}.png")
print("done")
