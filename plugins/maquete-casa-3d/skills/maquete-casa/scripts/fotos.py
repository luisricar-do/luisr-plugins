"""Uso: python3 fotos.py URL pasta_saida "nome=js" ["nome2=js2" ...] [--mobile]
O js roda com c = window.__casa. Exemplos:
  "geral=c.goView('geral',true)"   "noite=c.setLight('noite');c.goView('geral',true)"
  "inst=document.querySelector('#t-inst').click();c.goView('planta',true)"
  "perto=c.cam([3.6,1.8,13.5],[2.6,1.4,12.6])"   (coordenadas do lote: câmera, alvo)
Gera nome.png para cada vista e folha.png com todas lado a lado."""
import asyncio,sys,os
from playwright.async_api import async_playwright
from _chrome import launch
args=[a for a in sys.argv[1:] if a!='--mobile'];mob='--mobile' in sys.argv
URL,OUT,views=args[0],args[1],[a.split('=',1) for a in args[2:]]
os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        b=await launch(p)
        ctx=await b.new_context(viewport={'width':390,'height':844} if mob else {'width':1200,'height':800},is_mobile=mob,has_touch=mob)
        pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e: errs.append(str(e)))
        await pg.goto(URL);await pg.wait_for_timeout(6000)
        for n,js in views:
            await pg.evaluate("const c=window.__casa;"+js);await pg.wait_for_timeout(1400)
            await pg.screenshot(path=f'{OUT}/{n}.png')
        print(errs);await b.close()
    try:
        from PIL import Image
        ims=[Image.open(f'{OUT}/{n}.png') for n,_ in views];w,h=ims[0].width//2,ims[0].height//2
        s=Image.new('RGB',(w*len(ims),h))
        for i,a in enumerate(ims): s.paste(a.resize((w,h)),(i*w,0))
        s.save(f'{OUT}/folha.png')
    except ImportError: pass
asyncio.run(main())
