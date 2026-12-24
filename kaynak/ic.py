"""Ic mekan (9.webp ve 10.webp): surucu mahalli, LCD on ekran, koltuklar, kafes, arka bolme."""
from govde import *
from govde import _nor2
from detay import FC
ZF=.862
def yast(P,x0,x1,y0,y1,z0,z1,r,mt,m=None):
    b=kutu(x0,x1,y0,y1,z0,z1,r,5)
    if m: donustur(b,m)
    P.ekle(b,mt)
def ekr(F,x0,x1,y0,y1): return lambda c:(((c-F.O).dot(F.U)-x0)/(x1-x0),((c-F.O).dot(F.V)-y0)/(y1-y0))
def yst(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def minder(P,m,w,L,kal,yan,uc,dikey,cizgi,orta):
    """yumusak koltuk govdesi. x: en, boy ekseni 0..L; on yuz yan destekli, dikis oluklu"""
    nu,nv=28,30; bm=bmesh.new(); ic_=[];
    for j in range(nv+1):
        t=j/nv; l=t*L; e=yst(min(t,1-t)/.09); ww=w*uc(t)*(.90+.10*e); r=[]
        for i in range(nu+1):
            u=-1+2*i/nu; au=abs(u); k=yst(min(1-au,.14)/.14); d=kal*(.35+.65*e)*(.30+.70*k)+(0 if orta else yan(t)*math.exp(-((au-.80)/.13)**2)*e)-.012*math.exp(-((au-.60)/.03)**2)*(0 if orta else 1)
            for c in cizgi: d-=.010*math.exp(-((t-c)/.012)**2)*(1 if au<.6 or orta else 0)
            r.append((u*ww,l,d))
        ic_.append(r)
    f=(lambda p:V((p[0],p[2],p[1]))) if dikey else (lambda p:V((p[0],p[1],p[2])))
    A=[[bm.verts.new(m@f(p)) for p in r] for r in ic_]; B=[[bm.verts.new(m@f((p[0]*.97,p[1],-kal*.75))) for p in r] for r in ic_]; mt=[]
    for j in range(nv):
        for i in range(nu): bm.faces.new((A[j][i],A[j][i+1],A[j+1][i+1],A[j+1][i])).material_index=0 if (3+3*0<=0 or abs(-1+2*(i+.5)/nu)<.6) or orta else 1; bm.faces.new((B[j][i],B[j+1][i],B[j+1][i+1],B[j][i+1])).material_index=1
        for i in(0,nu): bm.faces.new((A[j][i],A[j+1][i],B[j+1][i],B[j][i])).material_index=1
    for j in(0,nv):
        for i in range(nu): bm.faces.new((A[j][i],A[j][i+1],B[j][i+1],B[j][i])).material_index=1
    _nor2(bm); b2=bm.copy()
    for q,k in((bm,0),(b2,1)): bmesh.ops.delete(q,geom=[x for x in q.faces if x.material_index!=k],context='FACES'); P.ekle(q,('kumas','deri')[k])
def koltuk(P,x,px,orta=False,cep=False,g=.54):
    """px: oturma arka ucu. +Y ileri"""
    y=Y(px); w=g/2; z=1.20
    P.ekle(cokyuz([(x-w*.8,y+.04,ZF),(x+w*.8,y+.04,ZF),(x+w*.8,y+.42,ZF),(x-w*.8,y+.42,ZF)],[(x-w*.85,y+.02,z-.05),(x+w*.85,y+.02,z-.05),(x+w*.85,y+.44,z-.05),(x-w*.85,y+.44,z-.05)],.015),'ic_siyah')
    M1=M.Translation((x,y,z))@M.Rotation(math.radians(5),4,'X'); M2=M.Translation((x,y+.02,z+.03))@M.Rotation(math.radians(11),4,'X')
    minder(P,M1,w,.52,.078,lambda t:.030,lambda t:.93+.07*yst(t*2),False,(.33,.62),orta)
    minder(P,M2,w,.66 if not orta else .62,.070,lambda t:.055*yst(1.25-t)*yst(t*6),(lambda t:.86+.14*yst(t*3)-.26*yst((t-.55)/.45)) if not orta else (lambda t:.92),True,(.22,.40,.58,.76),orta)
    # bas destegi
    hw=.145 if not orta else .11; M3=M2@M.Translation((0,-.01,.70 if not orta else .66)); bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=9,use_grid_fill=True)
    H=.20 if not orta else .13
    for v in bm.verts:
        a,b,c=[2*q for q in v.co]; n=(abs(a)**4.5+abs(b)**3+abs(c)**4.5)**(1/4.2); m=max(abs(a),abs(b),abs(c)); k=m/max(n,1e-6); v.co=M3@V((a*k*hw*(1-.10*max(0,c)),b*k*.062+.012*(a*a)*(1 if b>0 else 0),H/2+c*k*H/2))
    P.ekle(_nor2(bm),'deri')
    for s in(-1,1): P.ekle(donustur(cubuk((s*.06,-.01,.60),(s*.06,-.01,.74),.007,10),M2),'krom')
    if not orta:
        for s in(-1,1):
            K_=lambda l:P.ekle(donustur(bant(l,.021),M2),'kayis'); K_([(s*.10,-.075,.60),(s*.10,-.03,.665),(s*.10,.04,.655),(s*.102,.080,.60),(s*.108,.083,.42),(s*.118,.085,.22),(s*.14,.092,.06),(s*.17,.11,-.01)])
            P.ekle(donustur(kutu(s*.112-.026,s*.112+.026,.083,.0905,.278,.316,.003),M2),'krom_koyu'); P.ekle(donustur(kutu(s*.112-.018,s*.112+.018,.084,.0925,.286,.308,.002),M2),'kayis'); P.ekle(donustur(cubuk((s*.112-.022,.093,.297),(s*.112+.022,.093,.297),.0028,8),M2),'krom'); P.ekle(donustur(kutu(s*(w-.045)-.016,s*(w-.045)+.016,.075,.10,.045,.13,.006),M1),'kirmizi'); P.ekle(donustur(kutu(s*(w-.045)-.012,s*(w-.045)+.012,.07,.095,-.01,.05,.004),M1),'plastik')
        P.ekle(donustur(bant([(-w+.05,.10,.098),(-w*.6,.105,.088),(0,.11,.084),(w*.6,.105,.088),(w-.05,.10,.098)],.021,'y'),M1),'kayis'); P.ekle(donustur(kutu(-.030,.030,.088,.132,.084,.094,.004),M1),'krom_koyu'); P.ekle(donustur(kutu(-.022,.022,.096,.124,.086,.0965,.003),M1),'plastik')
    if cep:
        yast(P,-w*.80,w*.80,-.085,-.055,.02,.58,.012,'kumas',M2)
        for v in range(6): P.ekle(donustur(kutu(-w*.78,w*.78,-.0885,-.084,.05+v*.09,.075+v*.09,.001),M2),'kayis')
        for a,b,c,d,h in((-.18,.06,.33,.52,.07),(-.20,-.09,.04,.24,.055),(-.07,.04,.04,.24,.055),(.06,.17,.04,.24,.055)):
            yast(P,a,b,-.085-h,-.08,c,d,.018,'kumas',M2); yast(P,a-.004,b+.004,-.090-h,-.08,d-.07,d+.008,.012,'kayis',M2)
        P.ekle(donustur(torna((.12,-.12,.33),(0,0,1),[(.017,0),(.017,.13),(.025,.16),(.025,.20),(0,.20)],16),M2),'siyah')
