# UI Architecture & Interaction Spec — 三大 AI 桌面整合介面實測簡報

## 1. 情境 Brief、受眾與情緒目標（Phase 1）
- **角色 / Persona（使用者）**：主講人陳智文（於 16:9 投影幕前向內部同事分享），以及會後透過 GitHub Pages 連結自行點閱與試玩的同事。
- **情境與目標（Scenario & Primary Goal）**：
  - **唯一主任務（Primary Task）**：在 16:9 螢幕上一頁一頁清楚對照 **ChatGPT Codex、Google Antigravity、Claude Desktop 三款桌面整合介面的工作流差異與 8 大任務實測表現**，並能隨時一鍵打開真實產出（互動網頁、3D 沙盒、物理模擬、影片、PDF）現場展示，無須跳出瀏覽器切換資料夾。
  - **次目標（Secondary Goal）**：放大檢視介面截圖細節（如 Git Diff、進度清單、內建預覽破圖現象）或切換 8 題個別成品。
  - **低頻目標（Low-Frequency Goal）**：下載離線備援版 `.pptx` 簡報，或開啟三家原始 `gallery.html`／`SUMMARY.md`。
  - **罕見目標（Rare Goal）**：查看原始測試題目 `PROMPT.md` 與評分標準 `RUBRIC.md`。
- **情緒任務（Emotional Job）**：專業、客觀、節奏明快（Calm, Clear, Credible）——有真實計時與截圖佐證，一眼看懂三種桌面 Agent UI 的設計哲學差異。
- **避免語氣（Avoided Tone）**：避免空泛行銷口號、避免偏袒單一廠商、避免把內部驗收規格術語直接當標題。
- **語氣層級（Voice Register）**：資深實測者對同事的實務分享（精準數據＋白話洞察）。

## 2. 使用者旅程與互動狀態機（Phase 2: Journey & State Machine）
### 使用者旅程（User Journey）
1. **開場破題（Slide 1）**：投影 16:9 封面與實測時間軸（17:20 Codex → 17:30 Antigravity → 17:32 Claude），30 秒建立全局印象；主講人痛點是不想在簡報與 24 個檔案間手忙腳亂切換，機會點是單一舞台整合簡報與 Live Demo。
2. **執行中介面差異（Slide 2）**：對照三家執行過程截圖（對話內嵌預覽 vs. 10 步動態清單 vs. 摺疊指令與即時寫檔計時），點擊任一截圖可全螢幕放大看細節。
3. **完賽交付介面差異（Slide 3）**：對照三家收尾畫面（Git Diff 變更卡 vs. 原生表格與檔案膠囊 vs. 雙欄分割預覽與誠實缺陷自白）。
4. **速度、自修與查證行為對決（Slide 4）**：以橫條圖與關鍵發現比較三家的執行策略（Codex 18m23s 並主動查證農業部與內嵌離線套件、Antigravity 10 次自修抓出影片缺字、Claude 18 次視覺自修打磨版面）。
5. **8 大任務成品同台檢閱與 Live Demo（Slide 5）**：透過任務切換籤（01–08）同屏並排三家預覽圖，現場點擊「實機試玩 / 播放影片」直接於燈箱內操作 FIRE 試算、3D 體素沙盒、七邊形物理或播放 20 秒有聲動畫。
6. **團隊選型建議與總結（Slide 6）**：依工作場景（極速開發與 Git 審閱／長流程多步控管／高美感排版與嚴謹自省）給出明確選用指南，附三家完整作品集入口與離線 PPTX 下載。

### State Model（狀態機）
| 狀態 | 進入條件 | 必顯資訊 | 隱藏資訊 | 離開條件 |
| :--- | :--- | :--- | :--- | :--- |
| `slide-active`（預設簡報態） | 載入頁面或按 `←`/`→`/章節籤 | 當前唯一開啟之 `tabpanel` 簡報舞台、頁碼進度、下一步按鈕 | 其餘 5 個簡報章節（`hidden` + `data-state="closed"`）、燈箱 | 切換章節或開啟燈箱 |
| `task-comparing`（八題切換態） | 於第 5 頁切換題號 `01`–`08` | 選中題號之三家並排成品圖、耗時/自修輪數、一鍵試玩按鈕 | 未選中題號之資料與 SVG 初版對照（按需切換） | 切換其他題號或翻頁 |
| `lightbox-image`（截圖放大態） | 點擊任一介面截圖或成品預覽圖 | 高解析原圖、圖說、同組前後張切換、`Esc` 關閉提示 | 背景舞台互動焦點鎖定 | 按 `Esc` 或點擊關閉 |
| `live-demo`（實機試玩燈箱） | 點擊「實機試玩 / 預覽成品」 | 內嵌 `iframe` 或 `<video>` 執行真實成品、三家即時切換鈕、新分頁開啟鈕 | 簡報翻頁快捷鍵暫停以免與 WASD 遊戲衝突 | 按關閉鈕回到原簡報頁 |

## 3. 資訊優先序與首屏揭露策略（Phase 4: Visibility Plan & Content Audit）
- **Primary Question**：這三個 AI 桌面整合介面（ChatGPT Codex、Antigravity、Claude Desktop）實際跑同一份高難度任務時，介面體驗與產出品質差在哪裡？
- **首屏保留（`must-see-now`）**：當前簡報頁主舞台（佔比 `> 82%`）、頂部 6 章節進度導覽籤（`role="tablist"`）、底部上下頁主 CTA 與全螢幕切換。
- **下一步才需要看（`next-step-only`）**：第 2～6 頁內容，收納於 `role="tabpanel" hidden data-state="closed"` 容器，由章節籤或方向鍵觸發揭露。
- **按需參考（`on-demand-reference`）**：高解析截圖放大檢視、8 題實機互動 `iframe` 試玩、原始 `PROMPT.md` / `RUBRIC.md` 與離線 `.pptx` 下載，收納於 Modal 燈箱與頂部次要工具鈕（`hidden_now_because`: 避免首屏堆滿 24 張圖形成卡片農場；`reveal_trigger`: 使用者點擊放大或試玩；`container`: `#demo-modal` / `#zoom-modal`）。
- **異常與輔助狀態（`error-only` / `keep-off-first-viewport`）**：若個別成品（如體素沙盒）需網路載入 CDN 或需點擊啟動音效，於試玩燈箱頂部顯示單行操作提示，不佔用主簡報版面。

### 資訊架構表（Information Architecture）
| 模組 | 是否首屏必須 | 顯示條件 | 建議容器 | 是否可收合 |
| :--- | :--- | :--- | :--- | :--- |
| 頂部章節導覽與全螢幕列 | 是 | 常駐（高度 52px） | `<header>` + `role="tablist"` | 否（極簡單行） |
| 當前簡報主舞台（Slide 1–6） | 是（僅當前頁） | 對應章節啟用時 | `<main id="main-stage" class="workbench">` 內之 `role="tabpanel"` | 其餘頁 `hidden` |
| 8 題同台對照切換器 | 否 | 進入 Slide 5 時顯示 | Slide 5 內部分段控制列 | 按題切換 |
| 實機 Demo / 截圖放大燈箱 | 否 | 點擊「試玩」或圖片時 | `<dialog id="media-modal" hidden>` | 可關閉（`Esc`） |
| 底部簡報進度與主 CTA 列 | 是 | 常駐（高度 48px） | `<footer>` | 否 |
