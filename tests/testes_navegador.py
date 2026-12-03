"""Testes automatizados do site em navegador (Playwright).

Uso:
    pip install playwright
    python -m playwright install chromium
    python -m http.server 8765        # na pasta raiz do repositório
    python tests/testes_navegador.py  # em outro terminal

Verifica, em 5 larguras de tela e nos modos claro e escuro:
- se cada página (Início, Cardápio, História, Contato) aparece;
- se não há rolagem lateral nem erros de JavaScript;
- se a busca do cardápio filtra e mostra a mensagem de "nada encontrado";
- se os atalhos de seção levam até a seção certa.
"""
import asyncio
import sys

from playwright.async_api import async_playwright

BASE = "http://localhost:8765/"
LARGURAS = [360, 390, 768, 1280, 1920]
PAGINAS = ["inicio", "cardapio", "historia", "contato"]


async def main() -> int:
    falhas = []
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        for tema in ["light", "dark"]:
            for largura in LARGURAS:
                ctx = await browser.new_context(viewport={"width": largura, "height": 900}, color_scheme=tema)
                page = await ctx.new_page()
                erros = []
                page.on("pageerror", lambda e: erros.append(str(e)))
                for pagina in PAGINAS:
                    await page.goto(BASE + "#" + pagina)
                    await page.wait_for_timeout(250)
                    largura_doc = await page.evaluate("document.documentElement.scrollWidth")
                    visivel = await page.evaluate(
                        f"document.querySelector('[data-view={pagina}]').classList.contains('on')")
                    if largura_doc > largura:
                        falhas.append(f"{tema} {largura}px #{pagina}: rolagem lateral ({largura_doc}px)")
                    if not visivel:
                        falhas.append(f"{tema} {largura}px #{pagina}: página não apareceu")
                if erros:
                    falhas.append(f"{tema} {largura}px: erros de JavaScript: {erros}")
                await ctx.close()

        page = await browser.new_page(viewport={"width": 390, "height": 844})
        await page.goto(BASE + "#cardapio")
        await page.fill("#q", "camarão")
        await page.wait_for_timeout(200)
        achados = await page.evaluate(
            "[...document.querySelectorAll('#menu [data-s]')]"
            ".filter(r => !r.hidden && !r.closest('[hidden]')).length")
        if achados == 0:
            falhas.append("busca 'camarão' não encontrou itens")
        await page.fill("#q", "xyzxyz")
        await page.wait_for_timeout(200)
        if not await page.evaluate("!document.getElementById('none').hidden"):
            falhas.append("busca sem resultado não mostrou a mensagem")
        await page.fill("#q", "")
        await page.click("button[data-go='m-destilados']")
        await page.wait_for_timeout(2000)
        topo = await page.evaluate("document.getElementById('m-destilados').getBoundingClientRect().top")
        if not 0 <= topo <= 250:
            falhas.append(f"atalho 'Destilados' parou em {topo:.0f}px")
        await browser.close()

    if falhas:
        print("FALHAS:")
        for f in falhas:
            print(" -", f)
        return 1
    total = len(LARGURAS) * 2 * len(PAGINAS)
    print(f"OK: {total} combinações de tela, tema e página, além da busca e dos atalhos do cardápio.")
    return 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
