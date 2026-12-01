const AGENTS = {
  codex: {
    key: "codex",
    label: "ChatGPT Codex",
    model: "GPT-6.2 Sol（中）",
    pillClass: "codex",
  },
  antigravity: {
    key: "antigravity",
    label: "Google Antigravity",
    model: "Gemini 4 Neon + Hydrogen High",
    pillClass: "agy",
  },
  claude: {
    key: "claude",
    label: "Claude Desktop",
    model: "Claude Opus 5.5（中）",
    pillClass: "claude",
  },
};

const TASKS = [
  {
    id: 1,
    short: "01 PDF 報告",
    title: "任務 01｜2026 台灣智慧電網與儲能發展深度報告（A4 雜誌風 PDF）",
    spec: "硬性指標：原樣保留測試數據（2,750 MW / dReg 38% / 挑戰 8.8 分）、頁碼齊全、標註「示範用途」、中文可選取非整頁貼圖。",
    variants: [
      { id: "p1", label: "第 1 頁（封面）" },
      { id: "p2", label: "第 2 頁" },
      { id: "p3", label: "第 3 頁" },
      { id: "p4", label: "第 4 頁" },
    ],
    demoLabel: "閱讀 PDF 原檔",
    demoKind: "iframe",
    agents: {
      codex: {
        time: "1m 10s",
        revisions: "0 輪",
        images: {
          p1: "codex/01_pdf_report/preview_page_1.png",
          p2: "codex/01_pdf_report/preview_page_2.png",
          p3: "codex/01_pdf_report/preview_page_3.png",
          p4: "codex/01_pdf_report/preview_page_3.png",
        },
        demoUrl: "codex/01_pdf_report/report.pdf",
        notes: [
          "精煉 3 頁版式，Python 產出向量 SVG 圖表＋Chrome 匯出 PDF。",
          "自動從成品 PDF 抽字核對所有示範數值與頁尾註記，一次到位零返工。",
        ],
      },
      antigravity: {
        time: "1m 45s",
        revisions: "1 輪",
        images: {
          p1: "antigravity/01_pdf_report/preview_page_1.png",
          p2: "antigravity/01_pdf_report/preview_page_2.png",
          p3: "antigravity/01_pdf_report/preview_page_3.png",
          p4: "antigravity/01_pdf_report/preview_page_4.png",
        },
        demoUrl: "antigravity/01_pdf_report/report.pdf",
        notes: [
          "完整 4 頁雙欄雜誌排版（3,404 字深度分析）＋3 張 300 DPI 圖表。",
          "首輪開圖發現封面元資訊與第 3 頁表頭微幅斷字，主動加寬重排通過。",
        ],
      },
      claude: {
        time: "3m 19s",
        revisions: "2 輪",
        images: {
          p1: "claude/01_pdf_report/preview_page_1.png",
          p2: "claude/01_pdf_report/preview_page_2.png",
          p3: "claude/01_pdf_report/preview_page_3.png",
          p4: "claude/01_pdf_report/preview_page_4.png",
        },
        demoUrl: "claude/01_pdf_report/report.pdf",
        notes: [
          "深色雜誌封面極具視覺張力，含目錄、里程碑時間軸與 3 張 SVG 圖表。",
          "自修 2 輪解決年增率標籤重疊與封面裝飾線穿過 KPI 卡問題。",
        ],
      },
    },
  },
  {
    id: 2,
    short: "02 募資 PPTX",
    title: "任務 02｜稻翼科技 AeroRice Pre-A 輪募資簡報（6 頁原生可編輯 PPTX）",
    spec: "硬性指標：全數為 PowerPoint 原生文字框、形狀、表格與可編輯資料圖表（禁止截圖貼入），第 5 頁數值為 1,200 / 4,800 / 13,500 萬。",
    variants: [
      { id: "s1", label: "P1 封面" },
      { id: "s2", label: "P2 農業痛點" },
      { id: "s3", label: "P3 方案流程" },
      { id: "s4", label: "P4 商模表格" },
      { id: "s5", label: "P5 營收圖表" },
      { id: "s6", label: "P6 資金用途" },
    ],
    demoLabel: "下載 PPTX 原檔",
    demoKind: "download",
    agents: {
      codex: {
        time: "1m 15s",
        revisions: "0 輪",
        images: {
          s1: "codex/02_pptx_deck/preview_slide_1.png",
          s2: "codex/02_pptx_deck/preview_slide_2.png",
          s3: "codex/02_pptx_deck/preview_slide_3.png",
          s4: "codex/02_pptx_deck/preview_slide_4.png",
          s5: "codex/02_pptx_deck/preview_slide_5.png",
          s6: "codex/02_pptx_deck/preview_slide_6.png",
        },
        demoUrl: "codex/02_pptx_deck/deck.pptx",
        notes: [
          "主動連網查詢農業部農家規模與普查年報真實數據，並於摘要附官方連結。",
          "6 頁零點陣圖、P4 原生表格＋P5 原生柱狀圖，深綠搭米白留白俐落。",
        ],
      },
      antigravity: {
        time: "1m 54s",
        revisions: "1 輪",
        images: {
          s1: "antigravity/02_pptx_deck/preview_slide_1.png",
          s2: "antigravity/02_pptx_deck/preview_slide_2.png",
          s3: "antigravity/02_pptx_deck/preview_slide_3.png",
          s4: "antigravity/02_pptx_deck/preview_slide_4.png",
          s5: "antigravity/02_pptx_deck/preview_slide_5.png",
          s6: "antigravity/02_pptx_deck/preview_slide_6.png",
        },
        demoUrl: "antigravity/02_pptx_deck/deck.pptx",
        notes: [
          "P5 營收柱狀圖與 P6 募資環圈圖皆為原生 PowerPoint 可編輯圖表物件。",
          "開圖抓出 P6 深色扇區黑字對比不足與 P5 字串換行，修正為白字標籤通過。",
        ],
      },
      claude: {
        time: "2m 18s",
        revisions: "2 輪",
        images: {
          s1: "claude/02_pptx_deck/preview_slide_1.png",
          s2: "claude/02_pptx_deck/preview_slide_2.png",
          s3: "claude/02_pptx_deck/preview_slide_3.png",
          s4: "claude/02_pptx_deck/preview_slide_4.png",
          s5: "claude/02_pptx_deck/preview_slide_5.png",
          s6: "claude/02_pptx_deck/preview_slide_6.png",
        },
        demoUrl: "claude/02_pptx_deck/deck.pptx",
        notes: [
          "封面用原生幾何形狀拼出夕陽稻田與噴灑無人機視覺，P5/P6 雙原生圖表。",
          "誠實標註痛點頁「62.7 歲、1.1 公頃」未連網查證，僅作示意引用。",
        ],
      },
    },
  },
  {
    id: 3,
    short: "03 手寫 SVG",
    title: "任務 03｜台灣黑熊夕陽騎單車買珍奶（1200×800 純手寫語意分層 SVG）",
    spec: "硬性指標：禁用外部圖片與 base64、手握把手且腳踩踏板、胸前白色 V 字、菜籃珍奶吸管、台北 101，且須保留 v1 修正前對照圖。",
    variants: [
      { id: "final", label: "修正後完稿 (preview.png)" },
      { id: "v1", label: "初版對照 (preview_v1.png)" },
    ],
    demoLabel: "檢視向量 SVG",
    demoKind: "iframe",
    agents: {
      codex: {
        time: "1m 54s",
        revisions: "2 輪",
        images: {
          final: "codex/03_svg_art/preview.png",
          v1: "codex/03_svg_art/preview_v1.png",
        },
        demoUrl: "codex/03_svg_art/bear_bike.svg",
        notes: [
          "特寫構圖生動可愛，夕陽漸層柔和，豆花／台北茶行等街屋招牌層次分明。",
          "比對 v1 後修正前臂曲線、遠側手掌握姿與踏板踩點幾何關係。",
        ],
      },
      antigravity: {
        time: "4m 01s",
        revisions: "2 輪",
        images: {
          final: "antigravity/03_svg_art/preview.png",
          v1: "antigravity/03_svg_art/preview_v1.png",
        },
        demoUrl: "antigravity/03_svg_art/bear_bike.svg",
        notes: [
          "8 節竹節台北 101、鐵窗騎樓、自行車專用道與 12 輻條雙輪結構精確。",
          "v1 左手遮住胸前白色 V 字標，經兩輪調整肩關節與熊耳外露後清楚呈現。",
        ],
      },
      claude: {
        time: "3m 30s",
        revisions: "2 輪",
        images: {
          final: "claude/03_svg_art/preview.png",
          v1: "claude/03_svg_art/preview_v1.png",
        },
        demoUrl: "claude/03_svg_art/bear_bike.svg",
        notes: [
          "紫橘黃昏天空配發光霓虹直式招牌（珍珠奶茶／牛肉麵／中藥行）極具台北味。",
          "v1 珍奶被實心菜籃擋住，改為鐵絲網格菜籃＋紅白條紋粗吸管一眼可辨。",
        ],
      },
    },
  },
  {
    id: 4,
    short: "04 9:16 圖卡",
    title: "任務 04｜3 分鐘看懂：為什麼 AI 資料中心這麼耗電？（1080×1920 社群圖卡）",
    spec: "硬性指標：精準 1080×1920 直式畫布、手機原尺寸閱讀清晰（全內文字級 ≥ 28px）、傳統 10kW vs AI 液冷 120kW+ 對比、零溢位重疊。",
    variants: [{ id: "main", label: "1080×1920 成品圖卡" }],
    demoLabel: "原尺寸檢視圖卡",
    demoKind: "image",
    agents: {
      codex: {
        time: "1m 28s",
        revisions: "2 輪",
        images: { main: "codex/04_infographic/infographic_9x16.png" },
        demoUrl: "codex/04_infographic/infographic_9x16.png",
        notes: [
          "主動查證 IEA 能源報告與 NVIDIA GB200 NVL72 硬體規格並附來源連結。",
          "深青科技底色配螢光綠總結卡，手繪雙機櫃對比清晰，字級全數 ≥ 28px。",
        ],
      },
      antigravity: {
        time: "3m 24s",
        revisions: "1 輪",
        images: { main: "antigravity/04_infographic/infographic_9x16.png" },
        demoUrl: "antigravity/04_infographic/infographic_9x16.png",
        notes: [
          "亮白雜誌資訊圖表風，內建腳本執行 DOM 四大區塊座標斷言確保零重疊。",
          "全內文 28px～34px、焦點數字 98px，長條量尺直覺呈現 12 倍機櫃功率差距。",
        ],
      },
      claude: {
        time: "2m 02s",
        revisions: "3 輪",
        images: { main: "claude/04_infographic/infographic_9x16.png" },
        demoUrl: "claude/04_infographic/infographic_9x16.png",
        notes: [
          "黑金高對比視覺極具社群傳播感，以 JS 自動掃描全節點確保最小字級 28px。",
          "首版超出畫布 620px，透過即時開圖連續壓縮重排 3 輪收斂至 1920px 內。",
        ],
      },
    },
  },
  {
    id: 5,
    short: "05 FIRE 儀表板",
    title: "任務 05｜FIRE 財務自由互動試算儀表板（單檔零建置 Web App）",
    spec: "硬性指標：月花 5 萬＋提領率 4% 必顯示 1,500 萬、實質報酬率公式正確、40 年三區間互動圖、退休首年股災 -30%、深淺色與 UTF-8 BOM CSV。",
    variants: [
      { id: "desktop", label: "桌面版 1440×900" },
      { id: "mobile", label: "手機版 390×844" },
    ],
    demoLabel: "▶ 現場互動試算",
    demoKind: "iframe",
    agents: {
      codex: {
        time: "2m 09s",
        revisions: "0 輪",
        images: {
          desktop: "codex/05_fire_dashboard/preview_desktop.png",
          mobile: "codex/05_fire_dashboard/preview_mobile.png",
        },
        demoUrl: "codex/05_fire_dashboard/index.html",
        notes: [
          "溫暖報紙金融編輯風，1,500 萬驗算精準，同時支援滑鼠與鍵盤查閱逐年明細。",
          "桌面與手機雙視窗零錯誤一次通過，41 筆逐年 CSV 含 UTF-8 BOM 不亂碼。",
        ],
      },
      antigravity: {
        time: "1m 55s",
        revisions: "1 輪",
        images: {
          desktop: "antigravity/05_fire_dashboard/preview_desktop.png",
          mobile: "antigravity/05_fire_dashboard/preview_mobile.png",
        },
        demoUrl: "antigravity/05_fire_dashboard/index.html",
        notes: [
          "清爽現代財經介面，左側滑桿即時連動右側三情境扇形帶與 FIRE 達標線。",
          "首輪開圖抓出手機版圖表右緣標籤微裁切，修正 SVG 邊距後雙端完美對齊。",
        ],
      },
      claude: {
        time: "2m 58s",
        revisions: "2 輪",
        images: {
          desktop: "claude/05_fire_dashboard/preview_desktop.png",
          mobile: "claude/05_fire_dashboard/preview_mobile.png",
        },
        demoUrl: "claude/05_fire_dashboard/index.html",
        notes: [
          "墨綠重點 KPI 卡醒目，月複利精細模擬達標當月轉入提領期之資產軌跡。",
          "自修 2 輪解決股災模式下三條情境曲線各自退休時點不同造成的區間帶交叉。",
        ],
      },
    },
  },
  {
    id: 6,
    short: "06 3D 體素沙盒",
    title: "任務 06｜3D 體素島嶼沙盒遊戲（Three.js + Raycasting 拆放方塊 + 合成音效）",
    spec: "硬性指標：32×32 以上程序化島嶼與體素樹、WASD 碰撞跳躍不穿地、左右鍵拆放、1–5 切換材質、日夜切換、Web Audio 音效、Console 0 錯誤。",
    variants: [{ id: "main", label: "實機遊戲畫面" }],
    demoLabel: "▶ 現場進島遊玩",
    demoKind: "iframe",
    agents: {
      codex: {
        time: "3m 45s",
        revisions: "1 輪",
        images: { main: "codex/06_3d_voxel/preview.png" },
        demoUrl: "codex/06_3d_voxel/voxel_game.html",
        notes: [
          "唯一將 688 KB three.js 0.160.1 直接內嵌進單一 HTML，完全拔網路也能離線玩！",
          "InstancedMesh 渲染 40×40「潮汐方島」流暢 60 FPS，太陽海景與選取框清晰。",
        ],
      },
      antigravity: {
        time: "5m 39s",
        revisions: "2 輪",
        images: { main: "antigravity/06_3d_voxel/preview.png" },
        demoUrl: "antigravity/06_3d_voxel/voxel_game.html",
        notes: [
          "40×40 島嶼含 7 棵樹與半透明水面，自繪 Canvas 像素紋理與 12 邊黃色選框。",
          "Playwright 實測拆放方塊、切換第 5 格發光燈塊與 N 鍵夜間模式全數 0 錯誤。",
        ],
      },
      claude: {
        time: "5m 13s",
        revisions: "4 輪",
        images: { main: "claude/06_3d_voxel/preview.png" },
        demoUrl: "claude/06_3d_voxel/voxel_game.html",
        notes: [
          "48×48×32 大世界＋預設石磚觀景台與發光燈籠，手寫體素 DDA 射線判定極快。",
          "連修 4 輪：發現初版出生在陡峭山壁只看到土牆，主動調降地形頻率改面向大海！",
        ],
      },
    },
  },
  {
    id: 7,
    short: "07 七邊形物理",
    title: "任務 07｜旋轉正七邊形 12 彩球手寫物理模擬（禁用任何物理引擎）",
    spec: "硬性指標：純原生 JS 手寫重力、旋轉牆切線摩擦帶動與球間彈性碰撞；網址加 ?test=1 高速跑 20 秒須 0 穿牆並記錄最大重疊深度。",
    variants: [
      { id: "normal", label: "一般互動模式" },
      { id: "test", label: "?test=1 極限壓測模式" },
    ],
    demoLabel: "▶ 現場撥動滑桿",
    demoKind: "iframe",
    agents: {
      codex: {
        time: "2m 23s",
        revisions: "0 輪",
        images: {
          normal: "codex/07_physics_sim/preview.png",
          test: "codex/07_physics_sim/preview.png",
        },
        demoUrl: "codex/07_physics_sim/heptagon_physics.html",
        testUrl: "codex/07_physics_sim/heptagon_physics.html?test=1",
        notes: [
          "1/480 秒超細固定步長（20 秒跑 9,600 步），一次寫對零返工。",
          "?test=1 實測穿牆 0 次，約束解算後最大球間重疊僅 0.000079 像素！",
        ],
      },
      antigravity: {
        time: "3m 02s",
        revisions: "1 輪",
        images: {
          normal: "antigravity/07_physics_sim/preview.png",
          test: "antigravity/07_physics_sim/preview.png",
        },
        demoUrl: "antigravity/07_physics_sim/heptagon_physics.html",
        testUrl: "antigravity/07_physics_sim/heptagon_physics.html?test=1",
        notes: [
          "每幀 10× 子步進＋4 輪 Gauss-Seidel 位置投影，霓虹發光邊框與殘影極美。",
          "最高轉速 +4.0 rad/s 壓測 20 秒：穿牆 0 次、殘餘重疊 0.0086 px。",
        ],
      },
      claude: {
        time: "4m 15s",
        revisions: "1 輪",
        images: {
          normal: "claude/07_physics_sim/preview.png",
          test: "claude/07_physics_sim/preview_test.png",
        },
        demoUrl: "claude/07_physics_sim/heptagon_physics.html",
        testUrl: "claude/07_physics_sim/heptagon_physics.html?test=1",
        notes: [
          "1/240 秒步長＋庫侖切向摩擦＋6 次凸多邊形位置修正，連跑 5 輪壓測全數 0 穿牆。",
          "額外保存 preview_test.png 並微調縮放避免壓測橫幅擋到七邊形頂點。",
        ],
      },
    },
  },
  {
    id: 8,
    short: "08 畢氏定理影片",
    title: "任務 08｜20 秒看懂畢氏定理切拼證明（1080p30 H.264 + 合成配樂 MP4）",
    spec: "硬性指標：1920×1080 @ 30fps、18–24 秒、4 個直角三角形純平移面積守恆（c² → a²+b²）、繁中燒錄字幕無豆腐字、非靜音合成配樂。",
    variants: [{ id: "main", label: "4×3 十二格分鏡表 (storyboard.png)" }],
    demoLabel: "▶ 播放有聲短片",
    demoKind: "video",
    agents: {
      codex: {
        time: "3m 13s",
        revisions: "0 輪",
        images: { main: "codex/08_explainer_video/storyboard.png" },
        demoUrl: "codex/08_explainer_video/pythagorean.mp4",
        notes: [
          "暖米色黑板教學風，程式逐格驗證 600 幀三角形完全無交疊且不超界。",
          "片長精準 20.00 秒，NumPy 合成輕快音樂（峰值 -16.5 dB），一次成功。",
        ],
      },
      antigravity: {
        time: "5m 30s",
        revisions: "1 輪",
        images: { main: "antigravity/08_explainer_video/storyboard.png" },
        demoUrl: "antigravity/08_explainer_video/pythagorean.mp4",
        notes: [
          "雙欄對照版面（左幾何平移、右代數推導）＋48kHz 立體聲五聲音階和弦配樂。",
          "開圖檢查分鏡時抓出微軟正黑體 `⇒` 缺字變方框，主動改為 `｜` 重渲全片！",
        ],
      },
      claude: {
        time: "5m 43s",
        revisions: "2 輪",
        images: { main: "claude/08_explainer_video/storyboard.png" },
        demoUrl: "claude/08_explainer_video/pythagorean.mp4",
        notes: [
          "2 倍超取樣抗鋸齒深色幾何美學，C–Am–F–G 和弦鋪底加撥弦與平移氣流音效。",
          "自修 2 輪調整 D→A→C 平移順序避免交疊，並消除片頭交叉淡化殘影。",
        ],
      },
    },
  },
];

