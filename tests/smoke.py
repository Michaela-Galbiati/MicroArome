"""Verify the built MicroArome presentation in Chromium."""
import os
from playwright.sync_api import sync_playwright, expect

base = os.getenv("BASE_URL", "http://localhost:8000")
options = {}
if os.getenv("CHROMIUM_PATH"):
    options["executable_path"] = os.environ["CHROMIUM_PATH"]
with sync_playwright() as p:
    browser = p.chromium.launch(**options)
    page = browser.new_page(viewport={"width": 1280, "height": 800})
    errors = []
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    page.goto(base)
    expect(page.get_by_role("heading", level=1)).to_be_visible()
    expect(page.locator(".notice")).to_contain_text("não um produto comercial")
    for anchor in ("projeto","pesquisa","produto","mercado","desafios"):
        page.locator(f"nav a[href='#{anchor}']").click()
        expect(page).to_have_url(f"{base}/#{anchor}")
        expect(page.locator(f"#{anchor}")).to_be_visible()
    # Disclosure content is closed by default and works with keyboard.
    summary = page.locator("summary").first
    expect(page.locator("details").first).not_to_have_attribute("open", "")
    summary.focus()
    summary.press("Enter")
    expect(page.locator("details").first).to_have_attribute("open", "")
    expect(page.locator("details").first.get_by_text("Uma eventual aplicação")).to_be_visible()
    summary.press("Enter")
    expect(page.locator("details").first).not_to_have_attribute("open", "")
    expect(page.locator("form")).to_have_count(0)
    expect(page.get_by_role("link", name="Consultar referência original (SciELO)")).to_have_attribute("href", "https://www.scielo.br/j/cta/a/kfL5X7WYyrSvTdxqnsCNkNj/abstract/?lang=pt")
    for img in page.locator("img").all():
        img.scroll_into_view_if_needed()
        expect(img).to_be_visible()
        assert img.evaluate("(img) => img.complete && img.naturalWidth > 0")
    if os.getenv("SCREENSHOT_DIR"):
        page.screenshot(path=os.path.join(os.environ["SCREENSHOT_DIR"],"desktop.png"),full_page=True)
    for width in (375,768):
        page.set_viewport_size({"width":width,"height":812})
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    page.set_viewport_size({"width":375,"height":812})
    if os.getenv("SCREENSHOT_DIR"):
        page.screenshot(path=os.path.join(os.environ["SCREENSHOT_DIR"],"mobile.png"),full_page=True)
    assert not errors, errors
    browser.close()
print("Desktop, mobile, navigation, images, disclosures and demo scope: OK")
