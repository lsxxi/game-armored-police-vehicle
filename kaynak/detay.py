"""On cam, silecek, tepe lambasi, tamponlar, vinc, snorkel, alt takim, motor bolmesi, teker."""
from govde import *
from govde import _nor2
FC=Duz((0,Y(456),Z(327)),(1,0,0),(0,Y(547)-Y(456),Z(212)-Z(327)),(0,1,0)); LC=(V((0,Y(547),Z(212)))-FC.O).length
def oncam(G):
    fr=[(-1.185,0),(1.185,0),(.972,LC),(-.972,LC)]; g=[[(s*.05,.085),(s*1.06,.085),(s*.90,LC-.085),(s*.05,LC-.085)] for s in(-1,1)]; g=[yuvarla(ccw(q),.02,3) for q in g]
    G.ekle(levha(FC,fr,.05,.006,g),'boya')
    for s,q in zip((-1,1),g):
        G.ekle(levha(FC,ofset(q,-.028),.03,.006,[q],ust=.026),'boya'); G.ekle(levha(FC,ofset(q,-.01),.03,0,ust=-.008),'cam_on')
        gg=ofset(q,-.018); kafes(G,lambda u,v,d=0:FC(u,v,d-.05),gg,.042,.034,.0026,.0065,'boya')
        for i in range(0,len(gg),4): G.ekle(cubuk(FC(*gg[i],-.05),FC(*gg[i],-.02),.0065,8),'boya')
        for u,v in((.12,.03),(.55,.03),(1.0,.03),(.12,LC-.03),(.5,LC-.03),(.86,LC-.03),(1.11,.12),(1.055,.32),(.99,.55)): G.percin(FC(s*u,v),FC.N,.0085)
    # orta dikme ve kilit
    G.ekle(levha(FC,dik(-.028,.028,.12,LC-.03,.008),.02,.005,ust=.03),'boya'); G.ekle(cokyuz([FC(-.022,.33,-.03),FC(.022,.33,-.03),FC(.03,.6,-.03),FC(-.03,.6,-.03)],[FC(-.014,.35,-.065),FC(.014,.35,-.065),FC(.02,.58,-.06),FC(-.02,.58,-.06)],.006),'boya'); G.ekle(kutu(-.035,.035,FC(0,.66).y+.02,FC(0,.66).y+.07,FC(0,.66).z-.03,FC(0,.66).z+.04,.006),'ic_siyah')
    # torpido onu sac (cowl) ve menteseler
    G.ekle(cokyuz([(-1.17,Y(438.5),Z(345)),(1.17,Y(438.5),Z(345)),(1.17,Y(462),Z(345)),(-1.17,Y(462),Z(345))],[(-1.165,Y(438.5),Z(331)),(1.165,Y(438.5),Z(331)),(1.18,Y(457),Z(326)),(-1.18,Y(457),Z(326))],.004),'boya')
    # siperlik kafesi
    a=V((0,Y(531),Z(209.5)));b=V((0,Y(446),Z(217))); F=Duz(b,(1,0,0),a-b,(0,0,1)); L=(a-b).length; p=[(-.80,0),(.80,0),(.93,L),(-.93,L)]
    kafes(G,F,p,.046,.048,.0032,0,'boya'); G.ekle(levha(F,p,.026,.003,[ofset(ccw(p),.03)],ust=.012),'boya')
    for x in(-.4,0,.4): G.ekle(cubuk(F(x*.9,.02),F(x*1.05,L-.02),.007,8),'boya')
    for s in(-1,1):
        G.ekle(cokyuz([F(s*.86,L*.52,.012),F(s*.88,L*.52,.012),F(s*.88,L*.62,.012),F(s*.86,L*.62,.012)],[FC(s*.925,LC-.2,-.0),FC(s*.95,LC-.2,-.0),FC(s*.95,LC-.15,-.0),FC(s*.925,LC-.15,-.0)],.003,1),'boya')
        for x in(.3,.8): G.ekle(kutu(s*x-.03,s*x+.03,Y(545),Y(528),Z(214),Z(204),.005),'boya')
def silecekler(ust):
    r=[]
    for i,(x,v,aci,L) in enumerate(((.276,.035,11,.60),(-.70,.035,11,.60),(.50,LC-.045,-25,.40),(-.47,LC-.045,-25,.40))):
        if i==1: x=-.735
        p=FC(x,v,-.035); K=Parca(f'silecek_{i+1}',ust,p); t=math.radians(aci); d=FC.U*math.cos(t)+FC.V*math.sin(t); n=FC.N; w=n.cross(d)
        K.ekle(torna(p-n*.04,n,[(.024,0),(.024,.03),(.018,.05),(.014,.068),(0,.07)],16),'plastik')
        q=lambda a,b,c: p+d*a+w*b+n*c
        K.ekle(cokyuz([q(-.03,-.014,.012),q(-.03,.014,.012),q(L*.42,.009,.03),q(L*.42,-.009,.03)],[q(-.03,-.01,.03),q(-.03,.01,.03),q(L*.42,.006,.042),q(L*.42,-.006,.042)],.004),'plastik'); K.ekle(boru([q(L*.40,0,.036),q(L*.55,0,.04),q(L*.62,0,.034)],.006,8),'plastik')
        K.ekle(cokyuz([q(L*.2,-.004,.02),q(L*.2,.004,.02),q(L,.004,.02),q(L,-.004,.02)],[q(L*.24,-.003,.034),q(L*.24,.003,.034),q(L*.97,.003,.034),q(L*.97,-.003,.034)],.002,1),'plastik'); K.ekle(cokyuz([q(L*.2,-.002,.026),q(L*.2,.002,.026),q(L,.002,.026),q(L,-.002,.026)],[q(L*.2,-.0008,.0),q(L*.2,.0008,.0),q(L,.0008,.0),q(L,-.0008,.0)],0),'kaucuk')
        r.append(K.bitir())
    return r
