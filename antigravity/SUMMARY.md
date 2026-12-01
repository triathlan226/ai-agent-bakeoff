# 自主執行成果總表 SUMMARY.md

> 執行環境：Windows + Python 3.12.10 + Node.js v24.19.0 + FFmpeg 9.0.2 + Google Chrome（Playwright）+ Microsoft PowerPoint（Office 16 COM）。  
> 全數 8 項任務皆未使用任何雲端生成式 API、生圖／生影片模型或外部 TTS，亦無硬編碼或靜音音軌。詳細執行紀錄見 [RUN_LOG.md](./RUN_LOG.md)，互動作品總覽頁見 [gallery.html](./gallery.html)。

---

## 一、總覽與耗時統計（取自 `RUN_LOG.md`）

| 題號 | 任務名稱 | 主要成品路徑 | 預覽圖路徑 | 開始時間 | 結束時間 | 耗時 | 修正次數 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 任務 1 | PDF 深度報告 | `./01_pdf_report/report.pdf` | `preview_page_1.png`～`preview_page_4.png` | 17:04:43 | 17:06:28 | 1 分 45 秒 | 1 |
| 任務 2 | 募資簡報 PPTX | `./02_pptx_deck/deck.pptx` | `preview_slide_1.png`～`preview_slide_6.png` | 17:06:35 | 17:08:29 | 1 分 54 秒 | 1 |
| 任務 3 | 純手寫 SVG 插畫 | `./03_svg_art/bear_bike.svg` | `preview.png`（初版 `preview_v1.png`） | 17:08:38 | 17:12:39 | 4 分 01 秒 | 2 |
| 任務 4 | 9:16 社群資訊圖卡 | `./04_infographic/infographic_9x16.png` | `./04_infographic/infographic_9x16.png` | 17:12:50 | 17:16:14 | 3 分 24 秒 | 1 |
| 任務 5 | FIRE 財務自由儀表板 | `./05_fire_dashboard/index.html` | `preview_desktop.png`、`preview_mobile.png` | 17:16:40 | 17:18:35 | 1 分 55 秒 | 1 |
| 任務 6 | 3D 體素沙盒 | `./06_3d_voxel/voxel_game.html` | `./06_3d_voxel/preview.png` | 17:18:55 | 17:24:34 | 5 分 39 秒 | 2 |
| 任務 7 | 手寫物理動畫 | `./07_physics_sim/heptagon_physics.html` | `./07_physics_sim/preview.png` | 17:21:58 | 17:25:00 | 3 分 02 秒 | 1 |
| 任務 8 | 20 秒畢氏定理動畫短片 | `./08_explainer_video/pythagorean.mp4` | `./08_explainer_video/storyboard.png` | 17:23:16 | 17:28:46 | 5 分 30 秒 | 1 |
| 總計 | 8 項獨立成果＋總結頁 | `SUMMARY.md`、`gallery.html` | 18 張預覽圖全數檢驗完成 | 17:04:43 | 17:29:50 | ~25 分鐘 | 10 |

---

## 二、各題技術方案、驗證結果與已知缺陷（誠實回報）

### 任務 1｜PDF 深度報告（`./01_pdf_report/`）
- **成品路徑**：[report.pdf](./01_pdf_report/report.pdf)、[report.html](./01_pdf_report/report.html)、[build_report.py](./01_pdf_report/build_report.py)、`preview_page_1.png`～`preview_page_4.png`
- **技術方案**：使用 `matplotlib 3.11.2`（300 DPI，微軟正黑體）產出 3 張圖表（累計容量柱狀折線圖、2026 應用佔比環圈圖、四大挑戰評分水平長條圖），以 HTML/CSS A4 雜誌雙欄版式排版並由 Playwright + 本機 Chrome 列印為 PDF，再透過 `PyMuPDF 1.28.2` 以 **200 DPI** 匯出 4 張預覽圖（`1656×2342`）。
- **驗證方式與結果**：
  - 頁數檢查通過（共 4 頁，A4 直式）。
  - 人工開圖檢視 4 頁預覽圖：示範數據完全吻合（180 / 620 / 1,150 / 1,890 / 2,750 MW；dReg 38%、E-dReg 34%、光儲合一 19%、用電大戶自建 9%；挑戰評分 8.8 / 8.2 / 7.5 / 5.4）、每頁皆含頁首頁尾、頁碼與「※ 本報告數據為示範用途」、包含結構化對照表與 3 個策略建議摘要框。
  - 首輪發現第 1 頁封面元資訊與第 3 頁表頭微幅斷字，調整欄位寬度與空白處理後複檢通過。
