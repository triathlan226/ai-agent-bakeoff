# 八項成果交付摘要

[作品展示頁](gallery.html) · [執行紀錄](RUN_LOG.md)

| 題號 | 成品 | 耗時 | 修正輪數 |
|---:|---|---:|---:|
| 01 | [電網與儲能專題](01_pdf_report/report.pdf) | 1 分 10 秒 | 0 |
| 02 | [稻翼科技募資簡報](02_pptx_deck/deck.pptx) | 1 分 15 秒 | 0 |
| 03 | [夕陽下的台北單車](03_svg_art/bear_bike.svg) | 1 分 54 秒 | 2 |
| 04 | [AI 資料中心用電圖解](04_infographic/infographic_9x16.png) | 1 分 28 秒 | 2 |
| 05 | [FIRE 財務自由試算](05_fire_dashboard/index.html) | 2 分 09 秒 | 0 |
| 06 | [潮汐方島](06_3d_voxel/voxel_game.html) | 3 分 45 秒 | 1 |
| 07 | [旋轉七邊形](07_physics_sim/heptagon_physics.html) | 2 分 23 秒 | 0 |
| 08 | [20 秒看懂畢氏定理](08_explainer_video/pythagorean.mp4) | 3 分 13 秒 | 0 |

## 01｜電網與儲能專題

- 成品位於 `01_pdf_report/report.pdf`。
- **技術方案**　Python 產生版面及向量 SVG 圖表，Chrome 匯出 A4 PDF，PyMuPDF 以 160 dpi 轉 PNG。
- **驗證結果**　逐頁開圖檢查，PDF 有 3 頁，且每頁都有示範用途頁尾。從 PDF 抽字核對容量、占比和挑戰評分。
- **已知缺陷／使用限制**　數據按題目原樣使用，僅供示範。
- **預覽**　[報告第 1 頁](01_pdf_report/preview_page_1.png) · [報告第 2 頁](01_pdf_report/preview_page_2.png) · [報告第 3 頁](01_pdf_report/preview_page_3.png)

## 02｜稻翼科技募資簡報