def snorkel(G):
    s=1; pts=[(1.10,Y(462),Z(368)),(1.255,Y(468),Z(362)),(1.262,Y(478),Z(338)),(1.12,Y(556),Z(228)),(1.075,Y(566),Z(206)),(1.07,Y(568),Z(188))]; G.ekle(boru(pts,.056,18,kosr=.1,kn=6),'plastik')
    G.ekle(torna((1.07,Y(568),Z(192)),(0,0,1),[(.058,0),(.06,.03),(.105,.045),(.108,.055),(.108,.10),(.098,.115),(0,.125)],28),'plastik'); G.ekle(torna((1.12,Y(464),Z(366)),(1,0,0),[(.085,0),(.085,.03),(.062,.05)],24),'plastik')
    for t in(.25,.75):
        a=V(pts[2]).lerp(V(pts[3]),t); d=(V(pts[3])-V(pts[2])).normalized(); G.ekle(torna(a-d*.012,d,[(.056,0),(.0605,0),(.0605,.024),(.056,.024)],20,kapali=True),'siyah'); G.ekle(cubuk(a,(W(a.y,a.z)-.01,a.y,a.z),.012,8),'siyah')
def stadyum(L,D,n=8):
    r=D/2; p=[]
    for i in range(n+1): a=-math.pi/2+math.pi*i/n; p.append((L/2-r+r*math.cos(a),r*math.sin(a)))
    for i in range(n+1): a=math.pi/2+math.pi*i/n; p.append((-L/2+r+r*math.cos(a),r*math.sin(a)))
    return p
def tepe(G):
    y=Y(647); z0=2.555; o=stadyum(1.16,.34); zt=Z(188.4)
    G.ekle(uzat('Z',[(a,y+b) for a,b in o],z0,z0+.035,.008),'plastik'); G.ekle(uzat('Z',[(a*.97,y+b*.92) for a,b in o],z0+.118,z0+.135,.006),'plastik')
    G.ekle(kutu(-.14,.14,y-.155,y+.155,z0+.03,z0+.13,.006),'plastik')
    for k in range(9): x=-.125+k*.031; [G.ekle(kutu(x-.004,x+.004,*sorted((y+q*.15,y+q*.162)),z0+.038,z0+.115,.001),'ic_siyah') for q in(-1,1)]
    for s,rn,m in((-1,'k','cam_kirmizi'),(1,'m','cam_mavi')):
        pl=[(max(a*s,.14)*s,b) for a,b in o]; q=[]; [q.append(p) for p in pl if not q or (abs(p[0]-q[-1][0])+abs(p[1]-q[-1][1]))>1e-4]
        q=[p for i,p in enumerate(q)]; bmx=cokyuz([(a,y+b*.985,z0+.034) for a,b in _tek(q)],[(a*.995,y+b*.93,z0+.12) for a,b in _tek(q)],.012,3); G.ekle(bmx,m)
        for j,(x0,x1) in enumerate(((.165,.30),(.32,.46))):
            for q2 in(-1,1):
                xa,xb=sorted((s*x0,s*x1)); G.ekle(kutu(xa,xb,*sorted((y+q2*.075,y+q2*.115)),z0+.045,z0+.105,.006),'reflektor')
                for t in range(4): xx=xa+(xb-xa)*(t+.5)/4; G.ekle(kutu(xx-.0135,xx+.0135,*sorted((y+q2*.115,y+q2*.123)),z0+.052,z0+.098,.004),f'isik_tepe_{rn}{j+1}')
        G.ekle(kutu(*sorted((s*.49,s*.535)),y-.05,y+.05,z0+.05,z0+.1,.005),f'isik_tepe_{rn}2')
        for q2 in(-1,1): G.ekle(cokyuz([(s*.36,y+q2*.1-.03,zt),(s*.44,y+q2*.1-.03,zt),(s*.44,y+q2*.1+.03,zt),(s*.36,y+q2*.1+.03,zt)],[(s*.28,y+q2*.1-.025,z0+.005),(s*.34,y+q2*.1-.025,z0+.005),(s*.34,y+q2*.1+.025,z0+.005),(s*.28,y+q2*.1+.025,z0+.005)],.004),'plastik')
    # koruma kafesi
    c=stadyum(1.24,.42,8); zz=(z0-.005,z0+.05,z0+.105,z0+.155)
    for z in zz: G.ekle(boru([(a*(.97 if z>z0+.15 else 1),y+b*(.92 if z>z0+.15 else 1),z) for a,b in c],.0042,6,kapali=True),'kafes_siyah')
    for i in range(25):
        x=-.54+i*.045; hb=.21 if abs(x)<.41 else math.sqrt(max(0,.21**2-(abs(x)-.41)**2)); G.ekle(boru([(x,y-hb,zz[0]),(x,y-hb,zz[2]+.02),(x,y-hb*.92,zz[3]),(x,y+hb*.92,zz[3]),(x,y+hb,zz[2]+.02),(x,y+hb,zz[0])],.0029,6),'kafes_siyah')
    for b in(-.13,-.065,0,.065,.13): G.ekle(cubuk((-.585+abs(b)*.35,y+b,zz[3]),(.585-abs(b)*.35,y+b,zz[3]),.0029,6),'kafes_siyah')
    for a in range(-3,4):
        for s in(-1,1): t=math.radians(a*25); G.ekle(cubuk((s*(.41+.21*math.cos(t)),y+.21*math.sin(t),zz[0]),(s*(.41+.21*math.cos(t))*.97,y+.21*math.sin(t)*.92,zz[3]),.0029,6),'kafes_siyah')
    # projektorler
    for x,px,q in((-.73,571,1),(.73,571,1),(-.83,1146,-1),(.83,1146,-1)):
        yy=Y(px); G.ekle(torna((x,yy,zt),(0,0,1),[(.075,0),(.075,.012),(.05,.02),(.045,.045),(.03,.055),(.03,.075)],20),'plastik'); z=zt+.125
        G.ekle(cokyuz([(x-.055,yy-q*.075,z-.045),(x+.055,yy-q*.075,z-.045),(x+.055,yy-q*.075,z+.045),(x-.055,yy-q*.075,z+.045)],[(x-.085,yy+q*.05,z-.072),(x+.085,yy+q*.05,z-.072),(x+.085,yy+q*.05,z+.075),(x-.085,yy+q*.05,z+.075)],.014,3),'plastik')
        F=Duz((x,yy+q*.052,z),(1,0,0),(0,0,1),(0,q,0)); G.ekle(levha(F,dik(-.082,.082,-.07,.073,.02),.02,.005,[dik(-.068,.068,-.056,.059,.012)],ust=.016),'plastik'); G.ekle(levha(F,dik(-.07,.07,-.058,.06,.012),.004,0,ust=.0),'reflektor')
        G.ekle(torna(F(0,0,-.001),F.N,[(.05,0),(.04,.004),(.015,.009),(0,.01)],20),'isik_projektor_'+('on' if q>0 else 'arka')); G.ekle(levha(F,dik(-.07,.07,-.058,.061,.012),.003,.001,ust=.013),'far_cam',lambda c,F=F:((c-F.O).x*25,(c-F.O).z*25))
        for u in(-1,1): G.ekle(kutu(*sorted((x+u*.084,x+u*.098)),yy-.018,yy+.018,zt+.045,z+.015,.004),'plastik'); G.civata((x+u*.097,yy,z),(u,0,0),.009)