def bant(l,g,ek='x'):
    """kayis serit"""
    bm=bmesh.new(); k=V((g,0,0)) if ek=='x' else V((0,g,0)); R=[]
    for i,p in enumerate(l):
        p=V(p); t=(V(l[min(i+1,len(l)-1)])-V(l[max(i-1,0)])).normalized(); n=k.normalized().cross(t).normalized()*.0018; R.append([bm.verts.new(q) for q in(p-k-n,p+k-n,p+k+n,p-k+n)])
    for a,b in zip(R,R[1:]):
        for i in range(4): bm.faces.new((a[i],a[(i+1)%4],b[(i+1)%4],b[i]))
    bm.faces.new(R[0]);bm.faces.new(R[-1]); return _nor2(bm)
def telsiz_kablo(P,a,b,sark=.22,r=.012,n=26):
    A,B=V(a),V(b); p=[]
    for i in range(n*8+1):
        t=i/(n*8); c=A.lerp(B,t)+V((0,0,-sark*4*t*(1-t))); w=2*math.pi*i/8; p.append(c+V((r*math.cos(w),r*math.sin(w),0)))
    P.ekle(boru(p,.0032,5),'kaucuk')
def tufek(P,x,px):
    """koltuk arasi raf: dik duran piyade tufegi silueti"""
    y=Y(px); T=lambda b,m: P.ekle(donustur(b,M.Translation((x,y,1.02))@M.Rotation(math.radians(8),4,'X')),m)
    T(kutu(-.02,.02,-.045,.03,.02,.24,.012,3),'plastik'); T(kutu(-.013,.013,-.03,.012,.22,.34,.004),'celik_koyu'); T(kutu(-.019,.019,-.035,.035,.33,.55,.006),'celik_koyu'); T(kutu(-.012,.012,.03,.13,.36,.40,.008),'plastik'); T(cokyuz([(-.012,.03,.44),(.012,.03,.44),(.012,.03,.50),(-.012,.03,.50)],[(-.012,.19,.475),(.012,.19,.475),(.012,.185,.535),(-.012,.185,.535)],.005),'celik_koyu')
    T(kutu(-.024,.024,-.03,.032,.55,.80,.01),'plastik'); [T(kutu(-.027,.027,-.034,.036,.57+k*.028,.582+k*.028,.002),'celik_koyu') for k in range(8)]; T(cubuk((0,0,.8),(0,0,.99),.0095,12),'celik_koyu'); T(cubuk((0,0,.97),(0,0,1.03),.014,12),'celik_koyu'); T(kutu(-.015,.015,-.075,-.035,.40,.53,.008),'celik_koyu')