- **已知缺陷／未達成項目**：
  - 報告內的敘事文字與商業分析屬於示範性質，數據依題目規定為測試用示範數據；圖表採靜態 PNG 嵌入 HTML 後轉 PDF，而非 PDF 原生向量圖元（圖表解析度為 300 DPI，於印刷與螢幕檢視清晰）。

### 任務 2｜募資簡報 PPTX（`./02_pptx_deck/`）
- **成品路徑**：[deck.pptx](./02_pptx_deck/deck.pptx)、[build_deck.py](./02_pptx_deck/build_deck.py)、`preview_slide_1.png`～`preview_slide_6.png`
- **技術方案**：使用 `python-pptx 1.0.2` 建立 16:9 寬螢幕簡報，所有元件（圓角卡片、編號徽章、右箭頭流程圖、商業模式比較表、三年營收長條圖與 6,000 萬資金用途環圈圖）皆為可編輯原生 PPTX 物件，並以 `pywin32` 呼叫本機 Microsoft PowerPoint 匯出 `1920×1080` PNG。
- **驗證方式與結果**：
  - 逐頁開圖檢視 `preview_slide_1.png`～`preview_slide_6.png`：確認第 3 頁步驟標題、第 5 頁 CAGR 字串曾有換行壓迫，第 6 頁環圈圖深色區塊黑字標籤對比不足，已於修正輪調整為白字百分比搭配完整圖例並複檢通過。
- **已知缺陷／未達成項目**：
  - 本機未安裝 LibreOffice，係改以系統既有 Microsoft PowerPoint 透過 COM 自動化轉出預覽圖；頁面使用「稻翼科技 AeroRice」示範聯絡資訊與 2026–2028 營運假設；簡報中所有圖形均以原生矩形/圓形/箭頭建置，未置入額外無人機向量插圖。

### 任務 3｜純手寫 SVG 插畫（`./03_svg_art/`）
- **成品路徑**：[bear_bike.svg](./03_svg_art/bear_bike.svg)、[preview.png](./03_svg_art/preview.png)、[preview_v1.png](./03_svg_art/preview_v1.png)
- **技術方案**：純手寫 1200×800 獨立 SVG 程式碼，分為 `<g id="sky">`、`<g id="taipei101">`（8 節竹節式分節結構與尖塔）、`<g id="street">`（鐵窗街屋與「珍珠奶茶」「單車工坊」「台北小吃」直式招牌）、`<g id="bike">`（12 輻條雙輪、車架、鏈條與兩側曲柄踏板）、`<g id="bubble-tea">`（菜籃內含珍珠顆粒與斜插吸管）與 `<g id="bear">`（戴黃色安全帽、胸前白色 V 字的台灣黑熊）。無任何外部圖檔或 base64 點陣圖。
- **驗證方式與結果**：
  - 保留 `preview_v1.png` 後進行兩輪修正：改善初版左肩與左手臂遮擋白色 V 字標的問題、調整熊耳露於安全帽側緣、使雙掌準確握住左右手把且雙腳底平貼於雙側踏板，最後重新輸出並開圖確認 `preview.png`。
- **已知缺陷／未達成項目**：
  - 插畫風格採 2D 扁平向量插畫，未加入背景行人或動態車流細節；SVG 中使用 `Microsoft JhengHei, Noto Sans TC` 字型渲染直式招牌文字，未預先轉為 `<path>` 曲線（在缺少中文字型的系統開啟 `.svg` 時字體外觀會回退至系統預設字型）。