def _tek(q):
    r=[]
    for p in q:
        if not r or abs(p[0]-r[-1][0])+abs(p[1]-r[-1][1])>1e-3: r.append(p)
    if abs(r[0][0]-r[-1][0])+abs(r[0][1]-r[-1][1])<1e-3: r.pop()
    return r
def mapa(G,x,y,z,q,dz=0):
    """tampon mapasi: kulak + U demiri"""
    G.ekle(uzat('X',yuvarla([(y,z-.05),(y+q*.085,z-.045),(y+q*.085,z+.035),(y,z+.06)],.02,3),x-.014,x+.014,.004),'siyah'); c=V((x,y+q*.058,z-.004)); G.ekle(cubuk(c-V((.06,0,0)),c+V((.06,0,0)),.012,12),'celik')
    for u in(-1,1): G.ekle(torna(c+V((u*.028,0,0)),(u,0,0),[(.024,0),(.024,.02),(.019,.024),(0,.024)],16),'celik')
    p=[(x-.04,c.y,c.z)]+[(x+.052*math.sin(t)*1.0,c.y,c.z-.078-.055*math.cos(t)) for t in[math.radians(a) for a in range(-120,121,20)]]+[(x+.04,c.y,c.z)]; G.ekle(boru(p,.0125,10,yum=2),'celik')
