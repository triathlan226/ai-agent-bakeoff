import pathlib
from playwright.sync_api import sync_playwright

BASE_DIR = pathlib.Path(__file__).resolve().parent
CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"


def verify():
    url = (BASE_DIR / "index.html").as_uri()
    errors = []

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=CHROME_PATH, headless=True)

        # Desktop 1440x900
        page = browser.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=1)
        page.on("console", lambda m: errors.append(f"console.{m.type}: {m.text}") if m.type == "error" else None)
        page.on("pageerror", lambda e: errors.append(f"pageerror: {e}"))
        page.goto(url, wait_until="load")

        target_text = page.locator("#kpiTarget").inner_text()
        real_badge = page.locator("#realRateBadge").inner_text()
        print("Default KPI target:", target_text, "|", real_badge)
        assert "1,500 萬" in target_text, f"Expected 1,500 萬, got {target_text}"

        # Capture clean desktop preview
        page.screenshot(path=str(BASE_DIR / "preview_desktop.png"))

        # Test interactive controls: presets, stress toggle, dark mode, hover, CSV export
        page.locator('[data-preset="starter"]').click()
        assert "1,200 萬" in page.locator("#kpiTarget").inner_text()
        page.locator('[data-preset="couple"]').click()
        assert "1,500 萬" in page.locator("#kpiTarget").inner_text()

        page.locator("#stressCard").click()
        assert page.evaluate("window.__fireState && document.getElementById('stressToggle').checked === true")
        page.locator("#stressCard").click()

        page.locator("#themeToggle").click()
        assert page.evaluate("document.documentElement.getAttribute('data-theme') === 'dark'")
        page.locator("#themeToggle").click()

        # Hover over chart center to check tooltip appears
        box = page.locator("#hitArea").bounding_box()
        page.mouse.move(box["x"] + box["width"] * 0.5, box["y"] + box["height"] * 0.5)
        assert page.locator("#chartTooltip").is_visible(), "Tooltip should appear on hover"

        # Test CSV download trigger
        with page.expect_download() as dl_info:
            page.locator("#exportCsv").click()
        dl = dl_info.value
        print("CSV download verified:", dl.suggested_filename)

        # Mobile 390x844
        m_page = browser.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=1)
        m_page.on("console", lambda m: errors.append(f"mobile console.{m.type}: {m.text}") if m.type == "error" else None)
        m_page.on("pageerror", lambda e: errors.append(f"mobile pageerror: {e}"))
        m_page.goto(url, wait_until="load")
        horiz_overflow = m_page.evaluate("document.documentElement.scrollWidth > window.innerWidth")
        print("Mobile horizontal overflow:", horiz_overflow)
        assert not horiz_overflow, "Mobile page has horizontal overflow!"
        m_page.screenshot(path=str(BASE_DIR / "preview_mobile.png"))

        browser.close()

    print("Console/page errors:", len(errors))
    assert len(errors) == 0, f"Errors found: {errors}"


if __name__ == "__main__":
    verify()