def ic(G,ust):
    # taban, tavan, yan kaplama
    G.ekle(kutu(-1.13,1.13,Y(1172),Y(470),.845,ZF,.004),'paspas'); G.ekle(kutu(-.95,.95,Y(1165),Y(552),2.325,2.352,.01),'tavan'); G.ekle(kutu(-1.13,1.13,Y(476),Y(470),ZF,1.80,.004),'ic_siyah')
    # sanziman tuneli ve arka yukseltilmis taban (sanziman, egzoz ve yaylar kabine girmez)
    G.ekle(uzat('Y',yuvarla([(-.36,.84),(-.29,1.10),(.31,1.10),(.40,.84)],.05,3),Y(562),Y(468),.01),'paspas')
    G.ekle(kutu(-.98,.98,-2.62,-1.25,.84,.902,.006),'paspas'); G.ekle(kutu(-.44,-.18,-1.25,-.44,.84,.875,.006),'paspas')
    for s in(-1,1): G.ekle(kutu(min(s*.45,s*.67),max(s*.45,s*.67),-2.0,-1.72,.89,1.01,.02,3),'ic_siyah')
    for s in(-1,1):
        f=yan(s); d1=ofset(ccw(yz(KAPI1)),-.03); d2=ofset(ccw(yz(KAPI2)),-.03); p=yz([(478,300),(545,217),(1166,217),(1176,265),(1186,350),(1187,503),(478,507)])
        G.ekle(levha(f,p,.015,.003,[d1,d2,ofset(ccw(yz(CAM3)),-.01)],[ZB],ust=-.095),'ic_plastik')
        # sutun percinleri
        for x,y in((716,300),(716,420),(940,300),(940,440),(1000,300),(1080,300),(1000,400),(1080,400),(1150,300)): G.civata(f(Y(x),Z(y),.095),(-s,0,-.2),.006)
        # rol kafesi
        for px in(592,718,930): a=f(Y(px),1.0,.14);b=f(Y(px),1.75,.13);c=f(Y(px),2.26,.13); G.ekle(boru([(a.x,a.y,ZF),b,c,(s*.80,Y(px),2.29),(0,Y(px),2.29)],.024,14,kosr=.10),'siyah'); [G.ekle(torna((s*x,Y(px),2.29),(s,0,0),[(.024,-.02),(.030,-.02),(.030,.02),(.024,.02)],16,kapali=True),'plastik') for x in(.35,.7)]; G.ekle(torna((a.x,a.y,ZF),(0,0,1),[(.05,0),(.05,.008),(.026,.012)],18),'siyah')
        G.ekle(boru([(s*.86,Y(560),2.28),(s*.86,Y(1150),2.28)],.022,12),'siyah')
        t=lambda px,z,d: f(Y(px),z,.10+d); G.ekle(boru([t(505,1.86,0),t(505,1.88,.05),t(530,2.14,.05),t(531,2.16,0)],.014,10,kosr=.03),'plastik')
        G.ekle(torna((s*.62,Y(850),2.326),(0,0,-1),[(.07,0),(.068,.02),(.055,.026),(0,.026)],24),'plastik'); [G.ekle(torna((s*.62,Y(850),2.301),(0,0,-1),[(r,0),(r+.004,.003),(r+.008,0)],24),'ic_siyah') for r in(.012,.028,.043)]
        G.ekle(kutu(s*.45-.09,s*.45+.09,Y(780)-.035,Y(780)+.035,2.30,2.328,.012),'plastik'); G.ekle(kutu(s*.45-.078,s*.45+.078,Y(780)-.026,Y(780)+.026,2.294,2.304,.006),'isik_ic')
    G.ekle(kutu(-.11,.11,Y(800)-.03,Y(800)+.03,2.30,2.328,.012),'plastik'); G.ekle(kutu(-.10,0,Y(800)-.022,Y(800)+.022,2.294,2.304,.005),'isik_ic_kirmizi'); G.ekle(kutu(0,.10,Y(800)-.022,Y(800)+.022,2.294,2.304,.005),'isik_ic')
    p=[(-1.09,1.095),(-1.09,1.6),(-.93,2.31),(.93,2.31),(1.09,1.6),(1.09,1.095)]; G.ekle(levha(fa,p,.012,.003,[ofset(ccw(ka(1)),-.02),ofset(ccw(ka(-1)),-.02)],[ZB-.03],ust=-.09),'ic_plastik')
    # ---- LCD on ekran: zirh plakasi + cerceve + goruntu
    G.ekle(levha(FC,[(-1.12,-.03),(1.12,-.03),(.93,.72),(-.93,.72)],.03,.003,ust=-.045),'ic_siyah')
    UP=V((0,-.62,.784)).normalized(); NN=V((0,.784,.62)).normalized()   # on cama paralel: ust yarisi zirh plakasina girmez
    F=lambda u,v,d=0: V((u,Y(506),1.815))+UP*v+NN*d
    # F: d arttikca kabinden uzaga
    ek=dik(-.90,.90,0,.375,.02); dis=[(-1.10,-.12),(1.10,-.12),(1.03,.25),(.90,.50),(-.90,.50),(-1.03,.25)]
    G.ekle(levha(F,dis,.05,.006,[ofset(ccw(ek),-.006)]),'ic_siyah'); G.ekle(levha(F,yuvarla(ofset(ccw(ek),-.042),.03,3),.03,.008,[ek],ust=.022),'ic_plastik')
    E=Parca('lcd_ekran',ust,F(0,.1875,0)); bm=bmesh.new(); bm.faces.new([bm.verts.new(F(u,v,.004)) for u,v in ccw(ek)]); bm.normal_update()
    if bm.faces[:][0].normal.y>0: bmesh.ops.reverse_faces(bm,faces=bm.faces)
    up=UP; E.ekle(bm,'ekran_lcd',lambda c:((c.x+.90)/1.80,(c-F(0,0,0)).dot(up)/.375)); E.bitir()
    n=-NN; 
    for u in[i*.2-.8 for i in range(9)]: [G.civata(F(u,v,-.0),n,.0065) for v in(.44,-.06)]
    for u in(-.965,.965): [G.civata(F(u,v,-.0),n,.0065) for v in(.02,.14,.26)]
    for i in range(5): G.ekle(torna(F(.70+i*.035,.397,-.022),n,[(.005,0),(.005,.003),(0,.005)],10),'led_yesil' if i<3 else 'led_kirmizi')
    for s in(-1,1): [G.ekle(torna(F(s*.925,v,-.022),n,[(.005,0),(.005,.003),(0,.005)],10),'led_yesil') for v in(.2,.225)]
    for i in range(5): [G.ekle(kutu(-.011,.011,-.004,.004,-.006,.006,.002),'plastik') if 0 else G.ekle(donustur(kutu(-.011,.011,-.008,.006,-.006,.006,.002),M.Translation(F(x0+i*.03,-.021,-.022))),'plastik') for x0 in(.40,.60)]
    yz_=lambda u,v,d=0:F(-.70+u,.397+v,d); G.ekle(yazi('LCD DISPLAY UNIT - ARMORED VISION',yz_,.013,.0006,ust=.0222),'logo')
    G.ekle(kutu(-.05,.03,Y(545),Y(533),2.22,2.29,.012),'plastik'); G.ekle(torna((-.01,Y(545),2.25),(0,-1,0),[(.018,0),(.018,.006),(0,.008)],16),'far_cam'); G.ekle(boru([(.03,Y(540),2.26),(.09,Y(548),2.23),(.10,Y(560),2.27),(.04,Y(575),2.30)],.005,8,yum=5),'kaucuk')
    # ---- torpido
    pr=[(Y(476),1.30),(Y(476),1.755),(Y(505),1.765),(Y(534),1.745),(Y(546),1.70),(Y(549),1.60),(Y(540),1.44),(Y(526),1.32)]; G.ekle(uzat('X',yuvarla(pr,.025,3),-1.09,1.09,.012,3),'ic_plastik')
    G.ekle(uzat('X',yuvarla([(Y(545),1.62),(Y(551.5),1.62),(Y(549.5),1.70),(Y(540),1.71)],.012,3),.44,1.07,.004),'ic_siyah') ; G.ekle(uzat('X',[(Y(549),1.592),(Y(550.6),1.592),(Y(550.6),1.600),(Y(549),1.600)],.44,1.07,0),'krom_koyu')
    # menfezler
    for x in(-1.0,.99,-.17,.405):
        F2=Duz((x,Y(550.5),1.66 if abs(x)<.9 else 1.62),(1,0,0),(0,.10,1),(0,-1,0)); h=.05 if abs(x)<.9 else .085; w=.045; G.ekle(levha(F2,dik(-w-.012,w+.012,-h-.012,h+.012,.012),.03,.004,[dik(-w,w,-h,h,.006)],ust=.008),'plastik'); G.ekle(levha(F2,dik(-w,w,-h,h),.003,0,ust=-.004),'fuga'); m=int(h/.0125)
        for k in range(-m+1,m): G.ekle(cokyuz([F2(-w,k*.0125*1.0,.006),F2(w,k*.0125,.006),F2(w,k*.0125+.002,.006),F2(-w,k*.0125+.002,.006)],[F2(-w,k*.0125-.005,-.004),F2(w,k*.0125-.005,-.004),F2(w,k*.0125-.003,-.004),F2(-w,k*.0125-.003,-.004)],0),'plastik')
        G.ekle(kutu(x-.004,x+.004,F2(0,0,-.012).y-.006,F2(0,0,0).y,F2.O.z-.012,F2.O.z+.012,.002),'plastik')
    # arma, isim plakasi, tutamak
    F2=Duz((.80,Y(552),1.69),(1,0,0),(0,.10,1),(0,-1,0)); G.ekle(levha(F2,[(.04,.055),(-.04,.055),(-.04,-.02),(-.027,-.045),(0,-.06),(.027,-.045),(.04,-.02)],.01,.002,ust=.004),'arma',ekr(F2,-.0465,.0465,-.0635,.0605)); G.ekle(levha(F2,dik(.075,.175,-.045,-.022,.004),.01,.002,ust=.004),'krom'); G.ekle(yazi('JANDARMA 156',lambda u,v,d=0:F2(.125+u,-.0335+v,d),.0115,.0006,ust=.0045),'ic_siyah')
    G.ekle(kutu(.50,1.05,Y(549),Y(542),1.36,1.545,.015,3),'ic_plastik'); G.ekle(kutu(.72,.83,Y(551),Y(548),1.49,1.52,.006),'ic_siyah')
    # gosterge
    gx=-.48; F3=Duz((gx,Y(552),1.655),(1,0,0),(0,.32,1),(0,-1,0)); G.ekle(levha(F3,dik(-.205,.205,-.095,.095,.03),.05,.006,[dik(-.19,.19,-.082,.082,.02)],ust=.012),'ic_plastik'); G.ekle(levha(F3,dik(-.193,.193,-.084,.084,.02),.004,0),'ekran_gosterge',ekr(F3,-.193,.193,-.084,.084))
    o=[(-.225,-.09),(-.225,.05),(-.17,.115),(0,.135),(.17,.115),(.225,.05),(.225,-.09)]; o=boru([(a,0,b) for a,b in o],.01) and o
    bm=bmesh.new(); R=[[bm.verts.new(F3(a*k,b*k,d)) for a,b in yuvarla([(-.225,-.09),(-.225,.055),(-.16,.118),(0,.132),(.16,.118),(.225,.055),(.225,-.09)],.03,3)[0:]] for k,d in((1.0,-.075),(1.03,-.072),(1.06,.02),(1.06,.10),(.98,.10),(.975,-.06))]
    for a,b in zip(R,R[1:]+R[:1]):
        for i in range(len(a)-1): bm.faces.new((a[i],a[i+1],b[i+1],b[i]))
    G.ekle(_nor2(bm),'ic_plastik')
    for ad,u in(('ibre_devir',-.193+.386*178/1024),('ibre_hiz',-.193+.386*846/1024)):
        v=.084-.168*250/448; c=F3(u,v,-.004); K=Parca(ad,ust,c); K.ekle(cokyuz([F3(u-.0028,v-.012,-.004),F3(u+.0028,v-.012,-.004),F3(u+.0008,v+.050,-.004),F3(u-.0008,v+.050,-.004)],[F3(u-.0028,v-.012,-.006),F3(u+.0028,v-.012,-.006),F3(u+.0008,v+.050,-.006),F3(u-.0008,v+.050,-.006)],0),'led_ibre'); K.ekle(torna(c,F3.N,[(.0085,0),(.0085,.005),(0,.006)],16),'ic_siyah'); K.bitir()
    # direksiyon
    c=V((gx,Y(577),1.535)); a=V((0,-math.cos(math.radians(24)),math.sin(math.radians(24)))); F4=Duz(c,(1,0,0),V((0,0,1))-a*a.z,a); D=Parca('direksiyon',ust,c)
    bm=boru([F4(.205*math.cos(t),.205*math.sin(t)*(.97)) for t in[i*math.pi/28 for i in range(56)]],.0175,14,kapali=True); D.ekle(bm,'deri')
    hb=yuvarla([(-.085,.055),(.085,.055),(.095,.0),(.06,-.075),(-.06,-.075),(-.095,0)],.03,4); D.ekle(cokyuz([F4(u*1.02,v*1.02,.035) for u,v in ccw(hb)],[F4(u,v,-.018) for u,v in ccw(hb)],.012,3),'ic_plastik')
    for s in(-1,1):
        D.ekle(cokyuz([F4(s*.075,.035,.02),F4(s*.196,.028,.008),F4(s*.196,-.022,.008),F4(s*.08,-.04,.02)],[F4(s*.075,.032,-.006),F4(s*.196,.024,-.008),F4(s*.196,-.018,-.008),F4(s*.08,-.035,-.006)],.006,3),'ic_plastik'); D.ekle(cokyuz([F4(s*.03,-.06,.018),F4(s*.066,-.055,.018),F4(s*.085,-.184,.006),F4(s*.05,-.194,.006)],[F4(s*.032,-.06,-.004),F4(s*.063,-.055,-.004),F4(s*.08,-.184,-.008),F4(s*.053,-.194,-.008)],.005,3),'ic_plastik')
        for i in range(2):
            for j in range(2): D.ekle(levha(F4,dik(s*.135-.018+i*.02,s*.135-.001+i*.02,-.012+j*.018,.004+j*.018,.003),.01,.002,ust=.012),'ic_siyah')
    D.ekle(yazi('BMC',F4,.034,.003,'C:/Windows/Fonts/impact.ttf',ust=.017),'krom'); D.bitir(); G.ekle(cubuk(c-a*.03,c-a*.42,.036,18),'ic_plastik'); G.ekle(cokyuz([c-a*.05+V((x,0,z)) for x,z in((-.06,-.05),(.06,-.05),(.06,.05),(-.06,.05))],[c-a*.25+V((x,0,z)) for x,z in((-.08,-.07),(.08,-.07),(.08,.06),(-.08,.06))],.015,3),'ic_plastik')
    for s in(-1,1): G.ekle(cubuk(c-a*.09,c-a*.07+V((s*.17,.0,.035)),.007,10),'plastik'); G.ekle(cubuk(c-a*.07+V((s*.13,.0,.027)),c-a*.07+V((s*.18,.0,.037)),.011,12),'plastik')
    for x,w in((-.60,.045),(-.42,.065),(-.26,.04)): G.ekle(cokyuz([(x-w,Y(506),1.0),(x+w,Y(506),1.0),(x+w,Y(499),1.10),(x-w,Y(499),1.10)],[(x-w,Y(504),1.0),(x+w,Y(504),1.0),(x+w,Y(497),1.11),(x-w,Y(497),1.11)],.005),'kaucuk'); G.ekle(cubuk((x,Y(500),1.06),(x,Y(484),1.32),.011,8),'siyah')
    # ---- orta panel
    x0,x1=-.10,.42; F5=Duz((.16,Y(556),1.52),(1,0,0),(0,.13,1),(0,-1,0)); G.ekle(cokyuz([(x0,Y(500),1.18),(x1,Y(500),1.18),(x1,Y(561),1.18),(x0,Y(561),1.18)],[(x0,Y(500),1.76),(x1,Y(500),1.76),(x1,Y(546),1.76),(x0,Y(546),1.76)],.018,3),'ic_plastik')
    F5=Duz((.16,Y(553.7),1.47),(1,0,0),(0,(Y(546)-Y(561)),.58),(0,-1,0)); q=lambda a,b,c,d,u,m,uv=None,r=.006: G.ekle(levha(F5,dik(a,b,c,d,r),.02,.003,ust=u),m,uv)
    q(-.115,.235,.135,.262,.008,'plastik'); q(-.105,.225,.145,.252,.011,'ekran_panel',ekr(F5,-.105,.225,.145,.252),.003)
    tb=lambda i,j: (lambda a,b,c,d:(lambda cc:((i%8+((cc-F5.O).dot(F5.U)-a)/(b-a))/8,1-(i//8+1-((cc-F5.O).dot(F5.V)-c)/(d-c))/4)))
    def tus(i,cx,cy,w,h): q(cx-w,cx+w,cy-h,cy+h,.013,'tuslar',tb(i,0)(cx-w,cx+w,cy-h,cy+h),.003)
    q(-.115,.235,.066,.124,.006,'ic_siyah')
    for i in range(7): cx=-.09+i*.05; G.ekle(kutu(cx-.013,cx+.013,F5(0,.095).y-.022,F5(0,.095).y,F5(0,.075).z,F5(0,.116).z,.005),'dugme_turuncu' if i in(3,) else 'dugme_kirmizi' if i==5 else 'plastik')
    q(-.115,.235,-.018,.056,.004,'ic_siyah')
    for i in range(3): cp=F5(-.065+i*.125,.019,-.004); G.ekle(torna(cp,F5.N,[(.033,0),(.033,.006),(.024,.009),(.022,.028),(.018,.031),(0,.031)],26),'plastik'); G.ekle(torna(cp,F5.N,[(.0335,.004),(.036,.004),(.036,.008),(.0335,.008)],26,kapali=True),['krom','isik_halka','krom'][i]); G.ekle(donustur(kutu(-.0015,.0015,-.002,.0,.006,.018,0),M.Translation(cp+F5.N*.0315)),'logo')
    q(-.115,.235,-.073,-.03,.006,'ic_siyah'); [tus(i,-.0975+i*.045,-.0515,.019,.018) for i in range(8)]
    q(-.115,.235,-.132,-.088,.006,'ic_siyah'); [tus(8+i,-.0975+i*.045,-.110,.019,.018) for i in range(5)]; G.ekle(torna(F5(.16,-.110,-.006),F5.N,[(.02,0),(.018,.02),(0,.022)],22),'plastik'); G.ekle(torna(F5(.21,-.110,-.006),F5.N,[(.013,0),(.012,.012),(0,.013)],18),'krom')
    for x,z in((-.17,.0),(-.17,-.08)): G.ekle(torna(F5(x,z,-.004),F5.N,[(.03,0),(.03,.006),(.024,.008),(.012,.008),(.012,.02),(0,.02)],22),'plastik')
    # ustteki telsiz
    F6=Duz((.17,Y(541),1.83),(1,0,0),(0,.12,1),(0,-1,0)); G.ekle(kutu(-.02,.36,Y(540),Y(508),1.785,1.875,.012,3),'plastik'); G.ekle(levha(F6,dik(-.185,.185,-.043,.043,.012),.02,.005,ust=.01),'ic_siyah'); G.ekle(levha(F6,dik(-.075,.06,-.022,.033,.004),.01,.002,ust=.0125),'ekran_telsiz',ekr(F6,-.075,.06,-.022,.033)); G.ekle(torna(F6(-.135,.005,-.01),F6.N,[(.024,0),(.022,.018),(0,.02)],22),'plastik')
    for i in range(4): G.ekle(levha(F6,dik(-.075+i*.035,-.047+i*.035,-.037,-.027,.002),.01,.001,ust=.014),'plastik')
    for i in range(8): G.ekle(levha(F6,dik(.085,.17,-.032+i*.009,-.028+i*.009),.004,.0005,ust=.0125),'plastik')
    for s in(-1,1): G.ekle(kutu(.17+s*.195-.004,.17+s*.195+.004,Y(535),Y(515),1.755,1.86,.003),'siyah'); G.civata((.17+s*.199,Y(525),1.83),(s,0,0),.007)
    # el mikrofonu
    F7=Duz((-.17,Y(557),1.60),(1,0,0),(0,.12,1),(0,-1,0)); G.ekle(levha(F7,yuvarla([(-.032,.05),(.032,.05),(.034,.0),(.022,-.055),(-.022,-.055),(-.034,.0)],.012,4),.035,.010,ust=.018),'plastik'); [G.ekle(levha(F7,dik(-.02,.02,.008+k*.008,.011+k*.008),.004,.0005,ust=.0195),'ic_siyah') for k in range(5)]; G.ekle(kutu(-.205,-.198,Y(558),Y(551),1.58,1.63,.003),'plastik')
    telsiz_kablo(G,(-.17,Y(559),1.545),(.0,Y(546),1.80),.22)
    # tablet
    TB=M.Translation((.50,Y(576),1.555))@M.Rotation(math.radians(-16),4,'Z')@M.Rotation(math.radians(-8),4,'X'); G.ekle(donustur(kutu(-.155,.155,0,.024,-.10,.10,.014,3),TB),'plastik'); [G.ekle(donustur(kutu(sx*.142-.018,sx*.142+.018,-.004,.028,sz*.087-.018,sz*.087+.018,.008,3),TB),'kaucuk') for sx in(-1,1) for sz in(-1,1)]
    bm=bmesh.new(); bm.faces.new([bm.verts.new((u,-.0012,v)) for u,v in((-.135,-.078),(.135,-.078),(.135,.086),(-.135,.086))]); ti=(TB).inverted(); G.ekle(donustur(bm,TB),'ekran_tablet',lambda c:(((ti@c).x+.135)/.27,((ti@c).z+.078)/.164)); [G.ekle(donustur(silindir((-.08+i*.027,0,-.0885),(0,-1,0),.006,.003,10),TB),'ic_siyah') for i in range(7)]
    G.ekle(boru([(.52,Y(573),1.58),(.50,Y(560),1.55),(.44,Y(550),1.52)],.014,10,yum=4),'siyah')
    c=V((.455,Y(552),1.42)); G.ekle(torna(c,(0,-1,.1),[(.03,0),(.03,.02),(.012,.022),(.012,.032)],20),'sari'); G.ekle(torna(c+V((0,-.03,.003)),(0,-1,.1),[(.012,0),(.026,.004),(.026,.016),(.018,.024),(0,.025)],22),'kirmizi')
    # ---- orta konsol
    G.ekle(cokyuz([(-.07,Y(690),ZF),(.36,Y(690),ZF),(.36,Y(545),ZF),(-.07,Y(545),ZF)],[(-.05,Y(690),1.13),(.34,Y(690),1.13),(.37,Y(553),1.22),(-.07,Y(553),1.22)],.02,3),'ic_plastik'); zz=lambda px:1.13+(690-px)/137*.09
    G.ekle(kutu(.0,.16,Y(615),Y(562),zz(590)-.02,zz(590)+.014,.008),'ic_siyah'); c=(.07,Y(588),zz(588)); G.ekle(cokyuz([(c[0]-.045,c[1]-.06,c[2]),(c[0]+.045,c[1]-.06,c[2]),(c[0]+.045,c[1]+.06,c[2]),(c[0]-.045,c[1]+.06,c[2])],[(c[0]-.014,c[1]-.02,c[2]+.09),(c[0]+.014,c[1]-.02,c[2]+.09),(c[0]+.014,c[1]+.01,c[2]+.09),(c[0]-.014,c[1]+.01,c[2]+.09)],.01,3),'deri'); G.ekle(cubuk((c[0],c[1],c[2]+.07),(c[0],c[1]-.02,c[2]+.15),.009,10),'krom'); G.ekle(don(kutu(c[0]-.026,c[0]+.026,c[1]-.055,c[1]+.02,c[2]+.13,c[2]+.215,.022,5),c,'X',8),'deri')
    c=(-.12,Y(596),1.02); G.ekle(torna(c,(0,0,1),[(.05,-.12),(.045,0),(.03,.04),(.012,.06),(.009,.17),(.0,.17)],18),'kaucuk'); G.ekle(kure((c[0],c[1],c[2]+.185),.026,(1,1,1.15)),'plastik')
    for x in(.23,.31):
        c=(x-.0,Y(600),zz(600)); G.ekle(torna(c,(0,0,1),[(.033,-.05),(.037,-.05),(.037,.008),(.042,.010),(.042,.013),(.033,.013)],26,kapali=True),'plastik'); G.ekle(silindir((x,c[1],c[2]-.02),(0,0,1),.034,.003,22),'ic_siyah')
    yast(G,-.04,.33,Y(690),Y(630),1.12,1.24,.03,'deri')
    # ---- koltuklar
    koltuk(G,-.50,682,cep=True); koltuk(G,.62,682,cep=True)
    for x in(-.565,.565): koltuk(G,x,905,g=.56)
    koltuk(G,0,905,orta=True,g=.50); G.ekle(kutu(-1.0,1.0,Y(905),Y(812),ZF,1.12,.012),'ic_plastik')
    for x in(-.52,.52):
        F2=Duz((x,Y(811.5),1.0),(1,0,0),(0,0,1),(0,1,0)); G.ekle(levha(F2,dik(-.07,.07,-.05,.05,.008),.008,.002,ust=.004),'plastik'); [G.ekle(levha(F2,dik(-.055,.055,-.036+k*.014,-.030+k*.014),.004,0,ust=.0045),'fuga') for k in range(6)]
    tufek(G,-.27,860); tufek(G,.27,860)
    for x in(-.27,.27): G.ekle(kutu(x-.045,x+.045,Y(893),Y(862),1.0,1.035,.008),'siyah'); G.ekle(kutu(x-.04,x+.04,Y(884),Y(866),1.55,1.58,.008),'kaucuk')
    # orta kutu, yangin tupu, el telsizi
    G.ekle(uzat('Z',dik(-.23,.23,Y(792),Y(745),.02),ZF,1.02,.008),'ic_plastik'); G.ekle(kutu(-.20,.20,Y(788),Y(749),1.0,1.024,.004),'fuga'); c=(.36,Y(770),1.0); G.ekle(torna((c[0]-.16+.16,c[1]-.18,.935),(0,1,0),[(0,0),(.05,.004),(.066,.03),(.066,.29),(.05,.33),(.02,.345),(.02,.37),(0,.37)],26),'kirmizi'); G.ekle(torna((c[0],c[1]-.02,.935),(0,1,0),[(.0665,0),(.0672,0),(.0672,.11),(.0665,.11)],26,kapali=True),'etiket'); G.ekle(kutu(c[0]-.014,c[0]+.014,c[1]+.18,c[1]+.26,.93,.965,.006),'siyah'); G.ekle(boru([(c[0],c[1]+.2,.95),(c[0]+.06,c[1]+.22,.98),(c[0]+.085,c[1]+.1,.95),(c[0]+.08,c[1]-.05,.93)],.009,10,yum=5),'kaucuk'); [G.ekle(torna((c[0],c[1]+t,.935),(0,1,0),[(.066,0),(.070,0),(.070,.02),(.066,.02)],24,kapali=True),'siyah') for t in(-.12,.09)]; G.ekle(kutu(c[0]-.05,c[0]+.05,c[1]-.14,c[1]+.12,ZF,.885,.004),'siyah')
    c=V((-.32,Y(808),1.12)); G.ekle(kutu(c.x-.028,c.x+.028,c.y-.0,c.y+.035,c.z-.05,c.z+.05,.012,3),'plastik'); G.ekle(kutu(c.x-.014,c.x+.014,c.y+.034,c.y+.038,c.z+.01,c.z+.03,.001),'krom'); telsiz_kablo(G,(c.x,c.y+.02,c.z-.05),(c.x+.12,c.y,.98),.16,.011,18)
    for x,px in((-.50,560),(.70,560),(-.68,775),(.68,775)): G.ekle(kutu(x-.27,x+.27,Y(px+42),Y(px-32),ZF,ZF+.012,.006),'kaucuk'); [G.ekle(kutu(x-.23+k*.05,x-.21+k*.05,Y(px+38),Y(px-28),ZF+.01,ZF+.02,.004),'kaucuk') for k in range(10)]
    # bolme kafesi ve arka yuk
    f2=lambda u,v,d=0:V((u,Y(928)-d,v)); kafes(G,f2,yuvarla([(-.98,1.32),(-1.0,1.7),(-.80,2.27),(.80,2.27),(1.0,1.7),(.98,1.32)],.05,4),.052,.052,.003,.011,'siyah')
    for s in(-1,1):
        G.ekle(kutu(*sorted((s*.66,s*1.08)),Y(1150),Y(950),ZF,1.22,.012),'ic_plastik'); yast(G,*sorted((s*.68,s*1.07)),Y(1148),Y(952),1.22,1.29,.025,'deri')
        x=s*.42; yy=Y(965); m='haki' if s>0 else 'kumas'; yast(G,x-.17,x+.17,yy-.13,yy+.12,1.30,1.88,.07,m); yast(G,x-.13,x+.13,yy-.20,yy-.10,1.34,1.62,.04,m); yast(G,x-.15,x+.15,yy-.14,yy+.10,1.84,1.95,.045,m); [G.ekle(kutu(x+k-.014,x+k+.014,yy+.118,yy+.128,1.4,1.85,.002),'kayis') for k in(-.09,.09)]; G.ekle(kutu(x-.2,x+.2,yy-.18,yy+.14,ZF,1.30,.02),'siyah')