def tampon(G):
    # on orta plaka: vinc yatagi
    ys=Y(121); g=lambda x,px,z: (x,Y(px),z)
    for s in(-1,1):
        o=lambda l: [g(s*x,px,z) for x,px,z in l]
        dis=[(.66,119,Z(475)),(1.16,186,Z(475)),(1.33,212,Z(474)),(1.33,212,Z(496)),(1.16,189,Z(505)),(.66,122,Z(531))]; arka_=[(.66,170,Z(475)),(1.16,226,Z(475)),(1.32,250,Z(474)),(1.32,250,Z(494)),(1.16,230,Z(503)),(.66,172,Z(529))]
        # tampon kanadi: ust pah, on yuz, alt pah
        L=[(.655,119),(1.13,166),(1.325,194)]; pr=lambda x,px,k:[(s*x,Y(px+40),Z(474)),(s*x,Y(px+3),Z(474)),(s*x,Y(px),Z(478)),(s*x,Y(px+.5),Z(501-k*10)),(s*x,Y(px+15),Z(530-k*26)),(s*x,Y(px+45),Z(530-k*26))]
        bm=bmesh.new(); R=[[bm.verts.new(q) for q in pr(x,px,k)] for (x,px),k in zip(L,(0,.75,1))]
        for a,b in zip(R,R[1:]):
            for i in range(6): bm.faces.new((a[i],a[(i+1)%6],b[(i+1)%6],b[i]))
        bm.faces.new(R[0]);bm.faces.new(R[-1]); G.ekle(pahla(_nor2(bm),.007,3,14),'siyah')
        # sis fari
        n=V((s*.51,1,0)).normalized(); c=V((s*.88,Y(141),Z(489.5))); F=Duz(c+n*.012,V((0,0,1)).cross(n)*-1,(0,0,1),n); G.ekle(levha(F,dik(-.082,.082,-.062,.062,.022),.03,.006,[daire(0,0,.056,28)],ust=.002),'siyah'); lamba(G,F,0,0,.05,'isik_sis',.035)
        for x,z in((1.08,Z(484)),(1.2,Z(486))): q=V((s*x,Y(119.5+(x-.655)*100)+.0,z)); G.ekle(torna(q-n*.012,n,[(.02,0),(.02,.02),(.013,.022),(.012,.017),(0,.017)],16),'siyah')
        for z in(Z(484),Z(497),Z(512)): G.civata((s*.69,Y(122.6)+.002,z),n,.009,'siyah')
        # boga demiri dikmesi
        x0,x1=sorted((s*.535,s*.655)); pp=[(Y(103),Z(549)),(Y(103),Z(520)),(Y(104),Z(462)),(Y(116),Z(442)),(Y(133),Z(442)),(Y(134),Z(505)),(Y(150),Z(516)),(Y(150),Z(546)),(Y(134),Z(549))]
        G.ekle(uzat('X',pp,x0,x1,.006),'siyah'); mapa(G,s*.595,Y(103),Z(515),1)
        for z in(Z(470),Z(486),Z(500),Z(538)): G.civata((s*.656,Y(118),z),(s,0,0),.008,'siyah')
    G.ekle(cubuk((-.54,Y(118),Z(456)),(.54,Y(118),Z(456)),.034,20),'siyah')
    F=Duz((0,Y(121),Z(549)),(1,0,0),(0,0,1),(0,1,0)); pl=[(-.55,0),(.55,0),(.55,.385),(.44,.385),(.36,.30),(-.36,.30),(-.44,.385),(-.55,.385)]
    G.ekle(levha(F,pl,.03,.005,[yuvarla(dik(x-.036,x+.036,.045,.085),.015,3) for x in(-.27,-.09,.09,.27)]),'siyah')
    for s in(-1,1): G.civata(F(s*.42,.32),(0,1,0),.012,'siyah')
    G.ekle(kutu(-.5,.5,Y(166),Y(121),Z(494),Z(491),.004),'siyah'); 
    # alt kizak
    a=[(-.55,Y(124),Z(548)),(.55,Y(124),Z(548)),(.42,Y(166),Z(572)),(-.42,Y(166),Z(572))]; G.ekle(cokyuz(a,[(x,y,z+.012) for x,y,z in a],.003,1),'alt_metal')
    for j in range(3):
        for i in(-.23,0,.23): p=V((i,Y(138+j*9),Z(556+j*5.1)-.004)); G.ekle(kutu(p.x-.09,p.x+.09,p.y-.012,p.y+.012,p.z-.004,p.z+.004,.003),'ic_siyah')
    # vinc
    yv=Y(127); zv=Z(480); G.ekle(torna((-.16,yv,zv),(1,0,0),[(.034,0),(.034,.32)],20),'celik')
    import random as rn
    for i in range(38): x=-.15+i*.0081; G.ekle(torna((x,yv,zv),(1,0,0),[(.052+.004*(i%2),0),(.057+.004*(i%2),.0025),(.057+.004*(i%2),.0055),(.052+.004*(i%2),.008)],20,kapali=False),'halat')
    for s in(-1,1): G.ekle(torna((s*.165,yv,zv),(s,0,0),[(.075,-.012),(.078,-.006),(.078,.006),(.06,.012),(0,.012)],24),'plastik')
    G.ekle(silindir((.18,yv,zv),(1,0,0),.056,.21,24,.008),'plastik'); [G.ekle(kutu(.2,.375,yv+.054*math.cos(t)-.004,yv+.054*math.cos(t)+.004,zv+.054*math.sin(t)-.004,zv+.054*math.sin(t)+.004,.001),'plastik') for t in[k*.5 for k in range(13)]]
    G.ekle(kutu(-.38,-.18,yv-.055,yv+.06,zv-.06,zv+.045,.012,3),'plastik'); G.ekle(silindir((-.29,yv+.0,zv+.045),(0,0,1),.018,.03,14),'celik'); G.ekle(kutu(-.33,-.25,yv-.012,yv+.012,zv+.072,zv+.082,.004),'celik')
    G.ekle(yazi('TORK 12000',Duz((.285,yv+.0565,zv),(-1,0,0),(0,0,1),(0,1,0)),.026,.002),'logo'); G.ekle(kutu(-.17,.17,yv-.05,yv+.03,zv+.06,zv+.12,.012,3),'plastik'); [G.ekle(cubuk((-.165,yv+a,zv+.055),(.165,yv+a,zv+.055),.0065,8),'krom') for a in(.045,)]
    for k in range(2): G.ekle(boru([(.12+k*.03,yv+.02,zv+.1),(.2+k*.03,yv+.05,zv+.125),(.3+k*.02,yv+.01,zv+.09),(.34,yv-.03,zv+.02)],.0075,8,yum=5),'kablo_kirmizi')
    # halat makarasi ve kanca halati
    yf=Y(112); 
    for z in(Z(505),Z(494)): G.ekle(torna((-.155,yf,z),(1,0,0),[(.0,0),(.018,0),(.0215,.004),(.0215,.306),(.018,.31),(0,.31)],18),'krom')
    for x in(-.155,-.0235): G.ekle(torna((x+.066,yf+.004,Z(499.5)-.05),(0,0,1),[(.0,0),(.0,0)],3),'krom') if 0 else None
    for s in(-1,1): G.ekle(kutu(*sorted((s*.155,s*.185)),yf-.045,yf+.022,Z(511),Z(488),.005),'celik'); G.civata((s*.17,yf+.022,Z(509)),(0,1,0),.008); G.civata((s*.17,yf+.022,Z(490)),(0,1,0),.008)
    h=[(.02,yv+.02,zv-.05),(.03,yf+.012,Z(499.5)),(.12,yf+.045,Z(504)),(.27,yf+.045,Z(513)),(.33,yf+.05,Z(516))]; G.ekle(boru(h,.0065,8,yum=5),'halat'); G.ekle(cubuk(h[3],h[4],.013,10),'celik')
    c=V((.36,yf+.05,Z(516.5)))
    for k in range(5):
        p=[(math.cos(t)*.030,math.sin(t)*.017) for t in[i*math.pi/6 for i in range(12)]]; cc=c+V((k*.042,-.004*k,-.002*k+.003*(k%2))); e=(V((0,0,1)) if k%2 else V((0,1,0))); G.ekle(boru([cc+V((a,0,0))+e*b for a,b in p],.0062,8,kapali=True),'celik')
    # arka tampon
    pr=lambda x,k:[(x,Y(1165),Z(469)),(x,Y(1207-k*22),Z(469)),(x,Y(1211-k*24),Z(474)),(x,Y(1210-k*24),Z(508-k*4)),(x,Y(1196-k*22),Z(530-k*14)),(x,Y(1165),Z(530-k*14))]
    bm=bmesh.new(); R=[[bm.verts.new(q) for q in pr(x,k)] for x,k in((-1.33,1),(-1.08,.0),(-.63,0),(.63,0),(1.08,0),(1.33,1))]
    for a,b in zip(R,R[1:]):
        for i in range(6): bm.faces.new((a[i],a[(i+1)%6],b[(i+1)%6],b[i]))
    bm.faces.new(R[0]);bm.faces.new(R[-1]); G.ekle(pahla(_nor2(bm),.008,3,14),'siyah'); yb=Y(1211)
    for s in(-1,1):
        G.ekle(cokyuz([(s*1.325,Y(1112),Z(469)),(s*1.325,Y(1190),Z(469)),(s*1.325,Y(1190),Z(515)),(s*1.325,Y(1138),Z(522))],[(s*1.22,Y(1112),Z(469)),(s*1.22,Y(1190),Z(469)),(s*1.22,Y(1190),Z(515)),(s*1.22,Y(1138),Z(522))],.006),'siyah'); mapa(G,s*.60,yb,Z(499),-1)
        for x,z in((1.02,Z(487)),(.86,Z(490))): G.ekle(torna((s*x,yb+.004,z),(0,-1,0),[(.022,0),(.022,.01),(.013,.012),(.012,.008),(0,.008)],16),'siyah')
        F=Duz((s*.36,yb,Z(497)),(1,0,0),(0,0,1),(0,-1,0)); G.ekle(levha(F,dik(-.075,.075,-.075,.075,.008),.02,.004,ust=.012),'siyah'); [G.civata(F(a,b,-.012),(0,-1,0),.0075,'siyah') for a in(-.055,.055) for b in(-.055,.055)]
    G.ekle(kutu(-.26,.26,yb-.018,yb+.02,Z(522),Z(478),.008),'siyah'); F=Duz((0,yb-.018,Z(500)),(1,0,0),(0,0,1),(0,-1,0)); G.ekle(levha(F,dik(-.1,.1,-.07,.07,.01),.02,.004,ust=.014),'siyah'); [G.civata(F(a,b,-.014),(0,-1,0),.009,'siyah') for a in(-.075,.075) for b in(-.045,.045)]
    G.ekle(kutu(-.045,.045,yb-.13,yb-.02,Z(512),Z(502),.006),'siyah'); G.ekle(kutu(-.035,.035,yb-.11,yb-.03,Z(502),Z(486),.008),'siyah'); G.ekle(silindir((0,yb-.085,Z(516)),(0,0,1),.013,.12,12,.002),'celik')
    G.ekle(boru([(1.18,Y(1205),Z(486)),(1.18,Y(1218),Z(487)),(1.18,Y(1218),Z(506)),(1.18,Y(1209),Z(508))],.013,8,kosr=.03),'kablo_kirmizi')
    # arka basamak
    yy=Y(1212); G.ekle(boru([(-.47,Y(1190),Z(528)),(-.47,yy,Z(532)),(-.47,yy,Z(556)),(.47,yy,Z(556)),(.47,yy,Z(532)),(.47,Y(1190),Z(528))],.013,10,kosr=.04),'siyah'); G.ekle(kutu(-.46,.46,yy-.03,yy+.10,Z(557),Z(552.5),.005),'baklava')
