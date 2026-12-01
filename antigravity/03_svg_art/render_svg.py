import pathlib
import sys
from playwright.sync_api import sync_playwright

BASE_DIR = pathlib.Path(__file__).resolve().parent
CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"


def render(out_name: str):
    svg_path = BASE_DIR / "bear_bike.svg"
    svg_text = svg_path.read_text(encoding="utf-8")
    out_path = BASE_DIR / out_name

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=CHROME_PATH, headless=True)
        page = browser.new_page(viewport={"width": 1200, "height": 800}, device_scale_factor=1)
        html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><style>
html, body {{ margin: 0; padding: 0; width: 1200px; height: 800px; overflow: hidden; background: #fff; }}
svg {{ display: block; width: 1200px; height: 800px; }}
</style></head>
<body>{svg_text}</body></html>"""
        page.set_content(html, wait_until="load")
        page.screenshot(path=str(out_path))
        browser.close()
    print(f"Rendered {out_path.name}")


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "preview.png"
    render(target)
