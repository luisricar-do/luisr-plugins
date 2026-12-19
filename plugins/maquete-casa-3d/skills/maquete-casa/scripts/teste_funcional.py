"""Uso: python3 teste_funcional.py [URL]
Clica em todas as opções de pisos, paredes e móveis e confere a seleção; testa presets,
desfazer, código de compartilhar, salvar combinação, todas as vistas e luzes.
Espera que a página exponha window.__casa = {S, goView, setLight, ...} e use os ids do modelo."""
import asyncio,json,sys
from playwright.async_api import async_playwright
from _chrome import launch
URL=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8765/index.html'
async def main():
    async with async_playwright() as p:
        b=await launch(p);pg=await b.new_page(viewport={'width':1400,'height':860});errs=[]
        pg.on('pageerror',lambda e: errs.append(str(e)))
        await pg.goto(URL);await pg.wait_for_timeout(6000);r={}
        for t in ['pisos','paredes','moveis']:
            await pg.click(f'[data-t={t}]')
            n=await pg.evaluate(f"document.querySelectorAll('#p-{t} .sw').length");bad=0
            for i in range(n):
                el=pg.locator(f'#p-{t} .sw').nth(i);k=await el.get_attribute('data-k');v=await el.get_attribute('data-v')
                await el.click()
                if await pg.evaluate(f"window.__casa.S.sel['{k}']")!=v: bad+=1
            r[t]=[n,bad]
        await pg.click('[data-t=sug]')
        pres=await pg.evaluate("[...document.querySelectorAll('[data-ap]')].map(b=>b.dataset.ap)")
        for pid in pres:
            await pg.click(f'[data-ap={pid}]');await pg.wait_for_timeout(150)
            r['preset_'+pid]=await pg.evaluate("document.querySelector('.pc.cur')?.dataset.p")==pid
        before=await pg.evaluate("JSON.stringify(window.__casa.S.sel)")
        await pg.click(f'[data-ap={pres[0]}]');await pg.click('#b-undo')
        r['desfazer']=before==await pg.evaluate("JSON.stringify(window.__casa.S.sel)")
        await pg.click('#b-salvos');code=await pg.input_value('#code')
        await pg.click('[data-t=sug]');await pg.click(f'[data-ap={pres[-1]}]');await pg.click('#b-salvos')
        await pg.fill('#code',code);await pg.click('#code-a')
        r['codigo']=before==await pg.evaluate("JSON.stringify(window.__casa.S.sel)")
        await pg.fill('#sv-n','teste');await pg.click('#sv-s')
        r['salvos']=await pg.evaluate("document.querySelectorAll('#sv-l .svi').length")
        vs=await pg.evaluate("[...document.querySelectorAll('#vw [data-v],#pop-com [data-v]')].map(b=>b.dataset.v)")
        for v in dict.fromkeys(vs): await pg.evaluate(f"window.__casa.goView('{v}',true)")
        for l in ['manha','meio','noite','tarde']: await pg.evaluate(f"window.__casa.setLight('{l}')")
        print(json.dumps(r,ensure_ascii=False),errs);await b.close()
asyncio.run(main())