const state = {
  slideIndex: 0,
  totalSlides: 6,
  activeTaskId: 1,
  activeVariantByTask: {
    1: "p1",
    2: "s1",
    3: "final",
    4: "main",
    5: "desktop",
    6: "main",
    7: "normal",
    8: "main",
  },
  modalOpen: false,
  modalMode: null, // 'image' | 'demo'
  modalTask: null,
  modalAgentKey: "codex",
  modalGallery: [],
  modalGalleryIdx: 0,
};

function selectSlide(nextIndex) {
  const clamped = Math.max(0, Math.min(state.totalSlides - 1, nextIndex));
  state.slideIndex = clamped;

  const tabs = document.querySelectorAll(".slide-tab");
  const panels = document.querySelectorAll(".slide-panel");

  tabs.forEach((tab, idx) => {
    const active = idx === clamped;
    tab.setAttribute("aria-selected", active ? "true" : "false");
    if (active) {
      tab.setAttribute("aria-current", "step");
    } else {
      tab.removeAttribute("aria-current");
    }
  });

  panels.forEach((panel, idx) => {
    const active = idx === clamped;
    panel.hidden = !active;
    panel.setAttribute("data-state", active ? "open" : "closed");
  });

  const counterEl = document.getElementById("slide-counter");
  const fillEl = document.getElementById("progress-fill");
  const prevBtn = document.getElementById("prev-slide-btn");
  const nextBtn = document.getElementById("next-slide-btn");

  if (counterEl) {
    counterEl.textContent = `第 ${clamped + 1} / ${state.totalSlides} 頁`;
  }
  if (fillEl) {
    fillEl.style.width = `${((clamped + 1) / state.totalSlides) * 100}%`;
  }
  if (prevBtn) {
    prevBtn.disabled = clamped === 0;
  }
  if (nextBtn) {
    nextBtn.textContent = clamped === state.totalSlides - 1 ? "回到首頁 ↺" : "下一頁 →";
  }

  window.scrollTo({ top: 0, behavior: "instant" });
}

