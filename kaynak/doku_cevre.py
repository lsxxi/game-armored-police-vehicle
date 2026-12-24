"""Yaprak atlasi, zemin, tel cit ve yazi dokulari + sesler."""
import os,math,random,wave
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
H=os.path.dirname(os.path.abspath(__file__)); C=H+'/../doku/'; SES=H+'/../ses/'; R=random.Random(2); rng=np.random.default_rng(2)
im=Image.new('RGBA',(1024,1024),(52,74,30,0)); d=ImageDraw.Draw(im)
for q in(0,1):   # ust yari: genis yaprak
    for i in range(150):
        r=210*math.sqrt(R.random()); t=R.uniform(0,6.28); x,y=256+q*512+r*math.cos(t),256+r*math.sin(t); a=R.uniform(0,6.28); L=R.uniform(20,34); w=L*.42; s=R.uniform(.7,1.25); c=(int((72+q*12)*s),int(100*s),int(38*s),255); u=(math.cos(a),math.sin(a)); v=(-u[1],u[0]); d.polygon([(x-u[0]*L,y-u[1]*L),(x-u[0]*L*.3+v[0]*w,y-u[1]*L*.3+v[1]*w),(x+u[0]*L*.4+v[0]*w*.8,y+u[1]*L*.4+v[1]*w*.8),(x+u[0]*L,y+u[1]*L),(x+u[0]*L*.4-v[0]*w*.8,y+u[1]*L*.4-v[1]*w*.8),(x-u[0]*L*.3-v[0]*w,y-u[1]*L*.3-v[1]*w)],fill=c); d.line((x-u[0]*L,y-u[1]*L,x+u[0]*L,y+u[1]*L),fill=(int(100*s),int(130*s),int(60*s),255),width=2)
for q in(0,1):   # alt yari: ladin dali
    ox=q*512; d.line((ox,768,ox+490,768),fill=(66,48,32,255),width=9)
    for k in range(60):
        x=ox+8+k*8; L=(1-(k/62))*190+26
        for s in(-1,1):
            ex,ey=x+L*.55,768+s*L*.95; d.line((x,768,ex,ey),fill=(50,58,34,255),width=4)
            for j in range(int(L/7)):
                t=j/(L/7); px,py=x+(ex-x)*t,768+(ey-768)*t; g=R.uniform(.7,1.2); 
                for z in(-1,1): d.line((px,py,px+R.uniform(8,16),py+z*R.uniform(8,18)),fill=(int(38*g),int(66*g),int(38*g),255),width=3)
im.save(C+'yaprak.png')
def gur(n,o): a=rng.standard_normal((n,n)); f=np.fft.fft2(a); u=np.fft.fftfreq(n); r=np.real(np.fft.ifft2(f*np.exp(-2*(math.pi*o)**2*(u[:,None]**2+u[None,:]**2)))); return r/r.std()
def rgb(a,c): return Image.fromarray(np.clip(a[...,None]*np.array(c),0,255).astype(np.uint8))
def nor(h,g): dx=(np.roll(h,-1,1)-np.roll(h,1,1))*g; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*g; n=np.dstack((-dx,dy,np.ones_like(h))); n/=np.linalg.norm(n,axis=2,keepdims=True); return Image.fromarray(((n*.5+.5)*255).astype(np.uint8))
n=1024; t=gur(n,1.6); a=.62+.10*t+.018*gur(n,60)+.05*gur(n,.7); rgb(a,(150,150,148)).save(C+'asfalt.jpg',quality=88); nor(t*.6+gur(n,.8)*.3,.7).save(C+'asfalt_n.jpg',quality=90)
c=np.clip(.84+.014*gur(n,50)+.018*gur(n,3)+.02*gur(n,.8),0,1); c-=np.clip(gur(n,.9)-2.7,0,1)*.4; rgb(c,(176,174,168)).save(C+'beton.jpg',quality=86)
g=.6+.14*gur(n,1.2)+.10*gur(n,9)+.10*gur(n,70); gg=np.dstack((g*112+gur(n,40)*8,g*122,g*62)); Image.fromarray(np.clip(gg,0,255).astype(np.uint8)).save(C+'cim.jpg',quality=84)
k=256; im=Image.new('RGBA',(k*2,k*2),(150,154,158,0)); d=ImageDraw.Draw(im)
for i in range(-8,17):
    for s in(-1,1): d.line((i*64,0,i*64+s*512,512),fill=(158,162,166,255),width=9)
im.resize((k,k),Image.LANCZOS).save(C+'tel.png')
im=Image.new('RGB',(1024,128),(16,70,130)); d=ImageDraw.Draw(im); d.text((512,64),'JANDARMA KOMUTANLIĞI',font=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',72),fill=(240,243,246),anchor='mm'); im.save(C+'tabela.png')
# ---- sesler
F=22050
def yaz(ad,x): x=np.clip(x/np.max(np.abs(x))*.85,-1,1); w=wave.open(SES+ad+'.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(F); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
def filt(x,a,b): f=np.fft.rfft(x); u=np.fft.rfftfreq(len(x),1/F); return np.fft.irfft(f*np.exp(-(u/b)**4)*(1-np.exp(-(u/max(a,1))**4)),len(x))
T=2.0; t=np.arange(int(F*T))/F; f0=12.  # dizel rolanti: 6 silindir vurus dongusu, tam periyotlu
x=np.zeros_like(t)
for cyl in range(6):
    amp=[1,.86,.95,.9,1.02,.88][cyl]; ph=(t*f0+cyl/6)%1; x+=amp*np.exp(-ph*13)*(np.sin(2*math.pi*72*ph/f0)+.6*np.sin(2*math.pi*131*ph/f0)+.25*np.sin(2*math.pi*410*ph/f0))
x+=filt(rng.standard_normal(len(t)),250,2600)*.16*(1+.7*np.sin(2*math.pi*f0*6*t)); yaz('motor',filt(x,30,3200))
yaz('yol',filt(rng.standard_normal(F*2),60,700)); h=np.arange(int(F*1.0))/F; yaz('korna',sum(np.sign(np.sin(2*math.pi*f*h))*.3+np.sin(2*math.pi*f*h) for f in(370.,440.)))
def sir(T,fn): t=np.arange(int(F*T))/F; f=fn(t/T); p=np.cumsum(f)/F; p*=round(p[-1])/p[-1]; return np.sin(2*math.pi*p)+.35*np.sin(4*math.pi*p)+.18*np.sin(6*math.pi*p)
yaz('siren_wail',sir(4.8,lambda u:620+780*np.sin(math.pi*u)**.8)); yaz('siren_yelp',sir(.36*4,lambda u:650+800*(.5-.5*np.cos(2*math.pi*4*u))))
def tik(T,f,d,s=.4): t=np.arange(int(F*T))/F; return np.exp(-t*d)*(np.sin(2*math.pi*f*t)+s*rng.standard_normal(len(t)))
yaz('tik',tik(.05,1900,130)); yaz('kapi',np.concatenate((tik(.10,240,38,.5)*.4,filt(tik(.45,74,13,.5),30,900)))); q=np.arange(int(F*.8))/F; yaz('silecek',filt(rng.standard_normal(len(q)),300,1800)*np.sin(math.pi*q/.8)**2); q=np.arange(int(F*1.0))/F; yaz('geri',np.sin(2*math.pi*1150*q)*(q<.45))
