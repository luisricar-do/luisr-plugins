"""Uso: python3 analisar.py pasta
Com irr.pkl, sel.pkl e masks.json, calcula para cada água do telhado: azimute, energia anual por m²
sem sombra, média com sombra, % perdida para sombra e energia no inverno (mai–ago).
Grava map.json (valor por ponto) para pintar o telhado na maquete (SUNMAP)."""
import json,sys,numpy as np,pandas as pd,pvlib
D=sys.argv[1];r=json.load(open(f'{D}/masks.json'));sel=pd.read_pickle(f'{D}/sel.pkl')
N=np.array(r['north']);E=np.array(r['east']);W=0.5*4/1000;res={}
for k,s in r['surf'].items():
    n=np.array(s['n']);h=np.array([n[0],n[2]]);az=np.degrees(np.arctan2(h@E,h@N))%360;tilt=np.degrees(np.arccos(n[1]))
    aoi=pvlib.irradiance.aoi(tilt,az,sel.zen,sel.az).values;beam=np.maximum(0,np.cos(np.radians(aoi)))*sel.dni.values
    hd=pvlib.irradiance.haydavies(tilt,az,sel.dhi,sel.dni,sel.ext,sel.zen,sel.az,return_components=True)
    iso=hd['poa_isotropic'].values;circ=hd['poa_circumsolar'].fillna(0).values;gr=sel.ghi.values*.2*(1-np.cos(np.radians(tilt)))/2
    M=np.array([[c=='1' for c in m] for m in s['masks']],dtype=bool);free=(beam+circ+iso+gr).sum()*W
    pts=np.array([((beam+circ)*(~M[i])+iso+gr).sum()*W for i in range(len(s['pts']))])
    win=np.isin(sel.index.month.values,[5,6,7,8]);fw=((beam+circ+iso+gr)*win).sum()*W
    res[k]=dict(azimute=round(az),inclinacao=round(tilt),livre=round(free),media=round(pts.mean()),sombra_pct=round(100*(1-pts.mean()/free),1),inverno=round(fw))
    s['val']=pts.round(0).tolist()
print('horizontal',round((sel.ghi.values).sum()*W),'kWh/m²/ano')
for k,v in sorted(res.items(),key=lambda kv:-kv[1]['media']):print(k,v)
json.dump({k:{'pts':s['pts'],'val':s['val']} for k,s in r['surf'].items()},open(f'{D}/map.json','w'))