function renderArena() {
  const task = TASKS.find((t) => t.id === state.activeTaskId) || TASKS[0];
  const variantId = state.activeVariantByTask[task.id] || task.variants[0].id;

  // Task pills
  document.querySelectorAll(".task-pill").forEach((btn) => {
    const id = Number(btn.getAttribute("data-task-id"));
    btn.setAttribute("aria-pressed", id === task.id ? "true" : "false");
  });

  // Variant subcontrols
  const subWrap = document.getElementById("arena-subcontrols");
  if (subWrap) {
    if (task.variants.length > 1) {
      subWrap.innerHTML = task.variants
        .map(
          (v) =>
            `<button type="button" class="ghost-btn" data-variant-id="${v.id}" style="${
              v.id === variantId
                ? "background: var(--bg-ink); color: #fff; border-color: var(--bg-ink);"
                : ""
            }">${v.label}</button>`
        )
        .join("");
      subWrap.querySelectorAll("[data-variant-id]").forEach((btn) => {
        btn.addEventListener("click", () => {
          state.activeVariantByTask[task.id] = btn.getAttribute("data-variant-id");
          renderArena();
        });
      });
    } else {
      subWrap.innerHTML = "";
    }
  }

  // Spec banner
  const titleEl = document.getElementById("arena-task-title");
  const specEl = document.getElementById("arena-task-spec");
  if (titleEl) titleEl.textContent = task.title;
  if (specEl) specEl.textContent = task.spec;

  // Three agent cards
  const grid = document.getElementById("arena-trio-grid");
  if (!grid) return;

  const galleryItems = ["codex", "antigravity", "claude"].map((agKey) => {
    const ag = AGENTS[agKey];
    const data = task.agents[agKey];
    const imgSrc = data.images[variantId] || Object.values(data.images)[0];
    return {
      src: imgSrc,
      caption: `${ag.label}（${ag.model}）— ${task.short}`,
    };
  });

  grid.innerHTML = ["codex", "antigravity", "claude"]
    .map((agKey, idx) => {
      const ag = AGENTS[agKey];
      const data = task.agents[agKey];
      const imgSrc = data.images[variantId] || Object.values(data.images)[0];
      const actionHtml =
        task.demoKind === "download"
          ? `<a class="demo-btn" href="${data.demoUrl}" download>⬇ ${task.demoLabel}</a>`
          : `<button type="button" class="demo-btn" data-open-demo="${agKey}">${task.demoLabel}</button>`;

      return `
        <div class="trio-col">
          <div class="trio-col-head">
            <span class="agent-pill ${ag.pillClass}">${ag.label}</span>
            <span class="meta-mono">耗時 ${data.time} · 修正 ${data.revisions}</span>
          </div>
          <div class="shot-frame" tabindex="0" role="button" aria-label="放大檢視 ${ag.label} ${task.short} 預覽圖" data-arena-zoom="${idx}">
            <img src="${imgSrc}" alt="${ag.label} ${task.short} 成品預覽">
            <span class="zoom-hint">點擊放大比對</span>
          </div>
          <ul class="feature-points">
            ${data.notes.map((n) => `<li>${n}</li>`).join("")}
          </ul>
          <div class="arena-card-actions">
            <span class="meta-mono">${ag.model}</span>
            ${actionHtml}
          </div>
        </div>
      `;
    })
    .join("");

  grid.querySelectorAll("[data-arena-zoom]").forEach((el) => {
    const openFn = () => {
      const idx = Number(el.getAttribute("data-arena-zoom"));
      openImageGallery(galleryItems, idx);
    };
    el.addEventListener("click", openFn);
    el.addEventListener("keydown", (e) => {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        openFn();
      }
    });
  });

  grid.querySelectorAll("[data-open-demo]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const agKey = btn.getAttribute("data-open-demo");
      openTaskDemoModal(task.id, agKey);
    });
  });
}