def alt(G,ust):
    z=.80; yf,yr=Y(315),Y(1010); X6=lambda p: Y(315+(p-348)*1.077); L6=lambda p:-(381-p)*.0054
    G.ekle(kutu(-1.06,1.06,Y(1180),Y(462),.835,.858,.004),'alt_siyah')
    for s in(-1,1):
        G.ekle(kutu(*sorted((s*.47,s*.565)),Y(1195),Y(150),.74,.86,.008),'alt_metal')
        for px in(520,600,740,820,900): G.ekle(cokyuz([(s*.56,Y(px)-.012,.76),(s*.56,Y(px)+.012,.76),(s*1.08,Y(px)+.012,.83),(s*1.08,Y(px)-.012,.83)],[(s*.56,Y(px)-.012,.845),(s*.56,Y(px)+.012,.845),(s*1.08,Y(px)+.012,.845),(s*1.08,Y(px)-.012,.845)],.002,1),'alt_metal')
        G.ekle(kutu(*sorted((s*1.0,s*1.09)),Y(868),Y(478),.70,.84,.006),'alt_siyah')
        for px in range(200,1190,55): G.civata((s*.518,Y(px),.741),(0,0,-1),.009,'alt_metal')
    for px in(500,690,880,1090,1170): G.ekle(kutu(-.48,.48,Y(px)-.04,Y(px)+.04,.75,.84,.006),'alt_metal')
    # orta koruma
    a,b=X6(712),X6(600); w=.52; G.ekle(cokyuz([(-w,a,.70),(w,a,.70),(w*.72,(a+b)/2,.66),(w,b,.70),(-w,b,.70),(-w*.72,(a+b)/2,.66)],[(-w,a,.715),(w,a,.715),(w*.72,(a+b)/2,.675),(w,b,.715),(-w,b,.715),(-w*.72,(a+b)/2,.675)],.003,1),'alt_metal') if 0 else G.ekle(cokyuz([(-.36,a,.655),(.36,a,.655),(.36,b,.655),(-.36,b,.655)],[(-.56,a-.05,.745),(.56,a-.05,.745),(.56,b+.05,.745),(-.56,b+.05,.745)],.01,2),'alt_metal')
    for y in(a+.12,(a+b)/2,b-.12): G.ekle(kutu(-.18,.18,y-.018,y+.018,.647,.658,.005),'alt_metal'); [G.civata((s*.3,y,.655),(0,0,-1),.011,'alt_metal') for s in(-1,1)]
    for x in(-.12,0,.12): G.ekle(silindir((x,(a+b)/2+.09,.656),(0,0,-1),.028,.0015,16),'ic_siyah')
    # on koruma
    a,b=X6(292),X6(200); G.ekle(cokyuz([(-.42,a,.60),(.42,a,.60),(.34,b,.565),(-.34,b,.565)],[(-.5,a-.02,.75),(.5,a-.02,.75),(.5,b+.02,.74),(-.5,b+.02,.74)],.01),'alt_metal'); [G.ekle(kutu(x-.018,x+.018,a+.08,b-.12,.572,.590,.006),'alt_metal') for x in(-.2,0,.2)]
    a,b=X6(1142),X6(1040); G.ekle(cokyuz([(-.42,a,.62),(.42,a,.62),(.45,b,.60),(-.45,b,.60)],[(-.5,a-.02,.78),(.5,a-.02,.78),(.5,b+.02,.78),(-.5,b+.02,.78)],.012),'alt_metal')
    # motor alti, sanziman, arazi vitesi
    G.ekle(kutu(-.16,.16,X6(488),X6(385),.62,.95,.03,3),'dokum'); G.ekle(torna((0,X6(488),.80),(0,-1,0),[(.24,0),(.25,.02),(.17,.18),(.15,.20),(.15,.34),(.12,.36),(0,.36)],24),'aluminyum')
    for k in range(10): t=k*math.pi/5; G.civata((.225*math.cos(t),X6(488)-.03,.80+.225*math.sin(t)),(0,-1,0),.010,'dokum')
    G.ekle(kutu(-.05,.36,X6(585),X6(552),.60,.9,.03,3),'aluminyum'); [G.ekle(kutu(-.06,.37,X6(585)+.03+k*.045,X6(585)+.042+k*.045,.59,.88,.004),'aluminyum') for k in range(3)]
    # saftlar
    G.ekle(cubuk((0,X6(728),.72),(0,X6(925),.60),.042,18),'dokum'); [G.ekle(kutu(-.045,.045,X6(p)-.035,X6(p)+.035,q-.045,q+.045,.012),'celik_koyu') for p,q in((728,.72),(925,.60))]; G.ekle(cubuk((.1,X6(552),.7),(.02,X6(415),.60),.032,16),'dokum')
    # egzoz
    for s in(-1,1): G.ekle(boru([(s*.3,X6(400),.86),(s*.33,X6(440),.80),(s*.33,X6(520),.80),(s*.30,X6(590),.79),(-.3,X6(740),.80)],.034,12,yum=5),'egzoz')
    G.ekle(torna((-.3,X6(755),.735),(0,-1,0),[(.035,0),(.04,.01),(.125,.03),(.13,.05),(.13,.58),(.125,.60),(.04,.62),(.035,.63)],24),'susturucu')
    G.ekle(boru([(-.3,X6(875),.735),(-.3,X6(925),.78),(-.34,X6(985),.86),(-.42,X6(1040),.80),(-.6,X6(1085),.68),(-.78,X6(1108),.62)],.034,14,yum=6),'egzoz')
    G.ekle(boru([(-.3,X6(900),.755),(-.05,X6(925),.83),(.3,X6(985),.86),(.42,X6(1040),.80),(.6,X6(1085),.68),(.78,X6(1108),.62)],.034,14,yum=6),'egzoz')
    # yakit deposu
    a,b=X6(925),X6(722); G.ekle(kutu(.09,.50,a,b,.60,.84,.045,4),'alt_plastik'); [G.ekle(kutu(.085,.505,y-.02,y+.02,.594,.845,.004),'alt_metal') for y in(a+(b-a)*.33,a+(b-a)*.67)]
    for y in(a+(b-a)*.165,a+(b-a)*.5,a+(b-a)*.835):
        for q in((1,1),(1,-1)): G.ekle(cubuk((.295-q[0]*.07,y-q[1]*.09,.602),(.295+q[0]*.07,y+q[1]*.09,.602),.011,8),'alt_plastik')
    for y0,y1,x in((Y(470),Y(1160),.44),(Y(470),Y(1000),-.44),(Y(200),Y(800),.41)): G.ekle(boru([(x,y0,.75),(x+.01,(y0+y1)/2,.735),(x,y1,.75)],.0075,6,yum=4),'kaucuk')
    # suspansiyon: hareketli parcalar ayri dugum
    r=[]
    for s in(-1,1):
        K=Parca('on_kol_'+('sag' if s>0 else 'sol'),ust,(s*.30,yf,.62)); p=[(.30,yf+.26,.60),(.30,yf-.26,.60),(.94,yf-.05,.47),(.94,yf+.05,.47)]; q=lambda dz:[(s*x,y,z_+dz) for x,y,z_ in p]
        i=[(.36,yf+.15,.59),(.36,yf-.15,.59),(.74,yf-.028,.51),(.74,yf+.028,.51)]
        for a_,b_ in((0,3),(1,2)): K.ekle(cubuk((s*p[a_][0],p[a_][1],p[a_][2]),(s*p[b_][0],p[b_][1],p[b_][2]),.036,12),'alt_metal')
        K.ekle(cokyuz([(s*x,y,z_-.012) for x,y,z_ in((.42,yf+.2,.575),(.42,yf-.2,.575),(.9,yf-.05,.478),(.9,yf+.05,.478))],[(s*x,y,z_+.012) for x,y,z_ in((.42,yf+.2,.575),(.42,yf-.2,.575),(.9,yf-.05,.478),(.9,yf+.05,.478))],.004,1),'alt_metal')
        for t in(-.26,.26): K.ekle(cubuk((s*.30,yf+t-.05,.60),(s*.30,yf+t+.05,.60),.052,14),'kaucuk')
        K.ekle(kutu(*sorted((s*.88,s*1.0)),yf-.075,yf+.075,.42,.74,.03,3),'dokum'); K.ekle(cubuk((s*.34,yf,.72),(s*.92,yf,.70),.03,12),'dokum'); K.ekle(cubuk((s*.2,yf,.6),(s*.95,yf,.55),.034,14),'celik_koyu')
        for x0,x1 in((.24,.36),(.78,.9)): K.ekle(torna((s*x0,yf,.6 if x0<.5 else .56),(s,0,-.05),[(.045,0),(.075,.01),(.062,.02),(.075,.032),(.058,.044),(.07,.056),(.05,.07),(.06,.082),(.036,.1)],18),'kaucuk')
        K.ekle(cubuk((s*.3,yf-.32,.66),(s*.93,yf-.16,.58),.017,10),'celik'); K.ekle(torna((s*.99,yf,.55),(s,0,0),[(.21,0),(.215,.03),(.215,.05),(.1,.06),(0,.06)],32),'celik_koyu'); K.ekle(kutu(*sorted((s*.93,s*1.03)),yf-.24,yf-.13,.46,.66,.02),'dokum'); r.append(K.bitir())
    G.ekle(kure((0,yf,.62),.17,(.95,.85,.9),20),'dokum'); G.ekle(torna((0,yf,.62),(0,-1,0),[(.12,0),(.10,.18),(.06,.24),(0,.24)],18),'dokum'); G.ekle(cubuk((-.3,yf,.62),(.3,yf,.62),.06,16),'dokum'); G.ekle(kutu(-.36,.36,yf-.34,yf-.24,.60,.78,.015),'alt_metal'); G.ekle(kutu(-.36,.36,yf+.24,yf+.34,.60,.78,.015),'alt_metal'); G.ekle(cubuk((-.36,yf-.32,.67),(.36,yf-.32,.67),.028,12),'dokum')
    K=Parca('arka_dingil',ust,(0,yr,.55)); K.ekle(torna((-.95,yr,.55),(1,0,0),[(.075,0),(.075,.1),(.058,.13),(.058,.62),(.09,.70),(.09,1.2),(.058,1.28),(.058,1.77),(.075,1.8),(.075,1.9)],24),'dokum'); K.ekle(kure((0,yr,.55),.19,(.9,1,1),22),'dokum'); K.ekle(torna((0,yr+.06,.56),(0,1,0),[(.17,0),(.12,.12),(.07,.2),(.06,.26),(0,.26)],18),'dokum')
    K.ekle(torna((0,yr-.13,.55),(0,-1,0),[(.165,0),(.165,.018),(.14,.03),(.08,.06),(0,.065)],24),'alt_metal'); [K.civata((.152*math.cos(t),yr-.148,.55+.152*math.sin(t)),(0,-1,0),.009,'dokum') for t in[k*math.pi/5 for k in range(10)]]
    for s in(-1,1): K.ekle(torna((s*.93,yr,.55),(s,0,0),[(.215,0),(.215,.05),(.1,.06),(.1,.1),(0,.1)],32),'celik_koyu'); K.ekle(cubuk((s*.62,yr+.04,.5),(s*.62,yr+.82,.66),.034,12),'alt_metal'); K.ekle(kutu(*sorted((s*.58,s*.66)),yr-.07,yr+.08,.45,.62,.012),'alt_metal'); K.ekle(kutu(*sorted((s*.5,s*.62)),yr-.12,yr-.02,.6,.63,.006),'alt_metal')
    K.ekle(cubuk((-.6,yr-.2,.60),(.5,yr-.2,.66),.022,10),'celik_koyu'); r.append(K.bitir())
    for s in(-1,1):
        for n,x,y,z0,z1 in(('on',.60,yf+.0,.64,1.02),('arka',.56,yr-.07,.63,.98)):
            K=Parca(f'yay_{n}_'+('sag' if s>0 else 'sol'),ust,(s*x,y,z1)); t=[(s*x+.062*math.cos(a),y+.062*math.sin(a),z0+(z1-z0)*a/(2*math.pi*6.5)) for a in[i*math.pi/8 for i in range(105)]]; K.ekle(boru(t,.0095,8),'kaucuk'); K.ekle(cubuk((s*x,y,z0-.03),(s*x,y,z1),.028,14),'celik_koyu'); K.ekle(cubuk((s*x,y,z0+.18),(s*x,y,z1),.042,14),'plastik'); r.append(K.bitir()); G.ekle(torna((s*x,y,z1-.005),(0,0,1),[(.085,0),(.085,.02),(.05,.035),(0,.035)],18),'alt_metal'); G.ekle(kutu(*sorted((s*.5,s*(x+.06))),y-.06,y+.06,z1+.01,z1+.04,.005),'alt_metal')
    return r
