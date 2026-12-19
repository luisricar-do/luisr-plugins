"""Uso: python3 irradiancia.py LAT LON ALT "GHI_mensal_12_valores_kWh_m2_dia" [pasta]
Gera irr.pkl (irradiância de meia em meia hora no ano), sel.pkl e suns.json (amostras de sol
a cada 4 dias, para o raycast de sombra). Sem GHI medido, use "auto" para ficar no céu limpo
(Ineichen), que superestima. Para o Brasil, pegue a média mensal do Atlas Solarimétrico/CRESESB.
pip install pvlib pandas numpy"""
import sys,json,os
import pvlib,pandas as pd,numpy as np
lat,lon,alt=map(float,sys.argv[1:4]);g=sys.argv[4];out=sys.argv[5] if len(sys.argv)>5 else '.'
os.makedirs(out,exist_ok=True)
loc=pvlib.location.Location(lat,lon,'America/Sao_Paulo',alt)
t=pd.date_range('2026-01-01 00:30','2026-12-31 23:30',freq='30min',tz='America/Sao_Paulo')
sp=loc.get_solarposition(t);cs=loc.get_clearsky(t,model='ineichen');ghi=cs.ghi.values
if g!='auto':
    tgt=np.array([float(v) for v in g.replace(';',',').split(',')]);assert len(tgt)==12
    csd=cs.ghi.groupby(t.month).sum()*0.5/1000/cs.ghi.groupby(t.month).apply(lambda s:len(s)/48)
    ghi=ghi*(tgt/csd.values)[t.month.values-1]
er=pvlib.irradiance.erbs(ghi,sp.zenith.values,t.dayofyear.values)
df=pd.DataFrame({'ghi':ghi,'dni':er['dni'],'dhi':er['dhi'],'zen':sp.apparent_zenith.values,'az':sp.azimuth.values,
                 'el':sp.apparent_elevation.values,'ext':pvlib.irradiance.get_extra_radiation(t).values},index=t)
df.to_pickle(f'{out}/irr.pkl');sel=df[(df.el>1)&((df.index.dayofyear-1)%4==0)];sel.to_pickle(f'{out}/sel.pkl')
json.dump([[round(a,2),round(e,2)] for a,e in zip(sel.az,sel.el)],open(f'{out}/suns.json','w'))
print('GHI anual kWh/m²',round(ghi.sum()*.5/1000),'· amostras de sol',len(sel))