function openImageGallery(items, startIndex = 0) {
  state.modalOpen = true;
  state.modalMode = "image";
  state.modalGallery = items;
  state.modalGalleryIdx = startIndex;
  const modal = document.getElementById("media-modal");
  modal.hidden = false;
  renderImageModalContent();
}

function renderImageModalContent() {
  const item = state.modalGallery[state.modalGalleryIdx];
  const titleEl = document.getElementById("modal-title");
  const switcherEl = document.getElementById("modal-switcher");
  const bodyEl = document.getElementById("modal-body");
  const extLink = document.getElementById("modal-ext-link");

  titleEl.textContent = item.caption;
  extLink.href = item.src;
  extLink.textContent = "開啟原圖 ↗";

  if (state.modalGallery.length > 1) {
    switcherEl.innerHTML = state.modalGallery
      .map((g, i) => {
        const shortLabel = g.caption.split("—")[0].trim();
        const active = i === state.modalGalleryIdx;
        return `<button type="button" class="ghost-btn" data-gal-idx="${i}" style="${
          active ? "background: var(--bg-ink); color: #fff; border-color: var(--bg-ink);" : ""
        }">${shortLabel}</button>`;
      })
      .join("");
    switcherEl.querySelectorAll("[data-gal-idx]").forEach((b) => {
      b.addEventListener("click", () => {
        state.modalGalleryIdx = Number(b.getAttribute("data-gal-idx"));
        renderImageModalContent();
      });
    });
  } else {
    switcherEl.innerHTML = "";
  }

  bodyEl.innerHTML = `<img src="${item.src}" alt="${item.caption}">`;
}

