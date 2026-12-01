import pathlib
from PIL import Image
from playwright.sync_api import sync_playwright

BASE_DIR = pathlib.Path(__file__).resolve().parent
CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"


def render():
    html_uri = (BASE_DIR / "infographic.html").as_uri()
    out_png = BASE_DIR / "infographic_9x16.png"

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=CHROME_PATH, headless=True)
        page = browser.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
        page.goto(html_uri, wait_until="load")
        layout = page.evaluate("""() => {
            const secs = [...document.querySelectorAll('.canvas > section')].map(s => {
                const r = s.getBoundingClientRect();
                return { cls: s.className, top: r.top, bottom: r.bottom, h: r.height };
            });
            return { scrollH: document.documentElement.scrollHeight, secs };
        }""")
        print("Layout check:", layout)
        for i in range(len(layout["secs"]) - 1):
            assert layout["secs"][i]["bottom"] <= layout["secs"][i + 1]["top"] + 1, "Section overlap!"
        assert layout["secs"][-1]["bottom"] <= 1920, "Bottom overflow!"
        page.screenshot(path=str(out_png), full_page=False)
        browser.close()

    with Image.open(out_png) as im:
        print(f"Rendered {out_png.name}: {im.size[0]}x{im.size[1]}")
        assert im.size == (1080, 1920), f"Unexpected size {im.size}"


if __name__ == "__main__":
    render()