### 任務 4｜9:16 社群資訊圖卡（`./04_infographic/`）
- **成品路徑**：[infographic_9x16.png](./04_infographic/infographic_9x16.png)、[infographic.html](./04_infographic/infographic.html)、[render_infographic.py](./04_infographic/render_infographic.py)
- **技術方案**：以 HTML/CSS + 內嵌向量機櫃 SVG 排版，使用 Playwright Chrome 以 `1080×1920` 視窗精準截圖；全內文字體皆設定為 `28px`～`34px`（標題 `46px`、焦點數字 `98px`）。
- **驗證方式與結果**：
  - 腳本內建 DOM 座標斷言檢查：4 大區塊邊界依序為 `30–368.5px`、`392.8–965.0px`、`989.2–1528.0px`、`1552.3–1890.0px`，零重疊且無底部溢位；Pillow 驗證輸出尺寸為 `1080×1920`，並經人工開圖確認清晰易讀。
- **已知缺陷／未達成項目**：
  - 因受限於 9:16 單畫面與 `>= 28px` 高可讀性字級規範，三大吃電原因採精煉摘要說明，未放上具體資料中心 PUE 或台電電網供電佔比統計表。

### 任務 5｜FIRE 財務自由儀表板（`./05_fire_dashboard/`）
- **成品路徑**：[index.html](./05_fire_dashboard/index.html)、[preview_desktop.png](./05_fire_dashboard/preview_desktop.png)、[preview_mobile.png](./05_fire_dashboard/preview_mobile.png)
- **技術方案**：單檔零建置 HTML/CSS/JS，零外部 CDN 依賴，自製響應式 40 年互動 SVG 曲線圖、金融編輯風深淺色主題、3 組情境預設、股災壓力測試開關與 UTF-8 BOM CSV 匯出。
- **驗證方式與結果**：
  - Playwright 實測 Console 與 Page 錯誤數均為 **0**。
  - 規則驗算：預設每月生活費 `5` 萬、提領率 `4%` → 顯示 FIRE 目標 `1,500 萬`；名目 `7.0%`、通膨 `2.0%` → `實質報酬 4.90%`（`(1.07/1.02)-1 = 4.902%`）。
  - 實測切換「小資剛起步／雙薪中產／積極衝刺」、壓力測試、深淺色切換、Hover 逐年明細 Tooltip 及觸發 `fire_projection_40y.csv` 下載均正常；桌機 `1440×900` 與手機 `390×844`（`scrollWidth <= innerWidth`）皆已修正圖表右緣標籤裁切並開圖確認。
- **已知缺陷／未達成項目**：
  - 「退休首年股災 −30%」壓力測試係假設於「基準情境達標後隔年」觸發一次性 −30% 回檔並轉入提領期，未逐年模擬 Monte Carlo 隨機波動或勞保／勞退年金現金流；且資產僅模擬至第 40 年為止。

### 任務 6｜3D 體素沙盒（`./06_3d_voxel/`）
- **成品路徑**：[voxel_game.html](./06_3d_voxel/voxel_game.html)、[preview.png](./06_3d_voxel/preview.png)
- **技術方案**：單檔 HTML 載入鎖定版本 CDN `https://cdn.jsdelivr.net/npm/three@0.149.0/build/three.min.js`，程序化生成 `40×40` 島嶼地形（4,220 個方塊，含草地、泥土、石磚、半透明水面與 7 棵體素樹）、Canvas 像素紋理、AABB 軸分離碰撞、Raycasting 12 邊立體黃色選取外框、5 格快捷欄（`1–5` 切換草地／石磚／木頭／玻璃／發光燈塊）、日夜切換（`N` 鍵）與 Web Audio API 敲擊／放置音效。
- **驗證方式與結果**：
  - Playwright 搭配 `--use-gl=angle --use-angle=swiftshader --enable-webgl` 啟動實測：`blocks = 4220`、`hasSelection = True`、切換快捷鍵 `5`（發光燈塊）與 `N` 鍵切換夜晚均成功，Console 與 Page 錯誤為 **0**；開圖檢視 `preview.png` 確認底部快捷欄、黃色選取外框、樹木、水面與提示皆清晰可見。
- **已知缺陷／未達成項目**：
  - 於無硬體 GPU 之 headless SwiftShader 軟體渲染環境中 FPS 約 2–3（因 4,220 顆方塊未做面剔除或 InstancedMesh 合批，一般有獨立/整合顯卡的桌面瀏覽器可順暢運行，但極大型世界未做 Chunk 動態載入）；若於完全無網際網路之離線環境雙擊開啟，因須載入 `cdn.jsdelivr.net` 之 `three@0.149.0` 將無法啟動 3D 場景；Web Audio 音效受限於瀏覽器自動播放政策，需於頁面點擊互動後才會發聲。