def motor(G):
    """kaput alti (7.webp ve 8.webp)"""
    G.ekle(kutu(-1.05,1.05,Y(458),Y(452),.86,Z(332),.004),'ic_siyah')
    for s in(-1,1): G.ekle(cokyuz([(s*.66,Y(445),Z(372)),(s*1.13,Y(445),Z(372)),(s*1.08,Y(205),Z(384)),(s*.66,Y(172),Z(395))],[(s*.66,Y(445),Z(369)),(s*1.13,Y(445),Z(369)),(s*1.08,Y(205),Z(381)),(s*.66,Y(172),Z(392))],.003,1),'alt_siyah')
    G.ekle(kutu(-.56,.56,Y(180),Y(166),1.0,Z(388),.006),'alt_metal'); G.ekle(kutu(-.5,.5,Y(183),Y(179),1.02,Z(394),0),'radyator'); G.ekle(torna((0,Y(186),1.24),(0,-1,0),[(.24,0),(.24,.06),(.22,.06),(.22,0)],32,kapali=True),'plastik')
    for k in range(9): t=k*2*math.pi/9; G.ekle(don(cokyuz([(.05,Y(188),1.215),(.21,Y(188),1.20),(.21,Y(188)-.03,1.27),(.05,Y(188)-.03,1.26)],[(.05,Y(188)-.006,1.215),(.21,Y(188)-.006,1.20),(.21,Y(188)-.036,1.27),(.05,Y(188)-.036,1.26)],.001,1),(0,Y(188),1.24),'Y',math.degrees(t)),'plastik')
    y0,y1=Y(400),Y(212); G.ekle(kutu(-.24,.24,y0,y1,.9,1.34,.02,3),'dokum')
    for s in(-1,1): G.ekle(cokyuz([(s*.06,y0+.03,1.34),(s*.27,y0+.03,1.30),(s*.27,y1-.03,1.30),(s*.06,y1-.03,1.34)],[(s*.09,y0+.05,1.44),(s*.23,y0+.05,1.41),(s*.23,y1-.05,1.41),(s*.09,y1-.05,1.44)],.012,3),'aluminyum'); [G.civata((s*.16,y0+.1+k*.14,1.427),(0,0,1),.010) for k in range(6)]; [G.ekle(boru([(s*.24,y0+.12+k*.14,1.33),(s*.34,y0+.12+k*.14,1.32),(s*.38,y0+.12+k*.14,1.2)],.024,10,kosr=.05),'egzoz') for k in range(6)]; G.ekle(cubuk((s*.38,y0+.06,1.18),(s*.38,y1-.08,1.18),.04,14),'egzoz')
    G.ekle(kutu(-.055,.055,y0+.06,y1-.06,1.42,1.5,.02,3),'plastik'); [G.ekle(boru([(0,y0+.14+k*.14,1.49),(.09,y0+.14+k*.14,1.52),(.17,y0+.14+k*.14,1.44)],.009,8,yum=4),'kaucuk') for k in range(6)]
    G.ekle(boru([(.3,Y(178),1.45),(.32,Y(200),1.47),(.22,Y(222),1.45),(.1,Y(236),1.40)],.032,14,yum=5),'kaucuk'); G.ekle(boru([(-.32,Y(180),1.08),(-.36,Y(200),1.1),(-.28,Y(222),1.15)],.032,14,yum=5),'kaucuk')
    G.ekle(silindir((.62,Y(395),1.38),(0,1,0),.125,.40,28,.015),'plastik'); [G.ekle(torna((.62,Y(395)+.05+k*.06,1.38),(0,1,0),[(.125,0),(.13,.004),(.13,.012),(.125,.016)],28,kapali=True),'plastik') for k in range(6)]; G.ekle(boru([(.62,Y(318),1.38),(.6,Y(290),1.40),(.42,Y(275),1.42),(.25,Y(270),1.40)],.05,16,yum=5),'kaucuk'); G.ekle(boru([(.62,Y(396),1.38),(.8,Y(420),1.42),(1.08,Y(455),1.5)],.05,14,yum=5),'kaucuk')
    G.ekle(kutu(-.80,-.52,Y(300),Y(250),1.22,1.44,.012),'plastik'); G.ekle(kutu(-.81,-.51,Y(301),Y(249),1.44,1.465,.006),'ic_gri'); [G.ekle(silindir((x,Y(258),1.465),(0,0,1),.014,.02,12,.002),'celik') for x in(-.74,-.58)]; G.ekle(boru([(-.74,Y(258),1.48),(-.7,Y(235),1.5),(-.5,Y(215),1.45),(-.3,Y(230),1.3)],.011,8,yum=5),'kablo_kirmizi')
    G.ekle(kutu(-.80,-.56,Y(395),Y(345),1.25,1.46,.03,3),'depo'); G.ekle(silindir((-.68,Y(370),1.46),(0,0,1),.035,.025,18,.004),'plastik'); G.ekle(kutu(-.8,-.56,Y(338),Y(310),1.28,1.45,.01),'plastik')
    G.ekle(torna((-.42,y1+.02,1.3),(0,1,0),[(.075,-.12),(.08,-.1),(.08,0),(.045,.01),(.045,.03),(0,.03)],22),'aluminyum'); G.ekle(torna((0,y1,1.1),(0,1,0),[(.1,0),(.1,.05),(.085,.03),(0,.03)],26),'celik_koyu'); G.ekle(boru([(-.47,y1+.04,1.31),(-.02,y1+.04,1.36),(.11,y1+.04,1.1),(-.02,y1+.04,1.0)],.009,6,kapali=True,kosr=.08),'kaucuk')
