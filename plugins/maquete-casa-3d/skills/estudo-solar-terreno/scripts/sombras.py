"""Uso: python3 sombras.py URL_SOLAR pasta  (pasta com suns.json do irradiancia.py)
A página precisa expor window.__solar(suns, passo) (ver references/metodo.md). Salva masks.json."""
import asyncio,json,sys,time
from playwright.async_api import async_playwright
from _chrome import launch
URL,D=sys.argv[1],sys.argv[2];suns=json.load(open(f'{D}/suns.json'))
async def main():
    async with async_playwright() as p:
        b=await launch(p);pg=await b.new_page();await pg.goto(URL);await pg.wait_for_timeout(6000)
        t=time.time();r=await pg.evaluate('([s,st])=>window.__solar(s,st)',[suns,.6]);print('raycast',round(time.time()-t),'s')
        json.dump(r,open(f'{D}/masks.json','w'));await b.close()
asyncio.run(main())
