# Método do estudo solar

## Raycast de sombra na página (`window.__solar`)
Incluir na cópia de teste da maquete (não no arquivo publicado). Ele usa os grupos da cena e as funções do telhado.

```js
window.__solar=(suns,step)=>{// suns: [[azimute, elevação] em graus]
 root.updateMatrixWorld(true);const occ=[];const bb=new THREE.Box3();
 for(const g of [roofG,wallG,strG,furn])g.traverse(o=>{if(o.isMesh){bb.setFromObject(o);if(bb.max.y>2.9)occ.push(o)}}); // só o que é alto faz sombra no telhado
 const s=.3,nL=new THREE.Vector3(-s,1,0).normalize(),nR=new THREE.Vector3(s,1,0).normalize();
 const SURF=[ // [nome, normal, x0, x1, z0, z1, altura(x,z)] — uma entrada por água
  ['casa_ENE',nL,RF.xe1,RF.r2,RF.zs,RF.zfL,(x,z)=>yL(x)],
  ['casa_OSO',nR,RF.rw,RF.xe2,RF.zs,RF.zfR,(x,z)=>yR(x)]];
 const N=NORTH0,E=new THREE.Vector2(-N.y,N.x); // NORTH0: vetor (x,z) do norte no lote
 const dirs=suns.map(([az,el])=>{const a=az*Math.PI/180,e=el*Math.PI/180,h=Math.cos(e);
   return new THREE.Vector3(h*(Math.sin(a)*E.x+Math.cos(a)*N.x),Math.sin(e),h*(Math.sin(a)*E.y+Math.cos(a)*N.y))});
 const rc=new THREE.Raycaster(),out={};
 for(const [id,n,x0,x1,z0,z1,yf] of SURF){const pts=[],masks=[];
  for(let x=x0+step/2;x<x1;x+=step)for(let z=z0+step/2;z<z1;z+=step)pts.push([x,yf(x,z),z]);
  for(const p of pts){let m='';const o=new THREE.Vector3(p[0],p[1]+.035,p[2]).addScaledVector(n,.06);root.localToWorld(o);
   for(const d of dirs){if(d.dot(n)<=0){m+='0';continue}rc.set(o,d);rc.far=60;m+=rc.intersectObjects(occ,false).length?'1':'0'}
   masks.push(m)}
  out[id]={n:[n.x,n.y,n.z],pts,masks}}
 return {north:[N.x,N.y],east:[E.x,E.y],surf:out}};
```

## Modelo de irradiância
- Posição do sol: pvlib `get_solarposition`. Céu limpo: Ineichen, escalado mês a mês para o GHI médio real da região.
- Separação direta e difusa: Erbs. No plano inclinado: Hay–Davies (isotrópica e circunsolar), mais o albedo de 0,2.
- Na sombra, perder só a direta e a circunsolar, mantendo a difusa isotrópica.
- Amostragem: dias 1, 5, 9…, a cada 30 min, com o sol acima de 1°. Cada amostra pesa 0,5 h × 4 dias.

## Desenho na maquete
- `SUNMAP`: array plano [x, y, z, kWh, normal]. Um InstancedMesh de quadrados de 0,56 m sobre o telhado, com a cor interpolada roxo #5a3d8a → vermelho #e0573a → amarelo #ffd84d.
- Arcos: tubos pelas posições do sol de hora em hora em três declinações (+23,44°, 0°, −23,44°), com uma esfera maior ao meio-dia e rótulos ("21 jun · inverno").
- Ao ligar o modo Sol: desligar Instalações, ir para uma vista alta do lado do sol da manhã e mostrar a legenda.
