import pathlib
import time
from playwright.sync_api import sync_playwright

BASE_DIR = pathlib.Path(__file__).resolve().parent
CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"


def verify():
    base_url = (BASE_DIR / "heptagon_physics.html").as_uri()
    errors = []

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=CHROME_PATH, headless=True)

        # 1. Normal mode preview screenshot (after 3.5s active bouncing with trails + KE waveform)
        page = browser.new_page(viewport={"width": 1280, "height": 760}, device_scale_factor=1)
        page.on("console", lambda m: errors.append(f"console.{m.type}: {m.text}") if m.type == "error" else None)
        page.on("pageerror", lambda e: errors.append(f"pageerror: {e}"))
        page.goto(base_url, wait_until="load")
        page.wait_for_timeout(3500)
        page.screenshot(path=str(BASE_DIR / "preview.png"))
        normal_stats = page.evaluate("window.__stats")
        print("Normal mode stats:", normal_stats)
        page.close()

        # 2. Self-test ?test=1 (20 seconds at max speed +4.0 rad/s)
        tpage = browser.new_page(viewport={"width": 1280, "height": 760}, device_scale_factor=1)
        tpage.on("console", lambda m: errors.append(f"test console.{m.type}: {m.text}") if m.type == "error" else None)
        tpage.on("pageerror", lambda e: errors.append(f"test pageerror: {e}"))
        tpage.goto(base_url + "?test=1", wait_until="load")
        tpage.wait_for_function("window.__stats && window.__stats.done === true", timeout=35000)
        test_stats = tpage.evaluate("window.__stats")
        print("Self-test ?test=1 stats:", test_stats)
        assert test_stats["wallBreaches"] == 0, f"Wall breach detected: {test_stats}"
        tpage.close()

        browser.close()

    print("Console/page errors:", len(errors))
    assert len(errors) == 0, f"Errors found: {errors}"


if __name__ == "__main__":
    verify()
