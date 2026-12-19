"""Uso: python3 checar_erros.py [URL]   (padrão http://localhost:8765/index.html)
Abre a maquete, espera montar e imprime a lista de erros de página. Precisa sair []."""
import asyncio,sys
from playwright.async_api import async_playwright
from _chrome import launch
URL=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8765/index.html'
async def main():
    async with async_playwright() as p:
        b=await launch(p);pg=await b.new_page();errs=[]
        pg.on('pageerror',lambda e: errs.append(str(e)+' '+str(e.stack)[:300]))
        await pg.goto(URL);await pg.wait_for_timeout(6000)
        print(errs);await b.close()
asyncio.run(main())
