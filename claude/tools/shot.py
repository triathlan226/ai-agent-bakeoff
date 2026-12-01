# -*- coding: utf-8 -*-
"""通用截圖工具：python shot.py <檔案或URL> <輸出png> <寬> <高> [等待毫秒] [--full] [--js "程式碼"]
同時印出 Console 錯誤與頁面錯誤，用於自我驗證。"""
import sys, json
from pathlib import Path
from playwright.sync_api import sync_playwright

args = sys.argv[1:]
src, out, w, h = args[0], args[1], int(args[2]), int(args[3])
wait = int(args[4]) if len(args) > 4 and args[4].isdigit() else 500
full = "--full" in args
js = args[args.index("--js") + 1] if "--js" in args else None
scale = float(args[args.index("--scale") + 1]) if "--scale" in args else 1

url = src if src.startswith(("http", "file:")) else Path(src).resolve().as_uri()
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", args=["--use-gl=angle", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
    ctx = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=scale)
    pg = ctx.new_page()
    errs = []
    pg.on("console", lambda m: errs.append(f"[console.{m.type}] {m.text}") if m.type in ("error", "warning") else None)
    pg.on("pageerror", lambda e: errs.append(f"[pageerror] {e}"))
    pg.goto(url)
    pg.wait_for_timeout(wait)
    if js:
        r = pg.evaluate(js)
        if r is not None:
            print("JS:", json.dumps(r, ensure_ascii=False))
        pg.wait_for_timeout(400)
    pg.screenshot(path=out, full_page=full)
    b.close()
print("ERRORS:", errs if errs else "none")
