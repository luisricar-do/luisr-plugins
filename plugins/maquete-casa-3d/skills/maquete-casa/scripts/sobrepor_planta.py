"""Uso: python3 sobrepor_planta.py planta.png walls.json S X0 Y0 HX HZ saida.png
Pinta as paredes do modelo sobre a imagem da planta para auditar a fidelidade.
- planta.png: prancha rasterizada (pdftoppm -r 150)
- walls.json: [{"d":"x"|"z","c":centro,"a":ini,"b":fim,"t":espessura,"op":[[ini,fim,peitoril,topo,"j"|"d"]]}]
  em coordenadas do lote (metros). Exporte de WALLS no console: copy(JSON.stringify(WALLS.filter(w=>w.d!=='s')))
- S: pixels por metro; X0,Y0: pixel que corresponde ao canto da casa (HX,HZ).
Vermelho = parede, azul = janela, verde = porta. Recorta em faixas planta_0.png, planta_1.png..."""
import json,sys
from PIL import Image,ImageDraw
img,wj,S,X0,Y0,HX,HZ,out=sys.argv[1],sys.argv[2],*map(float,sys.argv[3:8]),sys.argv[8]
W=json.load(open(wj));im=Image.open(img).convert('RGB');d=ImageDraw.Draw(im,'RGBA')
P=lambda x,z:(X0+S*(x-HX),Y0+S*(z-HZ))
def rect(x1,z1,x2,z2,fill):
    a,b=P(x1,z1),P(x2,z2);d.rectangle([min(a[0],b[0]),min(a[1],b[1]),max(a[0],b[0]),max(a[1],b[1])],fill=fill)
for w in W:
    t=w.get('t',.15);ops=sorted(w.get('op',[]));cur=w['a'];segs=[]
    for o in ops:
        if o[0]>cur: segs.append((cur,o[0]))
        cur=o[1]
    if cur<w['b']: segs.append((cur,w['b']))
    for a,b in segs:
        rect(a,w['c']-t/2,b,w['c']+t/2,(255,0,0,90)) if w['d']=='x' else rect(w['c']-t/2,a,w['c']+t/2,b,(255,0,0,90))
    for o in ops:
        col=(0,120,255,160) if o[4]=='j' else (0,190,0,160)
        rect(o[0],w['c']-t/2,o[1],w['c']+t/2,col) if w['d']=='x' else rect(w['c']-t/2,o[0],w['c']+t/2,o[1],col)
im.save(out)
H=im.height;step=1250
for i,y0 in enumerate(range(0,H,step-150)): im.crop((0,y0,im.width,min(H,y0+step))).save(out.replace('.png',f'_{i}.png'))