- 成品位於 `02_pptx_deck/deck.pptx`。
- **技術方案**　python-pptx 建立 16:9 原生物件，PowerPoint 16.0 匯出 1600×900 PNG。
- **驗證結果**　逐頁檢視 6 張 PowerPoint 預覽。檢查 PPTX 結構，確認第 4 頁含原生表格，第 5 頁含原生柱狀圖和營收資料，且檔內沒有匯入的點陣圖片。
- **已知缺陷／使用限制**　比較表、募資用途比例與成長敘事為提案假設。聯絡信箱使用 .example 示範網域。痛點卡的普查與年報口徑、年份各異。
- **預覽**　[封面](02_pptx_deck/preview_slide_1.png) · [農業痛點](02_pptx_deck/preview_slide_2.png) · [產品流程](02_pptx_deck/preview_slide_3.png) · [商業模式](02_pptx_deck/preview_slide_4.png) · [營收預測](02_pptx_deck/preview_slide_5.png) · [資金用途](02_pptx_deck/preview_slide_6.png)
- **痛點卡資料來源**　[農業部農家規模資料](https://www.moa.gov.tw/ws.php?id=2447512) · [農業統計年報](https://agrstat.moa.gov.tw/moasdweb/book/Book_File.ashx?chapter_id=1443_11_2) · [2020 年農林漁牧業普查整理](https://agrstat.moa.gov.tw/moasdweb/common/Download_file.ashx?list_id=184)

## 03｜夕陽下的台北單車

- 成品位於 `03_svg_art/bear_bike.svg`。
- **技術方案**　以程式組合手寫 SVG 路徑、形狀與語意分層，Chrome 以 1200×800 渲染。
- **驗證結果**　開圖比較初版與成品。修正前臂曲線、握把與踏板位置，補強遠側手掌的握姿。最終 SVG 在 Chrome 無 XML 解析錯誤。
- **已知缺陷／使用限制**　以 Chrome 與目前安裝的繁中字型驗證。街景招牌在其他系統會使用可用的繁中字型。
- **預覽**　[最終插畫](03_svg_art/preview.png) · [修正前版本](03_svg_art/preview_v1.png)

## 04｜AI 資料中心用電圖解

- 成品位於 `04_infographic/infographic_9x16.png`。
- **技術方案**　原生 HTML/CSS 版面與手繪 SVG 機櫃，Chrome 以原尺寸 1080×1920 截圖。
- **驗證結果**　視覺檢查四個區塊、機櫃對比與字級。確認圖片為 1080×1920，內文與附註至少 28px，頁尾位於畫布內。
- **已知缺陷／使用限制**　約 10 倍屬題目要求的早期示例，會隨任務與模型而異。10 kW 與 120 kW 以上用於比較典型量級，實際機櫃功率依配置而異。
- **預覽**　[9:16 社群圖卡](04_infographic/infographic_9x16.png)
- **量級與估計資料來源**　[IEA《Key Questions on Energy and AI》](https://www.iea.org/reports/key-questions-on-energy-and-ai) · [NVIDIA GB200 硬體規格](https://docs.nvidia.com/dgx/dgxgb200-user-guide/hardware.html)

## 05｜FIRE 財務自由試算

- 成品位於 `05_fire_dashboard/index.html`。
- **技術方案**　原生 HTML/CSS/JavaScript 與 SVG，單檔離線執行。
- **驗證結果**　用 Chrome 驗證 1440×900 和 390×844，確認無 Console 錯誤。每月 5 萬、提領率 4% 得 1,500 萬。核算實質報酬率與股災落點，實測滑鼠及鍵盤查值、三個預設、深色、輸入驗證與下載 41 筆逐年 CSV。
- **已知缺陷／使用限制**　依年末資產判定首次達標。股災在各情境首次達標後一年扣除 30%。曲線假設持續投入，未建模退休提領、稅費或投資波動。
- **預覽**　[桌面版](05_fire_dashboard/preview_desktop.png) · [手機版](05_fire_dashboard/preview_mobile.png)

## 06｜潮汐方島

- 成品位於 `06_3d_voxel/voxel_game.html`。
- **技術方案**　單檔嵌入 three.js 0.160.1（MIT），使用 WebGL 實例化方塊、光影與 Web Audio 合成音效。
- **驗證結果**　用 Chrome 實測 40×40 地形、選框、游標鎖定及環視、移動及碰撞、跳躍、拆放方塊、快捷鍵、日夜與音訊啟動。Console 與頁面錯誤皆為 0。開圖確認快捷欄與選取外框可見。
- **已知缺陷／使用限制**　完整操作以桌面鍵盤與滑鼠及支援 WebGL 的瀏覽器為前提。方塊修改保留在當次頁面。
- **預覽**　[沙盒實際畫面](06_3d_voxel/preview.png)

## 07｜旋轉七邊形

- 成品位於 `07_physics_sim/heptagon_physics.html`。
- **技術方案**　Canvas 2D 與原生 JavaScript，1/480 秒固定步長。牆面以相對速度求反彈與切線摩擦，球間按逆質量分離並施加衝量。
- **驗證結果**　Chrome 實測三個滑桿、慢動作、殘影、重新投放與總動能。測試模式以 2.8 弧度／秒、重力 850 像素／秒² 跑滿 20 秒、9,600 步。穿牆 0 次，約束解算後最大球間重疊 0.00007880 像素，解算前峰值 1.9937 像素。
- **已知缺陷／使用限制**　測試使用固定初始投放，結果代表該組參數。穿牆判定採單球在單步解算後超出牆面 0.01 像素以上。
- **預覽**　[物理模擬實際畫面](07_physics_sim/preview.png)
- **重跑最高轉速自測**　[開啟 20 秒測試模式](07_physics_sim/heptagon_physics.html?test=1)

## 08｜20 秒看懂畢氏定理

- 成品位於 `08_explainer_video/pythagorean.mp4`。
- **技術方案**　Python、Pillow 與 Noto Sans／Serif TC 逐格繪製，NumPy 合成音樂，FFmpeg 編碼及拼分鏡。
- **驗證結果**　以程式檢查 600 格的三角形均在大正方形內，且彼此內部無交疊。FFprobe 驗證 1920×1080、30 fps、H.264、yuv420p、AAC、20.00 秒。音軌峰值 -16.5 dB，完整解碼無錯誤。FFmpeg 以 50 格間距擷取 12 幅，檢視 4×3 分鏡的圖形與繁中字幕。
- **已知缺陷／使用限制**　成片以燒錄字幕和程式合成配樂解說。四塊中三塊依序平移，左上原位保留，最後與斜對角三角形拼成長方形。
- **預覽**　[12 格分鏡](08_explainer_video/storyboard.png)
