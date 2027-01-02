from pathlib import Path
from playwright.sync_api import sync_playwright
import sys

home = sys.argv[1] if len(sys.argv)>1 else (Path.cwd() / "index.html").as_uri()
with sync_playwright() as driver:
    browser = driver.chromium.launch(channel="chrome")
    for width in [1440, 390, 768, 320]:
        page = browser.new_page(viewport={"width": width, "height": 900})
        page.set_default_timeout(4500)
        page.goto(home, wait_until="domcontentloaded")
        page.wait_for_selector("nav")
        page.wait_for_timeout(400)
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        assert page.locator("nav a[href*='esm3'], nav a[href*='logic-expert']").count()==0
        assert page.locator("nav a[href='https://www.elkrockai.com/']").count()==1
        assert page.locator("#research .paper a").count()>=4
        page.locator('nav a[href="#research"]').click()
        page.wait_for_timeout(950)
        assert page.locator("#research h2").bounding_box()["y"] >= page.locator("nav").bounding_box()["height"]
        for key,total in [('selected',6),('all',17),('wip',8),('done',9),('selected',6)]:
            page.locator(f'[data-filter="{key}"]').click()
            assert page.locator(".work-media:visible").count()==total
        for slug in ("esm3","logic-expert"):
            page.locator(f'#proj-{slug} h3 a').click()
            page.wait_for_selector('dialog[open]')
            page.keyboard.press("Escape")
        print(width, "passed")
        page.close()
    browser.close()