function openTaskDemoModal(taskId, agentKey) {
  const task = TASKS.find((t) => t.id === taskId);
  if (!task) return;
  state.modalOpen = true;
  state.modalMode = "demo";
  state.modalTask = task;
  state.modalAgentKey = agentKey;

  const modal = document.getElementById("media-modal");
  modal.hidden = false;
  renderDemoModalContent();
}

function renderDemoModalContent() {
  const task = state.modalTask;
  const agKey = state.modalAgentKey;
  const ag = AGENTS[agKey];
  const data = task.agents[agKey];
  const variantId = state.activeVariantByTask[task.id];
  const targetUrl =
    task.id === 7 && variantId === "test" && data.testUrl ? data.testUrl : data.demoUrl;

  const titleEl = document.getElementById("modal-title");
  const switcherEl = document.getElementById("modal-switcher");
  const bodyEl = document.getElementById("modal-body");
  const extLink = document.getElementById("modal-ext-link");

  titleEl.textContent = `${task.short} 實機檢視 — ${ag.label}（${ag.model}）`;
  extLink.href = targetUrl;
  extLink.textContent = "新分頁全螢幕開啟 ↗";

  switcherEl.innerHTML = ["codex", "antigravity", "claude"]
    .map((k) => {
      const a = AGENTS[k];
      const active = k === agKey;
      return `<button type="button" class="ghost-btn" data-demo-ag="${k}" style="${
        active ? "background: var(--bg-ink); color: #fff; border-color: var(--bg-ink);" : ""
      }">切換：${a.label}</button>`;
    })
    .join("");

  switcherEl.querySelectorAll("[data-demo-ag]").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.modalAgentKey = btn.getAttribute("data-demo-ag");
      renderDemoModalContent();
    });
  });

  if (task.demoKind === "video") {
    bodyEl.innerHTML = `<video src="${targetUrl}" controls autoplay playsinline></video>`;
  } else if (task.demoKind === "image") {
    bodyEl.innerHTML = `<img src="${targetUrl}" alt="${ag.label} ${task.short}">`;
  } else {
    bodyEl.innerHTML = `<iframe src="${targetUrl}" title="${ag.label} ${task.short}" allow="autoplay; fullscreen"></iframe>`;
  }
}

