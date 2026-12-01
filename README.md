# 比較三個不同 AI 桌面整合介面實測報告（1202 · 陳智文）

> **16:9 線上互動簡報舞台（GitHub Pages）**：直接開啟即可透過方向鍵 `←` `→` 或 `F` 全螢幕投影，並在單一畫面內並排比對與實機試玩三家 AI 產出的全部 8 項成果！

## 實測對象與完賽紀錄（2026/12/01 同機同時段盲測）

| 排名 | AI 桌面整合介面 | 使用模型設定 | 完賽時間（總耗時） | 開圖自修輪數 | 原始作品集 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 🥇 1 | **OpenAI ChatGPT Desktop（Codex）** | `GPT-6.2 Sol（中）` | 下午 5:20（**18 分 23 秒**） | 6 輪 | [`codex/gallery.html`](./codex/gallery.html) · [`SUMMARY.md`](./codex/SUMMARY.md) |
| 🥈 2 | **Google Antigravity（Agentic IDE）** | `Orchestrator Gemini 4 Neon High + Hydrogen High` | 下午 5:30（**Worked 30m**） | 10 輪 | [`antigravity/gallery.html`](./antigravity/gallery.html) · [`SUMMARY.md`](./antigravity/SUMMARY.md) |
| 🥉 3 | **Anthropic Claude Desktop（Cowork）** | `Claude Opus 5.5（中）` | 下午 5:32（**約 31 分鐘**） | 18 輪 | [`claude/gallery.html`](./claude/gallery.html) · [`SUMMARY.md`](./claude/SUMMARY.md) |

## 檔案結構說明

- [`index.html`](./index.html)：**主推薦分享介面** — 16:9 互動簡報網頁（含執行中／完賽介面實拍截圖放大比對、逐題耗時剖析、8 大任務現場互動試玩燈箱）。
- [`1202_三大AI桌面整合介面比較_陳智文.pptx`](./1202_三大AI桌面整合介面比較_陳智文.pptx)：**離線備援簡報** — 7 頁 16:9 原生 PowerPoint 簡報檔。
- [`PROMPT.md`](./PROMPT.md) ／ [`RUBRIC.md`](./RUBRIC.md)：本次 8 題全自動測試指令與隱藏驗收評分表。
- [`codex/`](./codex/)、[`antigravity/`](./antigravity/)、[`claude/`](./claude/)：三家 AI 自主產出的完整 8 項成果與執行日誌。
