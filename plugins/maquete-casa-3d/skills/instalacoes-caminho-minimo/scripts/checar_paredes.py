"""Uso: python3 checar_paredes.py URL_DEBUG
A página de debug precisa expor window.__E={ELEC,I,WALLS,HX,HZ,YH} (inserir logo antes de window.__casa=).
Lista, por ponto, os trechos de fio/cano/cabo abaixo do forro que estão a mais de 10 cm de alguma parede,
dentro da casa ou da edícula. Valas enterradas e trechos sob o piso aparecem com y<0: em geral são aceitáveis.
Ajuste inB() para os retângulos da sua casa e da edícula."""
import asyncio,json,sys
from playwright.async_api import async_playwright
from _chrome import launch
URL=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8765/index_dbg.html'
JS="""()=>{const {ELEC,I,WALLS,HX,HZ,YH}=window.__E;const bad={};
 const inB=(x,z)=>(x>HX+.08&&x<HX+6.32&&z>HZ+.08&&z<HZ+15.02)||(x>.08&&x<9.43&&z>.2&&z<2.55);
 const dW=(x,z,y)=>{let m=9;for(const w of WALLS){if(w.d==='x'){if(x>=w.a-.05&&x<=w.b+.05&&y>=w.y0-.6&&y<=w.y0+w.H+.3)m=Math.min(m,Math.abs(z-w.c))}else if(w.d==='z'){if(z>=w.a-.05&&z<=w.b+.05&&y>=w.y0-.6&&y<=w.y0+w.H+.3)m=Math.min(m,Math.abs(x-w.c))}}return m};
 const chk=(tag,k,P)=>{for(const pl of P)for(let i=1;i<pl.length;i++){const a=pl[i-1],c=pl[i];if(Math.max(a[1],c[1])>(a[2]<3?.45:YH)+2.45)continue;
   for(const t of [0,.5,1]){const x=a[0]+(c[0]-a[0])*t,z=a[2]+(c[2]-a[2])*t,y=a[1]+(c[1]-a[1])*t;if(!inB(x,z)||y<0)continue;const d=dW(x,z,y);
    if(d>.1){const key=tag+k;(bad[key]=bad[key]||{ponto:I[k][0]+' '+I[k][6].slice(0,60),n:0,ex:[]});bad[key].n++;if(bad[key].ex.length<2)bad[key].ex.push([+x.toFixed(2),+y.toFixed(2),+z.toFixed(2),'dist '+d.toFixed(2)])}}}};
 for(const [k,P] of Object.entries(ELEC.paths||{}))chk('ele',k,P.pl||P);for(const [k,P] of Object.entries(ELEC.net||{}))chk('rede',k,P);
 for(const [k,P] of Object.entries(ELEC.agua||{}))chk('agua',k,P.pl||[]);return bad}"""
async def main():
    async with async_playwright() as p:
        b=await launch(p);pg=await b.new_page();await pg.goto(URL);await pg.wait_for_timeout(8000)
        r=await pg.evaluate(JS)
        for k,v in r.items(): print(k,json.dumps(v,ensure_ascii=False))
        print(len(r),'pontos com trecho fora da parede (paredes oblíquas d:"s" não entram na conta: confira à mão)')
        await b.close()
asyncio.run(main())