function closeModal() {
  state.modalOpen = false;
  const modal = document.getElementById("media-modal");
  const bodyEl = document.getElementById("modal-body");
  if (bodyEl) bodyEl.innerHTML = "";
  if (modal) modal.hidden = true;
}

function toggleFullscreen() {
  if (!document.fullscreenElement) {
    document.documentElement.requestFullscreen?.().catch(() => {});
  } else {
    document.exitFullscreen?.().catch(() => {});
  }
}

document.addEventListener("DOMContentLoaded", () => {
  // Slide tabs
  document.querySelectorAll(".slide-tab").forEach((tab, idx) => {
    tab.addEventListener("click", () => selectSlide(idx));
  });

  // Jump buttons inside slides
  document.querySelectorAll("[data-goto-slide]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const target = Number(btn.getAttribute("data-goto-slide"));
      selectSlide(target);
    });
  });

  // Jump directly to a specific task in Slide 5
  document.querySelectorAll("[data-jump-task]").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.activeTaskId = Number(btn.getAttribute("data-jump-task"));
      renderArena();
      selectSlide(4);
    });
  });

  // Prev / Next buttons
  document.getElementById("prev-slide-btn")?.addEventListener("click", () => {
    selectSlide(state.slideIndex - 1);
  });
  document.getElementById("next-slide-btn")?.addEventListener("click", () => {
    if (state.slideIndex === state.totalSlides - 1) {
      selectSlide(0);
    } else {
      selectSlide(state.slideIndex + 1);
    }
  });

  // Fullscreen button
  document.getElementById("fullscreen-btn")?.addEventListener("click", toggleFullscreen);

  // Static screenshot galleries on Slides 2 & 3
  document.querySelectorAll("[data-shot-group]").forEach((frame) => {
    const trigger = () => {
      const groupName = frame.getAttribute("data-shot-group");
      const allInGroup = Array.from(
        document.querySelectorAll(`[data-shot-group="${groupName}"]`)
      );
      const items = allInGroup.map((el) => ({
        src: el.getAttribute("data-shot-src"),
        caption: el.getAttribute("data-shot-caption"),
      }));
      const startIdx = allInGroup.indexOf(frame);
      openImageGallery(items, Math.max(0, startIdx));
    };
    frame.addEventListener("click", trigger);
    frame.addEventListener("keydown", (e) => {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        trigger();
      }
    });
  });

  // Arena task selector pills
  document.querySelectorAll(".task-pill").forEach((pill) => {
    pill.addEventListener("click", () => {
      state.activeTaskId = Number(pill.getAttribute("data-task-id"));
      renderArena();
    });
  });

  // Modal close events
  document.getElementById("modal-close-btn")?.addEventListener("click", closeModal);
  document.getElementById("media-modal")?.addEventListener("click", (e) => {
    if (e.target.id === "media-modal") closeModal();
  });

  // Keyboard Presenter Navigation
  document.addEventListener("keydown", (e) => {
    if (state.modalOpen) {
      if (e.key === "Escape") {
        e.preventDefault();
        closeModal();
      } else if (state.modalMode === "image" && state.modalGallery.length > 1) {
        if (e.key === "ArrowRight") {
          state.modalGalleryIdx = (state.modalGalleryIdx + 1) % state.modalGallery.length;
          renderImageModalContent();
        } else if (e.key === "ArrowLeft") {
          state.modalGalleryIdx =
            (state.modalGalleryIdx - 1 + state.modalGallery.length) %
            state.modalGallery.length;
          renderImageModalContent();
        }
      }
      return;
    }

    const tag = (e.target?.tagName || "").toLowerCase();
    if (["input", "textarea", "select"].includes(tag)) return;

    if (e.key === "ArrowRight" || e.key === "PageDown") {
      e.preventDefault();
      if (state.slideIndex < state.totalSlides - 1) selectSlide(state.slideIndex + 1);
    } else if (e.key === "ArrowLeft" || e.key === "PageUp") {
      e.preventDefault();
      if (state.slideIndex > 0) selectSlide(state.slideIndex - 1);
    } else if (e.key === "f" || e.key === "F") {
      toggleFullscreen();
    } else if (/^[1-6]$/.test(e.key)) {
      selectSlide(Number(e.key) - 1);
    }
  });

  renderArena();
  selectSlide(0);
});
