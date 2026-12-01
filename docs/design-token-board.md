# Design Token Board — 三大 AI 桌面整合介面實測簡報舞台

## 1. 視覺方向與純度聲明（Direction Purity）
- **採用方向**：**Warm Editorial Briefing Stage（暖白編輯簡報舞台）**——專為 16:9 會議室投影與高信任工程分享打造。以高對比深墨字、溫潤米白畫布、三家產品語意色標（Codex 森林青、Antigravity 皇家靛藍、Claude 琥珀赤陶）建立清晰辨識度，讓截圖與作品原圖成為唯一主角。
- **明確不採用**：
  - 不採用深紫藍霓虹 AI 模板漸層或發光外框。
  - 不採用 SaaS 數據卡片農場（Card Farm）或向下無限捲動的長頁。
  - 不採用 Admin 後台側邊欄擠壓 16:9 投影可視面積。

## 2. Semantic Color Tokens
| Token | Value | 用途與語意 |
| :--- | :--- | :--- |
| `--bg-canvas` | `#F5F3EE` | 16:9 投影外框與頁面柔和基底，降低投影強光刺眼感 |
| `--bg-stage` | `#FFFDF9` | 主簡報舞台表面（Primary Stage Surface） |
| `--bg-subtle` | `#EDE9E0` | 次級切換器、膠囊標籤與表頭底色 |
| `--bg-ink` | `#16181D` | 深色強調舞台、全螢幕燈箱與高對比按鈕底色 |
| `--text-primary` | `#16181D` | 主標題與核心論點文字（對比度 > 14:1） |
| `--text-secondary` | `#4A4F59` | 輔助說明與表格內文（對比度 > 7:1） |
| `--text-muted` | `#6E7480` | 頁碼、時間戳與鍵盤操作提示 |
| `--border-hairline` | `#DDD7CB` | 區塊分隔線與細框 |
| `--border-strong` | `#B9B1A2` | 互動焦點與選取邊框 |
| `--brand-codex` | `#0F766E` | OpenAI ChatGPT Codex（`GPT-6.2 Sol 中`）代表色 |
| `--brand-codex-soft` | `#E6F4F1` | Codex 標籤與重點底色 |
| `--brand-agy` | `#1D4ED8` | Google Antigravity（`Gemini 4 Neon + Hydrogen`）代表色 |
| `--brand-agy-soft` | `#E8EFFD` | Antigravity 標籤與重點底色 |
| `--brand-claude` | `#B45309` | Anthropic Claude Desktop（`Opus 5.5 中`）代表色 |
| `--brand-claude-soft` | `#FEF3E2` | Claude 標籤與重點底色 |
| `--accent-primary` | `#16181D` | 唯一主行動（下一頁 / 啟動實機 Demo） |
| `--focus-ring` | `#1D4ED8` | 鍵盤無障礙 `:focus-visible` 外框 |

## 3. Typography Tokens
- **Display / Slide Title (`--font-display`)**：`"Noto Serif TC", "PMingLiU", serif` — 建立雜誌簡報的權威感與章節記憶點。
- **UI & Body (`--font-sans`)**：`"Noto Sans TC", "Microsoft JhengHei", system-ui, sans-serif` — 確保投影幕遠距離清晰易讀。
- **Data & Metrics (`--font-mono`)**：`"JetBrains Mono", "Cascadia Mono", Consolas, monospace` — 用於耗時（`18m 23s`）、程式碼行數（`+1,607 -0`）與物理指標，一律啟用 `font-variant-numeric: tabular-nums`。

| Scale Token | Fluid Size | Weight / Line-Height | 用途 |
| :--- | :--- | :--- | :--- |
| `--text-hero` | `clamp(2rem, 3.4vw, 3.25rem)` | `800 / 1.18` | 封面主標題 |
| `--text-slide-title` | `clamp(1.35rem, 2.1vw, 2.05rem)` | `800 / 1.25` | 各頁簡報核心結論句 |
| `--text-section` | `clamp(1.02rem, 1.25vw, 1.22rem)` | `700 / 1.35` | 三家欄位標題與任務名 |
| `--text-body` | `clamp(0.9rem, 1.02vw, 1.02rem)` | `400 / 1.55` | 簡報重點條列（投影最佳視認度） |
| `--text-caption` | `clamp(0.78rem, 0.86vw, 0.88rem)` | `500 / 1.4` | 圖說、膠囊標籤、快捷鍵提示 |

## 4. Spatial, Radius & Elevation Tokens
- **Viewport Budget**：桌面版鎖定 `100dvh` 單畫面簡報舞台（頂部導覽列 `52px`＋中央 `main-stage` 佔比 `> 82%`＋底部簡報控制列 `48px`），嚴禁無意圖垂直溢出；小螢幕（`< 960px`）自動切換為單欄可捲動檢視。
- **Spacing Scale**：`--space-1: 4px`, `--space-2: 8px`, `--space-3: 12px`, `--space-4: 16px`, `--space-5: 24px`, `--space-6: 32px`。
- **Radius**：`--radius-sm: 8px`, `--radius-md: 12px`, `--radius-lg: 18px`, `--radius-pill: 999px`。
- **Shadow**：`--shadow-stage: 0 12px 36px rgba(22, 24, 29, 0.07)`、`--shadow-modal: 0 24px 64px rgba(0, 0, 0, 0.42)`。
- **Motion**：`--ease-out: cubic-bezier(0.22, 1, 0.36, 1)`，轉場 `180ms`；完整支援 `@media (prefers-reduced-motion: reduce)`。
