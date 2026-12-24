# Turns the renders into what the page loads: a stalk-tip atlas, depth maps and places to grow.
import numpy as np, json, sys
from PIL import Image
src,dst=sys.argv[1],sys.argv[2]
B=[0,.018,.04,.08,.14,.24]; T=160; P=1600/.95
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
srgb=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.clip(c,1e-9,None)**(1/2.4)-.055)
atlas=np.zeros((3*T,len(B)*T,4))
for k in range(3):
    im=np.asarray(Image.open(f'{src}/st{k}.png').convert('RGBA'))/255.
    pad=700; a=np.zeros((1600+2*pad,256+2*pad,4)); a[pad:pad+1600,pad:pad+256]=im
    L=.55+.12*k; yb=int(pad+1600-L*P); a[yb+3:]=0          # tip only
    pm=np.dstack([lin(a[...,:3])*a[...,3:],a[...,3]])
    cx=pad+128+.015*P; cy=yb-.043*P
    for j,b in enumerate(B):
        h=(.056+b/2)*P; x0,y0=int(cx-h),int(cy-h); n=int(2*h); t=pm[y0:y0+n,x0:x0+n]
        if b:
            r=b*P/2; yy,xx=np.mgrid[:n,:n]-n/2+.5; d=np.clip(r-np.hypot(xx,yy)+.5,0,1); d/=d.sum()
            F=np.fft.fft2(np.fft.ifftshift(d)); t=np.dstack([np.fft.ifft2(np.fft.fft2(t[...,c])*F).real for c in range(4)])
        t=np.dstack([np.asarray(Image.fromarray(t[...,c].astype('float32')).resize((T,T),Image.BOX if n>T else Image.BILINEAR)) for c in range(4)])
        al=np.clip(t[...,3:],0,1); atlas[k*T:(k+1)*T,j*T:(j+1)*T]=np.dstack([srgb(np.clip(t[...,:3]/np.maximum(al,1e-4),0,1)),al])
# lift the tips to the light that bounces up from the moss, and make the size a power of two for smooth scaling
far=np.repeat([1,1,1.05,1.2,1.35,1.5],T)[None,:,None]
al=np.clip(atlas[...,3:]*far,0,1); pre=np.dstack([np.clip(atlas[...,:3]*1.12,0,1)*al,al])
pre=np.dstack([np.asarray(Image.fromarray(pre[...,c].astype('float32')).resize((1024,512),Image.BICUBIC)) for c in range(4)]).clip(0,1)
atlas=np.dstack([pre[...,:3]/np.maximum(pre[...,3:],1/255),pre[...,3]])
Image.fromarray((np.clip(atlas,0,1)*255+.5).astype('uint8')).save(f'{dst}/tips.png',optimize=True)
scene={}
for n,key in (('dw','wide'),('dt','tall')):
    D=np.load(f'{src}/{n}.npy'); e=np.where(D>0,765/np.maximum(D,3),0); g=Image.fromarray(e.astype('uint8'))
    # red: exact distance. green: distance spread and softened, so the wind has no seams at cushion edges
    f=np.where(D>0,1.,0)
    def blur(a,r):
        q=int(3*r); k=np.exp(-.5*(np.arange(-q,q+1)/r)**2); k/=k.sum(); a=np.pad(a,q,'edge')
        a=np.apply_along_axis(np.convolve,0,a,k,'valid'); return np.apply_along_axis(np.convolve,1,a,k,'valid')
    im8=lambda a:Image.fromarray(np.clip(a,0,255).astype('uint8'))
    Image.merge('RGB',(g,im8(blur(e,13)/np.maximum(blur(f,13),1e-3)),im8(blur(f,2)*255))).save(f'{dst}/depth-{key}.png',optimize=True)
    j=json.load(open(f'{src}/{n}.json')); H,W=D.shape; keep=[]
    for u,v,d in j['pts']:   # drop spots hidden behind a nearer cushion
        x,y=min(W-1,max(0,int(u*W))),min(H-1,max(0,int(v*H)))
        if v<1 and D[y,x]>0 and D[y,x]<d-1.6: continue
        keep.append((u,v,d))
    near=[p for p in keep if p[2]<6.7]; back=[p for p in keep if p[2]>8.7]; far=[p for p in keep if 6.7<=p[2]<=8.7]
    print(key,len(near),len(far),len(back)); scene[key]=dict(f=round(j['fpxW'],4),z=round(j['foc'],3),a=round(j['ap'],4),p=[x for p in near[:110]+far[:80]+back[:110] for x in p])
open(f'{dst}/scene.js','w').write('// Made by art/pack.py: camera values and places where stalks can grow (x, y, distance).\nwindow.SCENE='+json.dumps(scene,separators=(',',':'))+';\n')

for key,c in (('wide','W'),('tall','T')):
    m=np.asarray(Image.open(f'{src}/data{c}.png').convert('RGB')).astype(float); on=m.sum(2)>0
    a=m[...,1]/255*6*np.pi      # each shoot's rhythm, stored as a direction so that it averages out where the lens blurs it
    m=np.dstack([blur(m[...,0],1.1),blur(np.where(on,np.sin(a),0),1.1)*127+128,blur(np.where(on,np.cos(a),0),1.1)*127+128]).clip(0,255);  Image.fromarray(m.astype('uint8')).save(f'{dst}/move-{key}.webp',quality=80,method=6)
    l=[Image.open(f'{src}/l{c}{k}.png').convert('RGB') for k in range(4)]; w,h=l[0].size; o=Image.new('RGB',(2*w,2*h))
    for k in range(4): o.paste(l[k],(k%2*w,k//2*h))
    o.save(f'{dst}/lamps-{key}.webp',quality=80,method=6)
    Image.open(f'{src}/P{c}.png').convert('RGB').save(f'{dst}/moss-{key}-bare.webp',quality=86,method=6)
