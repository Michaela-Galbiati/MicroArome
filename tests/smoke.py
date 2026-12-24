"""Verify standalone MicroArome pages and local comparison behavior in Chromium."""
import os
from playwright.sync_api import sync_playwright, expect
base = os.getenv("BASE_URL", "http://localhost:8000").rstrip("/")
options = {}
if os.getenv("CHROMIUM_PATH"):
    options["executable_path"] = os.environ["CHROMIUM_PATH"]
with sync_playwright() as p:
    browser = p.chromium.launch(**options)
    page = browser.new_page(viewport={"width":1280,"height":800}, reduced_motion="reduce")
    errors, requests = [], []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("request", lambda r: requests.append(r.url))
    page.goto(base+"/")
    expect(page.get_by_role("heading", level=1)).to_contain_text("Uma ideia entre")
    page.get_by_role("link",name="Conhecer a proposta",exact=True).click()
    expect(page).to_have_url(base+"/pesquisa/")
    expect(page.get_by_role("heading",level=1)).to_have_text("Repensar o aproveitamento de resíduos")
    page.get_by_role("link",name="Explorar aplicações",exact=True).click()
    expect(page).to_have_url(base+"/aplicacoes/")
    expect(page.locator(".context-card:visible")).to_have_count(3)
    page.locator("#category").select_option("alimentos")
    expect(page.locator(".context-card:visible")).to_have_count(1)
    page.get_by_role("link",name="Explorar contexto: Contexto de alimentos").click()
    expect(page).to_have_url(base+"/aplicacoes/alimentos/")
    expect(page.get_by_role("heading",level=1)).to_have_text("Contexto de alimentos")
    page.get_by_role("checkbox",name="Incluir Contexto de alimentos na comparação").uncheck()
    page.get_by_role("link",name="Abrir comparação",exact=True).click()
    expect(page).to_have_url(base+"/comparar/")
    expect(page.locator(".context-card:visible")).to_have_count(2)
    page.locator("#lens").select_option("evidence")
    expect(page.locator(".context-card:visible [data-lens]:visible")).to_have_count(2)
    expect(page.locator(".context-card:visible [data-lens=scope]:visible")).to_have_count(0)
    page.go_back()
    expect(page.get_by_role("checkbox",name="Incluir Contexto de alimentos na comparação")).not_to_be_checked()
    page.go_forward()
    expect(page.locator("#lens")).to_have_value("evidence")
    page.reload()
    expect(page.locator(".context-card:visible")).to_have_count(2)
    page.get_by_role("checkbox",name="Aromatização de ambientes").uncheck()
    page.get_by_role("checkbox",name="Fragrâncias e cosméticos").uncheck()
    expect(page.get_by_role("heading",name="Nenhum contexto selecionado")).to_be_visible()
    page.get_by_role("button",name="Restaurar seleção").click()
    expect(page.locator(".context-card:visible")).to_have_count(3)
    expect(page.locator("#lens")).to_have_value("all")
    page.goto(base+"/desafios/")
    summary=page.locator("summary").first
    summary.focus()
    summary.press("Enter")
    expect(page.locator("details").first).to_have_attribute("open","")
    page.goto(base+"/referencias/")
    expect(page.get_by_role("link",name="Consultar publicação original (DOI)")).to_have_attribute("href","https://doi.org/10.1590/S0101-20612006000300004")
    routes=[("/","Uma ideia entre"),("/pesquisa/","Repensar o aproveitamento de resíduos"),("/aplicacoes/","Contextos de aplicação"),("/comparar/","Comparar contextos"),("/desafios/","Perguntas ainda em aberto"),("/referencias/","Leitura crítica da pesquisa"),("/sobre/","Uma apresentação de portfólio"),("/aplicacoes/ambientes/","Aromatização de ambientes"),("/aplicacoes/alimentos/","Contexto de alimentos"),("/aplicacoes/fragrancias/","Fragrâncias e cosméticos")]
    for width in (1280,375,768):
        page.set_viewport_size({"width":width,"height":812})
        for path,title in routes:
            response=page.goto(base+path)
            assert response.ok,path
            expect(page.get_by_role("heading",level=1)).to_contain_text(title)
            expect(page.locator("img,video,audio,form,iframe")).to_have_count(0)
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"),(width,path)
            if os.getenv("SCREENSHOT_DIR") and width in (1280,375) and path in ("/","/comparar/","/aplicacoes/ambientes/"):
                page.screenshot(path=os.path.join(os.environ["SCREENSHOT_DIR"],f"{width}-{path.strip('/').replace('/','-') or 'home'}.png"),full_page=True)
    assert all(r.startswith(base+"/") for r in requests), requests
    assert not errors,errors
    browser.close()
print("10 independent pages, deep links, filters, comparison state, disclosures, reference link, keyboard/mobile and local-only assets: OK")