def teker():
    """dis yuz -X; merkez 0"""
    K=Parca('teker',None); R=.55; g=.178; d=(-1,0,0); o=V((0,0,0)); T=lambda pr,m,n=72,**k: K.ekle(torna(o,d,pr,n,**k),m)
    # karkas: h ekseni -x disari
    pr=[(.300,.140),(.310,.158),(.335,.170),(.385,.182),(.44,.186),(.478,.182),(.505,.172),(.522,.155),(.527,.10),(.529,0),(.527,-.10),(.522,-.155),(.505,-.172),(.478,-.182),(.44,-.186),(.385,-.182),(.335,-.170),(.31,-.158),(.30,-.14)]
    T(pr,'lastik',96,kap=False)
    for r,h in((.36,.1775),(.462,.185)): T([(r-.003,h-.004),(r-.001,h+.003),(r+.001,h+.003),(r+.003,h-.004)],'lastik',96,kapali=True)
    def blok(pts,r0,r1,m='lastik'):
        """pts: (aci, x) dis cizgi"""
        f=lambda a,x,r:(x,r*math.sin(a),r*math.cos(a)); c=(sum(p[0] for p in pts)/len(pts),sum(p[1] for p in pts)/len(pts)); K.ekle(cokyuz([f(a,x,r0) for a,x in pts],[f(c[0]+(a-c[0])*.88,c[1]+(x-c[1])*.90,r1) for a,x in pts],.0022,1),m)
    N=30; st=2*math.pi/N
    for i in range(N):
        a=i*st; v=.09*((i%3)-1)
        for s in(-1,1):
            q=a+(st/2 if s>0 else 0)
            # omuz bloklari: iki farkli boy
            u=.176 if i%2 else .168; blok([(q-st*.36,s*.112),(q-st*.40,s*u),(q+st*.38,s*u),(q+st*.36,s*.104),(q,s*.098)],.515,.549)
            rr_=[(q-st*.36,.527,s*.172),(q+st*.34,.527,s*.172),(q+st*.24,.462 if i%2 else .478,s*.184),(q-st*.26,.462 if i%2 else .478,s*.184)]
            f=lambda a,r,x:(x,r*math.sin(a),r*math.cos(a)); K.ekle(cokyuz([f(a_,r-.004,x-s*.012) for a_,r,x in rr_],[f(a_,r+(.004 if r>.5 else 0),x+s*(.010 if r>.5 else .006)) for a_,r,x in rr_],.0025,1),'lastik')
            # ara sira
            q=a+(st*.25 if s>0 else st*.75); blok([(q-st*.40,s*.052),(q-st*.16,s*.094),(q+st*.34,s*.088),(q+st*.42,s*.056),(q+st*.12,s*.036),(q-st*.26,s*.038)],.518,.5505)
        blok([(a-st*.38,-.014),(a-st*.22,.024),(a+st*.20,.028),(a+st*.40,.010),(a+st*.24,-.026),(a-st*.18,-.028)],.52,.551)
    # yanak yazisi
    def halka_yazi(m,r,a0,boy,s=1):
        def f(u,v,d_): t=a0+u/r; rr2=r+v; return V((-(.1845+(-d_))-.0005*0,rr2*math.sin(t)*-1 if 0 else rr2*math.sin(-t)*-1,rr2*math.cos(t)))
        return yazi(m,f,boy,.0022,ust=-.001,aralik=1.25)
    for a0 in(0,math.pi): K.ekle(halka_yazi('ZIRHLI  M/T',.412,a0,.046),'lastik_yazi'); K.ekle(halka_yazi('395/85 R20',.405,a0+math.pi/2,.030),'lastik_yazi')
    # jant
    T([(.300,.142),(.312,.150),(.312,.165),(.303,.172),(.290,.172),(.284,.160),(.272,.060),(.268,-.05),(.285,-.13),(.312,-.15),(.312,-.165),(.300,-.165),(.27,-.135),(.255,-.05),(.258,.07),(.27,.14),(.285,.155)],'jant',72,kapali=True)
    T([(.246,.166),(.249,.174),(.300,.174),(.303,.168),(.303,.158),(.246,.158)],'jant',72,kapali=True)
    for i in range(20): t=2*math.pi*i/20; p=V((-.174,.274*math.sin(t),.274*math.cos(t))); K.ekle(torna(p,d,[(.0125,0),(.0125,.004),(.0095,.0045),(.0095,.0105),(.007,.013),(0,.013)],8),'civata')
    T([(.262,.10),(.250,.150),(.243,.156),(.236,.150),(.229,.095),(.222,.09)],'jant',72,kap=False)
    f=Duz((-.092,0,0),(0,-1,0),(0,0,1),(-1,0,0)); dl=[]
    for i in range(10): t=2*math.pi*(i+.5)/10; c=V((.178*math.sin(t),.178*math.cos(t))); rad=V((math.sin(t),math.cos(t))); tan=V((rad.y,-rad.x)); dl.append([tuple(c+rad*(.027*math.sin(k*math.pi/7))+tan*(.0225*math.cos(k*math.pi/7))) for k in range(14)])
    K.ekle(levha(f,daire(0,0,.232,60),.018,.003,dl),'jant'); T([(.255,-.05),(.255,-.02),(.0,-.02)],'ic_siyah',32); T([(.24,.03),(.0,.03)],'ic_siyah',32,kap=False); K.ekle(silindir((-.02,0,0),(1,0,0),.25,.02,32),'ic_siyah')
    T([(.142,.090),(.140,.100),(.128,.108),(.10,.112),(.098,.11)],'jant',48,kap=False)
    for i in range(10): t=2*math.pi*i/10; p=V((-.105,.118*math.sin(t),.118*math.cos(t))); K.ekle(torna(p,d,[(.0165,0),(.0165,.004),(.0125,.0045),(.0125,.02),(.009,.025),(0,.026)],6),'civata')
    T([(.100,.10),(.097,.128),(.088,.136),(.082,.137),(.078,.148),(.066,.158),(.045,.160),(.042,.157),(.034,.157),(.031,.161),(.018,.162),(.0,.162)],'jant',48)
    for i in range(12): t=2*math.pi*i/12; p=V((-.1365,.0885*math.sin(t),.0885*math.cos(t))); K.ekle(torna(p,d,[(.0055,0),(.0055,.003),(0,.004)],6),'civata')
    K.ekle(torna((-.16,.292*math.sin(.3),.292*math.cos(.3)),(-1,0,0),[(.006,0),(.006,.03),(.004,.034),(0,.034)],10),'kaucuk')
    return K.bitir(35)
