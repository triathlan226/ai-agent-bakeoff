import pathlib
from playwright.sync_api import sync_playwright

BASE_DIR = pathlib.Path(__file__).resolve().parent
CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"


def verify():
    url = (BASE_DIR / "voxel_game.html").as_uri()
    errors = []

    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path=CHROME_PATH,
            headless=True,
            args=[
                "--use-gl=angle",
                "--use-angle=swiftshader",
                "--enable-webgl",
                "--ignore-gpu-blocklist",
            ],
        )
        page = browser.new_page(viewport={"width": 1280, "height": 720}, device_scale_factor=1)
        page.on("console", lambda m: errors.append(f"console.{m.type}: {m.text}") if m.type == "error" else None)
        page.on("pageerror", lambda e: errors.append(f"pageerror: {e}"))

        page.goto(url, wait_until="networkidle")
        page.wait_for_timeout(1200)

        dbg = page.evaluate("window.__voxelDebug")
        print("Initial debug:", dbg)
        assert dbg and dbg["blocks"] > 1000, f"World failed to build: {dbg}"
        assert dbg["hasSelection"] is True, "Selection wireframe outline not visible!"

        # Capture daytime preview with hotbar + wireframe outline
        page.screenshot(path=str(BASE_DIR / "preview.png"))

        # Test hotbar switching (key 5 -> lamp) and Day/Night toggle (N)
        page.keyboard.press("Digit5")
        active_text = page.locator(".slot.active .slot-name").inner_text()
        print("Switched slot 5:", active_text)
        assert active_text == "發光燈塊"

        page.keyboard.press("KeyN")
        page.wait_for_timeout(300)
        assert page.evaluate("window.__voxelDebug.isNight") is True

        browser.close()

    print("Console/page errors:", len(errors))
    assert len(errors) == 0, f"Errors found: {errors}"


if __name__ == "__main__":
    verify()
