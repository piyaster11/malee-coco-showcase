
import sys, subprocess
from PIL import Image
R='/workspace/malee-coco-showcase/renderer/renderer'
SK=[('coco-100-pet-bottle','#B8E986',0.3681,3.3),('coco-namhom-pet-bottle','#FFD84D',0.3725,3.3),('coco-100-330ml-carton','#7CE2E6',0.4262,2.8),('coco-100-1L-carton','#FF9F5A',0.4644,3.3),('coco-namhom-1L-carton','#D6B4FC',0.4644,3.3)]
PCY=-0.1
def layer(i,mode,S,out):
    n,bg,a,h=SK[i]
    subprocess.run([R,str(i),mode,'/tmp/l.rgba',str(S),str(a),str(h),str(PCY)],check=True)
    im=Image.frombytes('RGBA',(S,S),open('/tmp/l.rgba','rb').read())
    import numpy as np
    a=np.asarray(im).copy(); y,x=np.mgrid[0:S,0:S]/(S-1); e=np.minimum(np.minimum(x,1-x),np.minimum(y,1-y)); f=np.clip(e/0.07,0,1); f=f*f*(3-2*f)
    a[...,3]=(a[...,3]*f).astype('uint8'); im=Image.fromarray(a,'RGBA'); im.save(out); im.save(out[:-4]+'.webp',quality=90,method=4); return im
def comp(i,S,outdir,final=False):
    n,bg,a,h=SK[i]
    sh=layer(i,'shadow',S,f'{outdir}/sku{i+1}-shadow.png'); bk=layer(i,'back',S,f'{outdir}/sku{i+1}-back.png'); fr=layer(i,'front',S,f'{outdir}/sku{i+1}-front.png')
    c=Image.new('RGBA',(S,S),bg); c.alpha_composite(sh); c.alpha_composite(bk)
    p=Image.open(f'/workspace/malee-coco-showcase/assets/packs/{n}.png')
    ph=round(h/5*S); pw=round(ph*p.size[0]/p.size[1]); p=p.resize((pw,ph),Image.LANCZOS)
    cy=S/2 - PCY/5*S
    c.alpha_composite(p,(round(S/2-pw/2),round(cy-ph/2))); c.alpha_composite(fr)
    c.convert('RGB').save(f'{outdir}/sku{i+1}-preview.jpg',quality=88)
S=int(sys.argv[1]); out=sys.argv[2]; ids=[int(x) for x in sys.argv[3].split(',')]
for i in ids: comp(i,S,out)