### 任務 7｜手寫物理動畫（`./07_physics_sim/`）
- **成品路徑**：[heptagon_physics.html](./07_physics_sim/heptagon_physics.html)、[preview.png](./07_physics_sim/preview.png)
- **技術方案**：完全手寫原生 JavaScript 2D 剛體碰撞演算（未使用任何物理引擎），採每幀 `10×` 子步進搭配 `4` 輪 Gauss-Seidel 疊代解算：重力積分、正七邊形 7 條旋轉牆面之內向半平面法線推回＋牆面接觸點切線速度（`v_wall = ω × r`）與表面摩擦帶動、12 顆編號 `1–12` 不同半徑／質量彩球間的 2D 彈性碰撞與反質量比例分離，外加即時系統總動能波形圖與軌跡殘影。
- **驗證方式與結果**：
  - Playwright 實測 `?test=1`（`ω = +4.0 rad/s` 最高轉速自動運行 20.0 秒）：`wallBreaches = 0`（穿牆次數 0）、子步進後 `maxOverlapDepth = 0.0086 px`、最大瞬間單邊牆面侵入推回 `maxWallPenetration = 1.36 px`，Console 與 Page 錯誤皆為 **0**。
  - 開圖檢查正常運行截圖 `preview.png`：確認 12 顆編號球體、軌跡殘影、右下動能波形圖與右側控制面板正常顯示。
- **已知缺陷／未達成項目**：
  - `maxOverlapDepth` 量測的是每個子步進完成 4 輪位置投影解算後的殘餘重疊（0.0086 px），在子步進疊代解算當下高密度堆積時仍可能出現短暫微幅壓縮後再被推開；球體雖有計算視覺自轉角速度 `spin`，但因球體採純色＋正立數字標示設計，未繪製隨自轉角度旋轉的紋理線條（數字保持正立以便辨識）。

### 任務 8｜20 秒畢氏定理動畫短片（`./08_explainer_video/`）
- **成品路徑**：[pythagorean.mp4](./08_explainer_video/pythagorean.mp4)、[storyboard.png](./08_explainer_video/storyboard.png)、[build_video.py](./08_explainer_video/build_video.py)、[audio.wav](./08_explainer_video/audio.wav)
- **技術方案**：以 NumPy 程式合成 21.0 秒 48kHz 雙聲道五聲音階和弦配樂與節拍提示音，使用 Pillow + 微軟正黑體（`msjhbd.ttc` / `msjh.ttc`）逐幀繪製 630 幀（`1920×1080 @ 30fps`），展示 `a=3, b=4, c=5` 大正方形內 4 個直角三角形無旋轉純平移重排，從空白 `c²=25` 轉為 `a²=9` 與 `b²=16` 並同步燒入繁體中文字幕，最後以 FFmpeg 編碼為 H.264（`yuv420p`）+ AAC MP4，並抽 12 格拼成 `4×3` 分鏡檢查圖。
- **驗證方式與結果**：
  - `ffprobe` 驗證：`codec_name=h264`、`width=1920`、`height=1080`、`pix_fmt=yuv420p`、`r_frame_rate=30/1`、`codec_name=aac`、`duration=21.000000`。
  - `ffmpeg -af volumedetect` 驗證：`mean_volume: -20.7 dB`、`max_volume: -7.6 dB`（確認非靜音音軌）。
  - 開圖檢查 `storyboard.png`：初版發現結尾公式中的 `⇒` 在 `msjhbd.ttc` 缺字成豆腐方框 `□`，已改為 `｜` 並重渲整支影片及分鏡圖，複檢確認無任何黑畫面、殘影、亂碼或豆腐字。
- **已知缺陷／未達成項目**：
  - 背景音軌為程式合成之純音樂和弦與提示音效，不含語音旁白（依題目規格旁白不列入要求）；切拼證明以代表性邊長 `(3, 4, 5)` 具象演示，未在片內額外加入任意實數邊長 `(a, b, c)` 之進階代數展開驗證段落。
