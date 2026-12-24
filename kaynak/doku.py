"""Dokular: serit/yazi boyama, amblem, yuzey normalleri, gosterge ve ekran resimleri."""
import os, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
H=os.path.dirname(os.path.abspath(__file__)); C=H+'/../doku/'; os.makedirs(C,exist_ok=True)
MAVI=(27,112,170); KIRMIZI=(176,22,30); BEYAZ=(226,230,235); ALTIN=(222,178,92)
F=lambda n,b: ImageFont.truetype('C:/Windows/Fonts/'+n,int(b))
random.seed(3); rng=np.random.default_rng(3)
def amblem(b):
    """jandarma amblemi: ay halkasi, yildiz, alev puskulu; seffaf RGBA, b=yukseklik"""
    k=3; h=b*k; w=int(h*.62); im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); cx=w/2; R=h*.265; cy=h-R-2*k
    m=Image.new('L',(w,h),0); e=ImageDraw.Draw(m); e.ellipse((cx-R,cy-R,cx+R,cy+R),fill=255); r=R*.745; e.ellipse((cx-r,cy-R*.90,cx+r,cy-R*.90+2*r),fill=0); ImageDraw.Draw(im).ellipse((cx-R*.98,cy-R*.98,cx+R*.98,cy+R*.98),fill=(*MAVI,255))
    g=np.zeros((h,w,4),np.uint8); yy=np.linspace(0,1,h)[:,None]; base=np.array(ALTIN)[None,None,:]*(1.08-.22*yy[...,None]); g[...,:3]=np.clip(base,0,255); g[...,3]=np.array(m); im.alpha_composite(Image.fromarray(g))
    d=ImageDraw.Draw(im); koyu=(150,108,38,255)
    d.ellipse((cx-R,cy-R,cx+R,cy+R),outline=koyu,width=k*2)
    for i in range(9): t=math.radians(40+i*12.5); x,y=cx+R*.88*math.cos(t),cy+R*.88*math.sin(t); q=R*.045; d.ellipse((x-q,y-q,x+q,y+q),fill=koyu)
    # kirmizi ucgen, puskul
    yk=cy-R*.86; d.polygon([(cx-R*.30,yk-R*.02),(cx+R*.30,yk-R*.02),(cx,yk+R*.62)],fill=(200,30,36,255))
    top=h*.012; n=7
    for i in range(n):
        u0=(i-n/2)/n*2; u1=(i+1-n/2)/n*2; um=(u0+u1)/2; ust=lambda u:(cx+u*w*.30,top+abs(u)*h*.022); alt_=lambda u:(cx+u*w*.075,yk-R*.12)
        c=ALTIN if i%2 else (240,202,120); d.polygon([ust(u0),(ust(um)[0],ust(um)[1]-h*.01),ust(u1),alt_(u1),alt_(u0)],fill=(*c,255)); d.line([ust(u0),alt_(u0)],fill=koyu,width=k)
    for rr,c in((R*.36,koyu),(R*.32,(246,208,120,255))):
        p=[]
        for i in range(10): t=-math.pi/2+i*math.pi/5; q=rr if i%2==0 else rr*.42; p.append((cx+q*math.cos(t),yk+R*.02+q*math.sin(t)))
        d.polygon(p,fill=c)
    return im.resize((w//k,h//k),Image.LANCZOS)
def yapistir(im,am,cx,alty): im.paste(am,(int(cx-am.width/2),int(alty-am.height)),am)
def yan(s):
    """yan panel boyasi; sag taraf ters bakista, yazi duz"""
    k=3.4711; SS=2; w,h=4096,1180; im=Image.new('RGB',(w*1,h*1),MAVI); im=im.resize((w,h)); d=ImageDraw.Draw(im); X=lambda p:(p-80)*k; Yy=lambda p:(p-180)*k
    if s>0: X=lambda p:w-(p-80)*k
    def pol(l,c): d.polygon([(X(a),Yy(b)) for a,b in l],fill=c)
    # kucuk capraz seritler, on
    for (b0,b1,t0,t1,yb,yt),c in zip([(250,266,260,277.5,394,371),(277.5,294,290,306,392.5,368.5),(306,322.5,318,334.5,391,366),(334.5,351,347.5,364,389,363.5),(363,379.5,376.5,393.5,387.5,361),(392,408.5,406,424,386,358.5)],[KIRMIZI,BEYAZ]*3): pol([(b0,yb),(b1,yb),(t1,yt),(t0,yt)],c)
    pol([(403,389.5),(1174,386),(1174,414.5),(422,417.5)],KIRMIZI); pol([(425.5,423),(1174,419.5),(1174,431.5),(433,435)],BEYAZ); pol([(438,441.5),(1174,437),(1174,444),(442,447.5)],KIRMIZI)
    pol([(926,386.8),(1010,380.5),(1062,380.5),(1062,389),(926,391)],KIRMIZI); pol([(1040,350),(1162,350),(1173,382),(1052,383)],MAVI)
    for i in range(6): a=1026.5+i*22; pol([(a,350),(a+15.5,350),(a+30,382 if i<5 else 378),(a+16,382.5)],[BEYAZ,KIRMIZI][i%2])
    pol([(1119,372),(1163,372),(1163,414),(1119,414)],MAVI)
    f=F('arialbd.ttf',28.6*k); t='JANDARMA'; ww=d.textlength(t,font=f); hedef=148*k; tk=Image.new('L',(int(ww)+20,int(30*k)),0); ImageDraw.Draw(tk).text((10,15*k),t,font=f,fill=255,anchor='lm'); tk=tk.resize((int(hedef),tk.height)); im.paste(BEYAZ,(int(X(820)-hedef/2),int(Yy(400.8)-tk.height/2)),tk)
    am=amblem(int(89*k)); yapistir(im,am,X(590),Yy(452.5)); return im
def kaput():
    w,h=2048,1240; im=Image.new('RGB',(w,h),MAVI); d=ImageDraw.Draw(im); kx=w/2.6; ky=h/315
    P=lambda tx,ty:((1.3+ty)*kx,(445-(437-(tx-935)*1.347))*ky)  # ty: onden bakista +sag
    for s in(-1,1):
        q=lambda l,c: d.polygon([P(a,s*b) for a,b in l],fill=c)
        q([(935,.755),(935,.655),(1150,.40),(1150,.51)],KIRMIZI); q([(935,.625),(935,.545),(1150,.285),(1150,.365)],BEYAZ)
        q([(1092,.355),(1092,.27),(1150,.195),(1150,.28)],KIRMIZI) ; q([(1086,.25),(1086,.17),(1150,.085),(1150,.165)],BEYAZ)
        for i,c in enumerate((KIRMIZI,BEYAZ,KIRMIZI)): a=1048+i*20; q([(a,.80),(a+13,.80),(a+30,.70),(a+17,.70)],c)
    d.rectangle((0,0,1,1),fill=MAVI)
    f=F('arialbd.ttf',150); t='JANDARMA'; tk=Image.new('L',(int(d.textlength(t,font=f))+20,150),0); ImageDraw.Draw(tk).text((10,75),t,font=f,fill=255,anchor='lm'); tk=tk.resize((int(.72*kx),int(36*ky))); cx,cy=P(1092,0); im.paste(BEYAZ,(int(cx-tk.width/2),int((445-272)*ky-tk.height/2)),tk); return im
def arka():
    k=2048/2.6; w,h=2048,1300; im=Image.new('RGB',(w,h),MAVI); d=ImageDraw.Draw(im); X=lambda p:((p-672)*.00439+1.3)*k; Yy=lambda p:(2.55-(2.51-(p-150)*.00454))*k*1300/1300*(1300/(1.65*k))
    for i in range(6): a=679+i*20.4; c=[BEYAZ,KIRMIZI][i%2]; d.polygon([(X(a),Yy(482)),(X(a+12.5),Yy(482)),(X(a+27),Yy(420)),(X(a+14.5),Yy(420))],fill=c); m=1344+1; d.polygon([(X(m-a),Yy(482)),(X(m-a-12.5),Yy(482)),(X(m-a-27),Yy(420)),(X(m-a-14.5),Yy(420))],fill=c)
    f=F('arialbd.ttf',22.5*k*.0045); t='JANDARMA'; tk=Image.new('L',(int(d.textlength(t,font=f))+10,100),0); ImageDraw.Draw(tk).text((5,50),t,font=f,fill=255,anchor='lm'); tk=tk.resize((int(125*.00439*k),100)); im.paste(BEYAZ,(int(X(746.5)-tk.width/2),int(Yy(400)-50)),tk)
    am=amblem(int(Yy(382)-Yy(310))); yapistir(im,am,X(776),Yy(382)); return im
yan(-1).save(C+'boya_sol.png'); yan(1).save(C+'boya_sag.png'); kaput().save(C+'boya_kaput.png'); arka().save(C+'boya_arka.png')
# ---------- yuzey dokulari (tekrarli)
def gur(n,o,s=0):
    """tekrarli yumusak gurultu, o: piksel yaricap"""
    a=rng.standard_normal((n,n)); f=np.fft.fft2(a); u=np.fft.fftfreq(n); g=np.exp(-2*(math.pi*o)**2*(u[:,None]**2+u[None,:]**2)); r=np.real(np.fft.ifft2(f*g)); return r/r.std()
def normal(h,g):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*g; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*g; n=np.dstack((-dx,dy,np.ones_like(h))); n/=np.linalg.norm(n,axis=2,keepdims=True); return Image.fromarray(((n*.5+.5)*255).astype(np.uint8))
def gri(a): return Image.fromarray(np.clip(a*255,0,255).astype(np.uint8))
n=512
normal(gur(n,5)*.5+gur(n,1.2)*.25,.18).save(C+'boya_n.png')
normal(gur(n,2.2),.30).save(C+'toz_n.png'); gri(.80+.03*gur(n,2)+.06*gur(n,22)).save(C+'toz_r.png')
def deri():
    m=128; p=rng.random((900,2))*n; yy,xx=np.mgrid[0:n,0:n]; b=np.full((n,n),1e9); b2=b.copy()
    for x,y in p:
        dx=np.abs(xx-x);dy=np.abs(yy-y); D=np.minimum(dx,n-dx)**2+np.minimum(dy,n-dy)**2; b2=np.minimum(b2,np.maximum(D,b)); b=np.minimum(b,D)
    return np.clip((np.sqrt(b2)-np.sqrt(b))/5,0,1)
dr=deri(); normal(dr*1.2+gur(n,1)*.05,.9).save(C+'deri_n.png')
yy,xx=np.mgrid[0:n,0:n]; t=32
ku=np.where(((xx//16)+(yy//16))%2==0,np.abs(np.sin(xx*math.pi/16)),np.abs(np.sin(yy*math.pi/16))); normal(ku*1.6+gur(n,1)*.1,1.0).save(C+'kumas_n.png'); gri(.52+.36*ku+.05*gur(n,1)).save(C+'kumas_a.png')
ba=np.zeros((n,n))
for i in range(8):
    for j in range(8):
        cx=(i+.5)*64;cy=(j+.5)*64; a=math.pi/4*(1 if (i+j)%2 else -1); dx=(xx-cx+n/2)%n-n/2; dy=(yy-cy+n/2)%n-n/2; u=dx*math.cos(a)+dy*math.sin(a); v=-dx*math.sin(a)+dy*math.cos(a); ba=np.maximum(ba,np.clip(1.3-np.sqrt((u/26)**2+(v/7.5)**2),0,.35)*3)
normal(ba*3+gur(n,1.5)*.12,1.1).save(C+'baklava_n.png'); gri(.75-.35*ba).save(C+'baklava_r.png')
kr=np.clip(.5+.10*gur(n,40)+.05*gur(n,12)+.03*gur(n,3),0,1); gri(kr).save(C+'kir.png')
rd=np.abs(np.sin(yy*math.pi/8))*.6+np.abs(np.sin(xx*math.pi/32))*.4; normal(rd*2,1).save(C+'radyator_n.png')
fc=np.abs(np.sin(xx*math.pi/64))**.5*.7+np.abs(np.sin(yy*math.pi/128))**.5*.3; normal(fc*5,1.0).save(C+'far_n.png')
print(sum(os.path.getsize(C+f) for f in os.listdir(C))//1024,'KB')

# ---------- ic mekan ekranlari
def yaz(d,x,y,t,b,c=(230,235,240),f='arialbd.ttf',a='mm'): d.text((x,y),t,font=F(f,b),fill=c,anchor=a)
def gosterge():
    k=2; w,h=1024*k,448*k; im=Image.new('RGB',(w,h),(7,8,10)); d=ImageDraw.Draw(im)
    def kad(cx,cy,r,mx,ad,bir,adim,alt,kir):
        d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(12,13,16),outline=(120,126,134),width=5*k); d.ellipse((cx-r*.93,cy-r*.93,cx+r*.93,cy+r*.93),outline=(40,44,50),width=2*k)
        N=mx//adim
        for i in range(N*alt+1):
            t=math.radians(135+270*i/(N*alt)); b=i%alt==0; r0=r*(.74 if b else .82); c=(230,50,40) if i/(N*alt)>=kir else (235,238,242); d.line((cx+r0*math.cos(t),cy+r0*math.sin(t),cx+r*.9*math.cos(t),cy+r*.9*math.sin(t)),fill=c,width=(4 if b else 2)*k)
            if b: yaz(d,cx+r*.60*math.cos(t),cy+r*.60*math.sin(t),str(i//alt*adim),r*.135,c)
        yaz(d,cx,cy-r*.28,ad,r*.095,(170,176,184)); yaz(d,cx,cy+r*.62,bir,r*.10,(170,176,184))
    kad(178*k,250*k,160*k,30,'x100','dev/dk',5,5,.8); kad(846*k,250*k,160*k,140,'','km/h',20,4,2)
    for i,(t) in enumerate(('H','F','P','V')):
        cx,cy,r=(368+i*96)*k,78*k,38*k; d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(12,13,16),outline=(110,116,124),width=3*k)
        for j in range(7): a=math.radians(180+30*j); d.line((cx+r*.62*math.cos(a),cy+r*.62*math.sin(a),cx+r*.86*math.cos(a),cy+r*.86*math.sin(a)),fill=(225,60,45) if j==6 else (230,232,236),width=2*k)
        a=math.radians(180+[95,120,80,105][i]); d.line((cx,cy,cx+r*.72*math.cos(a),cy+r*.72*math.sin(a)),fill=(255,96,30),width=3*k); yaz(d,cx,cy+r*.52,t,r*.42,(180,186,192))
    d.rounded_rectangle((362*k,140*k,662*k,400*k),14*k,fill=(6,26,34),outline=(70,78,86),width=4*k); yaz(d,512*k,172*k,'JANDARMA',26*k,(120,220,235)); d.line((380*k,196*k,644*k,196*k),fill=(40,110,124),width=2*k)
    for j,(a,b) in enumerate((('MOTOR','88 C'),('YAKIT','%74'),('LASTİK','4.5 bar'),('ÇEKİŞ','4x4'))): yaz(d,384*k,(222+j*44)*k,a,20*k,(120,170,180),a='lm'); yaz(d,642*k,(222+j*44)*k,b,24*k,(215,245,250),a='rm')
    return im.resize((1024,448),Image.LANCZOS)
gosterge().save(C+'ekran_gosterge.png')
def tablet():
    w,h=1024,640; im=Image.new('RGB',(w,h),(225,228,222)); d=ImageDraw.Draw(im)
    R=random.Random(5)
    for i in range(70): x,y=R.randrange(-40,700),R.randrange(0,640); d.rectangle((x,y,x+R.randrange(30,90),y+R.randrange(20,70)),fill=R.choice([(214,218,210),(204,214,196),(218,214,206)]))
    d.line([(330,-10),(350,120),(300,250),(360,380),(330,500),(380,660)],fill=(132,176,206),width=70,joint='curve')
    for l,ww in(([(-10,150),(260,190),(700,110)],14),([(-10,430),(300,400),(700,480)],14),([(130,-10),(170,320),(110,660)],12),([(560,-10),(520,300),(600,660)],12),([(-10,300),(700,280)],8),([(420,-10),(450,660)],8),([(-10,560),(700,590)],8)): d.line(l,fill=(170,172,170),width=ww+4,joint='curve'); d.line(l,fill=(250,250,248),width=ww,joint='curve')
    d.line([(170,320),(155,410),(300,400),(450,425),(535,440)],fill=(30,110,220),width=9,joint='curve'); d.ellipse((520,425,550,455),fill=(210,40,40)); d.polygon([(170,300),(184,334),(170,326),(156,334)],fill=(20,80,190))
    d.rectangle((700,0,w,h),fill=(18,24,32)); d.rectangle((0,0,w,44),fill=(12,16,22)); yaz(d,16,22,'JANDARMA DEVRİYE SİSTEMİ',20,a='lm'); yaz(d,1008,22,'22:36   4G   %86',18,a='rm'); yaz(d,862,96,'08:14:01',54,(120,220,240)); d.line((720,136,1004,136),fill=(60,70,84),width=2)
    for i in range(3):
        for j in range(3):
            x,y=770+j*92,220+i*92
            if i==0: d.rounded_rectangle((x-36,y-36,x+36,y+36),10,fill=[(30,90,160),(150,40,40),(40,110,70)][j]); yaz(d,x,y,['EKİP','ACİL','TELSİZ'][j],17)
            else: p=[(x+(26 if q%2==0 else 11)*math.cos(-math.pi/2+q*math.pi/5),y+(26 if q%2==0 else 11)*math.sin(-math.pi/2+q*math.pi/5)) for q in range(10)]; d.polygon(p,fill=(236,190,60))
    d.rounded_rectangle((722,490,1004,560),10,fill=(26,70,110)); yaz(d,863,525,'GÖREV: DEVRİYE',24); yaz(d,863,600,'HIZ SINIRI 50',22,(240,190,60)); return im
tablet().save(C+'ekran_tablet.png')
def telsiz():
    im=Image.new('RGB',(512,256),(255,150,30)); d=ImageDraw.Draw(im); k=(60,24,0); yaz(d,24,40,'JANDARMA',38,k,a='lm'); yaz(d,488,40,'K-04',38,k,a='rm'); yaz(d,256,130,'152.863',96,k); yaz(d,24,220,'MHz  FM  25W',34,k,a='lm'); [d.rectangle((400+i*18,232-i*9,412+i*18,238),fill=k) for i in range(5)]; return im
telsiz().save(C+'ekran_telsiz.png')
def panel():
    """siren paneli 1024x512: sol 7 parca, sag tuslar"""
    im=Image.new('RGB',(1024,512),(10,10,12)); d=ImageDraw.Draw(im); d.rounded_rectangle((40,60,330,250),14,fill=(28,4,4),outline=(60,60,64),width=5)
    for i in range(3):
        x,y=70+i*82,90; s=(255,48,30); 
        for a in((x+8,y,x+52,y+13),(x+8,y+54,x+52,y+67),(x+8,y+108,x+52,y+121),(x,y+8,x+13,y+56),(x+47,y+8,x+60,y+56),(x,y+64,x+13,y+113),(x+47,y+64,x+60,y+113)): d.rounded_rectangle(a,5,fill=s)
    ad=['TEPE','SİREN','YELP','WAIL','KORNA','LCD','PRJ Ö','PRJ A','İÇ','360']; rk=[(220,40,30),(220,40,30),(230,120,20),(230,120,20),(40,90,220)]
    for j in range(3):
        for i in range(5):
            x,y=380+i*122,60+j*142; c=(38,40,46) if j<2 else rk[i]; d.rounded_rectangle((x,y,x+104,y+112),12,fill=c,outline=(90,94,100),width=4)
            yaz(d,x+52,y+56,(ad+['ÖN','ORTA','ARKA','KAPUT','TÜM'])[j*5+i],25,(235,238,242))
    yaz(d,185,310,'SİREN KONTROL',28,(170,176,184)); d.ellipse((120,350,250,480),fill=(24,25,28),outline=(110,114,120),width=6); d.line((185,415,225,375),fill=(240,240,240),width=8); return im
panel().save(C+'ekran_panel.png')
def tuslar():
    """8x4 dugme etiketi"""
    im=Image.new('RGB',(1024,512),(16,17,19)); d=ImageDraw.Draw(im); ad=['FAR','UZUN','SİS','PARK','SOL','SAĞ','4LÜ','SİLECEK','KAPI ÖN','KAPI SOL','KAPI SAĞ','ARKA','KAPUT','VİNÇ','CTIS','DIFF','4x4','LO','HI','ABS','ESP','ISI','A/C','FAN','CAM','AYNA','USB','12V','KAYIT','KAM 1','KAM 2','KAM 3']
    for i,t in enumerate(ad): x,y=(i%8)*128,(i//8)*128; d.rounded_rectangle((x+8,y+8,x+120,y+120),14,fill=(30,31,34),outline=(70,72,76),width=3); yaz(d,x+64,y+74,t,min(30,190/len(t)),(225,228,232)); d.rectangle((x+44,y+24,x+84,y+32),fill=[(60,200,90),(230,140,30),(200,40,30),(70,74,80)][(i*7)%4])
    return im
tuslar().save(C+'tuslar.png')
def arma():
    im=Image.new('RGB',(512,640),(20,22,30)); d=ImageDraw.Draw(im); p=lambda o:[(256-220+o,30+o),(256+220-o,30+o),(256+220-o,360),(256+150-o*.8,520-o*.5),(256,612-o*1.3),(256-150+o*.8,520-o*.5),(256-220+o,360)]
    d.polygon(p(0),fill=ALTIN); d.polygon(p(16),fill=(20,40,110)); d.polygon(p(34),fill=(196,28,34)); d.polygon(p(70),fill=(232,226,206)); a=amblem(330); im.paste(Image.new('RGB',a.size,(150,105,30)),(0,0)) if 0 else None; im.paste(a,(256-a.width//2,120),a); yaz(d,256,78,'JANDARMA',40,(240,205,120)); return im
arma().save(C+'arma.png')
