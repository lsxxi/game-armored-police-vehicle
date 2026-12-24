"""Dis govde: yan paneller, kapilar, burun, kaput, tavan, arka duvar."""
from kit import *
ZB=Z(344); ZT=Z(212)
def W(y,z):
    px=662-y/S; wb=1.225 if px>440 else 1.225-(440-px)/250*.095
    if z>=ZB: return wb-(z-ZB)/(ZT-ZB)*.24
    return wb+(ZB-z)*.012
def yan(s): return lambda y,z,d=0: V((s*(W(y,z)-d),y,z))
def yanN(s,z): return V((s,0,.353 if z>ZB else -.012)).normalized()
def uv_yan(s):
    def f(c):
        u=((662-c.y/S)-80)/1180; return (u if s<0 else 1-u, 1-((673-c.z/S)-180)/340)
    return f
def uv_kaput(c): return ((1.3-c.x)/2.6,((662-c.y/S)-130)/315)
def uv_arka(c): return ((c.x+1.3)/2.6,(c.z-.9)/1.65)
YB=['','boya_sag','boya_sol']   # s=1 / s=-1
def p1(l): return [(x/2+80,y/2+80) for x,y in l]
def p2(l): return [(x/2+680,y/2+80) for x,y in l]
KAPI1=[(495,325),(542,230),(556,221),(697,217),(704,224),(704,415),(650,503),(503,505),(495,498)]
KAPI2=[(731,223),(738,217),(917,216),(925,223),(926,382),(857,503),(738,503),(731,496)]
CAM1=[(573,247),(670,242),(670,291),(607,314),(557,314),(555,278)]
CAM2=[(764,241),(891,241),(891,283),(830,306),(764,306)]
CAM3=[(980,234),(1102,234),(1102,259),(1047,268),(980,268)]
O_f=[(183,471),(222,405),(250,397),(385,390),(402,397),(471,508)]; M_f=[(188,471),(229,412),(254,405),(383,398),(396,404),(462,508)]; I_f=[(207,471),(238,430),(262,422),(376,419),(388,427),(441,508)]
O_r=[(857,508),(920,397),(936,389),(1084,385),(1104,393),(1146,470)]; M_r=[(867,508),(927,404),(940,397),(1080,393),(1097,400),(1138,470)]; I_r=[(895,508),(942,428),(956,420),(1073,417),(1087,425),(1119,470)]
def cerceve_cam(P,f,g,N,ax=.036,ay=.031,ic=True,cam='cam_zirhli',b1=.036,b2=.068,ciz=True):
    """civatali zirh cami: taban sac, cikinti cerceve, cam, kafes. g: metre cokgen"""
    g=ccw(g); o1=ofset(g,-b1); o2=ofset(g,-b2)
    P.ekle(levha(f,yuvarla(o2,.018,3),.012,.003,[g],ust=.007),'boya')
    P.ekle(levha(f,yuvarla(o1,.006,2),.05,.006,[g],ust=.034),'boya')
    P.ekle(levha(f,ofset(g,-.012),.032,0,ust=-.006),cam)
    if ciz: kafes(P,f,ofset(g,-.004),ax,ay,.0021,0,'boya',ust=.018)
    om=ofset(g,-(b1+b2)/2)
    for i in range(len(om)):
        a,b=V(om[i]),V(om[(i+1)%len(om)]); L=(b-a).length; n=max(1,round(L/.2))
        for k in range(n):
            q=a+(b-a)*((k+.5)/n if n>1 else .5)
            P.civata(f(q.x,q.y,-.007),N(q.y),.0065)
    P.ekle(levha(f,ofset(g,-.010),.080,.002,[ofset(g,.003)],ust=-.018),'ic_siyah')
    if ic: P.ekle(levha(f,o1,.02,.004,[g],ust=-.075),'ic_siyah')
def mentese(PA,PB,f,N,py,y0,s):
    """kapi kenarinda iki kanatli zirh mentesesi. PA govde, PB kapi"""
    z=Z(py); y=Y(y0); h=.05
    for P,yon_ in((PA,1),(PB,-1)):
        w=.105 if yon_>0 else .125
        pl=[(y+yon_*.012,z-h),(y+yon_*w*.7,z-h),(y+yon_*w,z-h*.6),(y+yon_*w,z+h*.6),(y+yon_*w*.7,z+h),(y+yon_*.012,z+h)]
        P.ekle(levha(f,pl,.02,.004,ust=.018),'boya')
        for a,b in((.045,-.026),(.045,.026),(.085,0)): P.percin(f(y+yon_*a,z+b,-.018),N(z),.0075)
        for dz in((-.036,) if yon_>0 else (.012,)):
            c=f(y,z,-.02); P.ekle(silindir(c+V((0,0,dz-.012 if yon_>0 else dz-.02)),(0,0,1),.014,.034,12,.002),'boya')
    c=f(y,z,-.02); PA.ekle(silindir(c+V((0,0,-.052)),(0,0,1),.0075,.1,10),'civata')
def kol(P,f,x0,x1,py,s):
    """gomme kapi kolu"""
    z=Z(py); ya,yb=Y(x0),Y(x1); ym=(ya+yb)/2
    P.ekle(torna(f(ym,z,-.0035),yanN(s,z),[(.075,0),(.073,.0035),(.066,.0035),(.055,-.0),(0,-.001)],28),'boya')
    a=lambda y,d,dz=0: f(y,z+dz,-d)
    P.ekle(cokyuz([a(ya,.004,-.017),a(yb,.004,-.022),a(yb,.004,.022),a(ya,.004,.017)],[a(ya-.006,.036,-.014),a(yb+.006,.042,-.018),a(yb+.006,.042,.018),a(ya-.006,.036,.014)],.007,3),'plastik')
    P.ekle(silindir(a(yb+.028,.04),(s,0,0),.011,.004,16),'krom')
    P.ekle(kutu(*sorted((a(yb+.028,.044).x,a(yb+.028,.0455).x)),yb+.027,yb+.029,z-.006,z+.006,0),'ic_siyah')
def tutamak(P,f,px,p0,p1_,s,mt='boya'):
    a,b=Z(p1_),Z(p0); y=Y(px); P.ekle(boru([f(y,a,0),f(y,a+.02,-.05),f(y,b-.02,-.05),f(y,b,0)],.011,10,kosr=.03),mt)
    for z in(a,b): P.ekle(silindir(f(y,z,.002),yanN(s,z),.021,.008,14,.002),mt)
def yan_govde(G):
    for s in(-1,1):
        f=yan(s); N=lambda z:yanN(s,z); b=YB[s]; uv=uv_yan(s); d1=yuvarla(yz(KAPI1),.02,3); d2=yuvarla(yz(KAPI2),.02,3)
        kab=[(440,331),(452,330),(547,212),(1172,212),(1180,265),(1192,350),(1193,468),(1138,470),(1097,400),(1080,393),(940,397),(927,404),(867,508),(462,508),(440,472)]
        on=[(440,331),(437,333),(430,351),(245,368),(192,374),(187,422),(183,471),(188,471),(229,412),(254,405),(383,398),(396,404),(440,472)]
        G.ekle(levha(f,yz(kab),.035,.004,[d1,d2,yz(CAM3)],[ZB]),b,uv); G.ekle(levha(f,yz(on),.02,.002),b,uv)
        # kapi soveleri
        for d in(d1,d2):
            G.ekle(levha(f,ofset(ccw(d),-.05),.05,.006,[ofset(ccw(d),.028)],[ZB],ust=-.062),'ic_siyah')
            G.ekle(boru([f(*q,.05) for q in ofset(ccw(d),.014)],.011,6,kapali=True),'kaucuk')
        cerceve_cam(G,f,yz(CAM3),N)
        for l in(p1([(847,-1)][:0]),p2([(25,295),(73,287),(25,497),(25,552),(25,642),(507,283),(620,493),(737,492),(855,492),(968,490),(515,548),(622,547),(973,545),(973,752)]),[(478,340),(478,400),(478,432),(478,492),(716,340),(716,398),(716,436),(716,495),(590,215.5),(650,215),(935,340)]):
            for x,y in l: G.percin(f(Y(x),Z(y)),N(Z(y)))
        for x,y,w,h in((986,290,31,29),(1070,284,31,30)):
            G.ekle(levha(f,dik(Y(x+w),Y(x),Z(y+h),Z(y),.008),.012,.003,ust=.009),'boya')
            for a in(.18,.82):
                for c in(.18,.82): G.percin(f(Y(x+w*a),Z(y+h*c),-.009),N(Z(y)),.007)
        tutamak(G,f,716,243,335,s); tutamak(G,f,937,241,331,s)
        # yakit kapagi
        q=dik(Y(1159),Y(1123),Z(410),Z(375),.012); G.ekle(levha(f,ofset(ccw(q),-.008),.004,.001,[q],ust=.001),'fuga'); G.ekle(levha(f,q,.012,.003,ust=.007),'boya')
        G.ekle(silindir(f(Y(1153),Z(393),-.007),N(1),.009,.004,14,.001),'krom')
        # camurluklar
        for O,Mm,I in((O_f,M_f,I_f),(O_r,M_r,I_r)):
            bm=bmesh.new(); R=[]
            R.append([bm.verts.new(f(Y(x),Z(y),.004)) for x,y in O]); R.append([bm.verts.new((s*1.318,Y(x),Z(y))) for x,y in Mm])
            R.append([bm.verts.new((s*1.325,Y(x),Z(y))) for x,y in I]); R.append([bm.verts.new((s*1.16,Y(x),Z(y))) for x,y in I]); R.append([bm.verts.new((s*1.16,Y(x),Z(y))) for x,y in O])
            for i in range(5):
                for j in range(5): bm.faces.new((R[i][j],R[i][j+1],R[(i+1)%5][j+1],R[(i+1)%5][j]))
            for j in(0,5): bm.faces.new([r[j] for r in R])
            G.ekle(pahla(_nor2(bm),.009,3,25),'boya')
            for (x0,y0),(x1,y1),n in[(I[i],I[i+1],m) for i,m in((0,1),(1,0),(2,3),(3,0),(4,3))]:
                o0,o1=(Mm[I.index((x0,y0))],Mm[I.index((x1,y1))])
                for k in range(n):
                    t=(k+.5)/n; X=(x0+(x1-x0)*t)*.45+(o0[0]+(o1[0]-o0[0])*t)*.55; Yy=(y0+(y1-y0)*t)*.45+(o0[1]+(o1[1]-o0[1])*t)*.55
                    G.percin((s*1.3205,Y(X),Z(Yy)),(s,0,0),.0095)
            # davlumbaz
            ip=[(x,y) for x,y in O]; ic=[(s*.62,Y(x),Z(y)) for x,y in ip]; di=[(s*1.2,Y(x),Z(y)) for x,y in ip]
            bm=bmesh.new(); A=[bm.verts.new(q) for q in ic]; B=[bm.verts.new(q) for q in di]
            for i in range(5): bm.faces.new((A[i],A[i+1],B[i+1],B[i]))
            bm.faces.new(A[::-1])
            for q in bm.faces: q.normal_flip() if (q.normal.dot(V((s*1.0,Y(sum(x for x,_ in I)/6),Z(560)))-q.calc_center_median())<0) else None
            G.ekle(cift(bm),'alt_siyah')
        # yan menfez
        v=[(423,366),(459,366),(461,369),(461,398),(457,404),(434,404),(421,381)]; G.ekle(levha(f,yuvarla(yz(v),.008,2),.02,.004,[ofset(ccw(yz(v)),.013)],ust=.012),'plastik')
        G.ekle(levha(f,ofset(ccw(yz(v)),.012),.006,0,ust=.003),'ic_siyah')
        for k in range(6):
            y=374+k*4.7; x=425+max(0,(y-381))*.55; G.ekle(cubuk(f(Y(x),Z(y),-.006),f(Y(458),Z(y),-.006),.0048,6),'plastik')
        # yan sinyal
        G.ekle(levha(f,dik(Y(238),Y(213),Z(394),Z(384),.008),.02,.004,ust=.014),'plastik'); G.ekle(levha(f,dik(Y(236),Y(215),Z(392.5),Z(385.5),.006),.01,.004,ust=.026),'isik_sinyal_'+('sag' if s>0 else 'sol'))
        # marspiyel
        G.ekle(cokyuz([(s*1.05,Y(478),Z(546)),(s*1.05,Y(866),Z(546)),(s*1.17,Y(866),Z(546)),(s*1.17,Y(478),Z(546))],[(s*1.05,Y(462),Z(507)),(s*1.05,Y(872),Z(507)),(s*1.222,Y(872),Z(507)),(s*1.222,Y(462),Z(507))],.006),'siyah')
        for x in(482,545,608,671,700,770,832,858): G.percin((s*1.212,Y(x),Z(515)),(s,0,-.25),.0085,'siyah')
        # basamak
        X=s*1.27; G.ekle(boru([(s*1.13,Y(482),Z(530)),(X,Y(482),Z(536)),(X,Y(484),Z(561)),(X,Y(864),Z(558)),(X,Y(866),Z(533)),(s*1.13,Y(866),Z(528))],.021,12,kosr=.06),'siyah')
        G.ekle(boru([(s*1.13,Y(672),Z(528)),(X-s*.03,Y(672),Z(534)),(X-s*.03,Y(672),Z(556))],.019,10,kosr=.05),'siyah')
        for a,c in((508,652),(696,840)):
            G.ekle(kutu(*sorted((s*1.245,s*1.375)),Y(c),Y(a),Z(557.5),Z(552),.004),'baklava'); 
            for e in(a,c): G.ekle(kutu(*sorted((s*1.25,s*1.37)),Y(e)-.004,Y(e)+.004,Z(562),Z(552),.002),'siyah')
        G.ekle(boru([(X,Y(500),Z(560)),(s*1.38,Y(506),Z(558)),(s*1.38,Y(844),Z(555.5)),(X,Y(850),Z(558))],.014,8,kosr=.04),'siyah')
        # paspas (camurluk lastigi)
        for a,c,x0 in((444,516,1.0),(1128,508,1.0)):
            G.ekle(kabuk_kutu([(s*x0,Y(a),Z(c)),(s*1.3,Y(a),Z(c)),(s*1.3,Y(a+22),Z(c+80)),(s*x0,Y(a+18),Z(c+80))],(0,-.008,0)),'kaucuk')
def _nor2(bm): bmesh.ops.recalc_face_normals(bm,faces=bm.faces); return bm
def cift(bm): return bm
def kabuk_kutu(p,k): return cokyuz(p,[V(q)+V(k) for q in p],.002,1)
def kapi(ad,G,ust,s,P,C,percin,on):
    f=yan(s); N=lambda z:yanN(s,z); d=yuvarla(yz(P),.02,3); y0=max(q[0] for q in yz(P)); org=(s*1.226,y0+.002,1.5)
    K=Parca(ad,ust,org); g=ofset(ccw(d),.006)
    K.ekle(levha(f,g,.05,.004,[yz(C)],[ZB]),YB[s],uv_yan(s)); cerceve_cam(K,f,yz(C),N)
    K.ekle(levha(f,ofset(ccw(d),.034),.03,.006,[ofset(ccw(yz(C)),-.012)],[ZB],ust=-.05),'ic_siyah')
    K.ekle(boru([f(*q,.052) for q in ofset(ccw(d),.03)],.009,6,kapali=True),'kaucuk')
    for x,y in percin: K.percin(f(Y(x),Z(y)),N(Z(y)))
    # ic doseme: cep, kolcak, kol, pencere kolu
    xs=[q[0] for q in P]; a,b=min(xs),max(xs); w=b-a; k=(495 if on else 731)
    al=[(k+22,350),(k+w-22,350),(k+w-22,402),(k+w-62,470),(k+22,470)]; K.ekle(levha(f,yuvarla(yz(al),.03,4),.03,.008,ust=-.082),'ic_plastik')
    q=lambda x,y,d: f(Y(x),Z(y),d)
    K.ekle(cokyuz([q(k+60,392,.10),q(k+w-34,386,.10),q(k+w-34,398,.10),q(k+60,404,.10)],[q(k+64,392,.175),q(k+w-38,386,.175),q(k+w-38,397,.165),q(k+64,403,.165)],.012,3),'deri')
    K.ekle(cokyuz([q(k+30,430,.10),q(k+w-80,430,.10),q(k+w-84,462,.10),q(k+30,462,.10)],[q(k+32,428,.17),q(k+w-82,428,.17),q(k+w-86,460,.155),q(k+32,460,.155)],.012,3),'ic_plastik')
    K.ekle(boru([q(k+w-60,358,.10),q(k+w-58,358,.15),q(k+w-34,374,.15),q(k+w-32,376,.10)],.012,10,kosr=.02),'ic_plastik')
    K.ekle(levha(f,dik(Y(k+72),Y(k+36),Z(374),Z(357),.012),.02,.005,ust=-.10),'ic_siyah'); K.ekle(cokyuz([q(k+40,362,.12),q(k+66,363,.12),q(k+66,369,.12),q(k+40,370,.12)],[q(k+42,363,.133),q(k+64,364,.133),q(k+64,368,.133),q(k+42,369,.133)],.004,2),'krom')
    c=q(k+92,376,.112); K.ekle(silindir(c,(-s,0,0),.026,.02,18,.004),'ic_siyah'); K.ekle(boru([c+V((-s*.022,0,0)),c+V((-s*.03,-.05,-.075))],.0085,8),'ic_siyah'); K.ekle(silindir(c+V((-s*.026,-.05,-.075)),(-s,0,0),.012,.045,12,.003),'ic_siyah')
    if on: K.ekle(torna(q(k+100,448,.17),(-s,0,0),[(.075,0),(.075,.006),(.066,.008),(.02,.004),(0,.006)],24),'ic_siyah')
    for l in range(10):
        t=l/10; o=ofset(ccw(yz(C)),-.03); i=int(t*len(o)); K.civata(f(*o[i%len(o)],.097),(-s,0,-.2),.005)
    mentese(G,K,f,N,366,k,s); mentese(G,K,f,N,468,k,s)
    kol(K,f,*((636,685,373) if on else (857,908,370)),s)
    if on: ayna_kolu(K,s)
    return K.bitir()
def ayna_kolu(K,s):
    """buyuk yan ayna: gorselde kapiya bagli"""
    c=V((s*1.40,Y(541),Z(307))); f=yan(s)
    pts=lambda k,y: [(c.x+s*k*x,y,c.z+k*z) for x,z in yuvarla([(-.095,-.165),(.095,-.16),(.102,.15),(.085,.168),(-.08,.168),(-.10,.15)],.03,4)]
    bm=bmesh.new(); R=[[bm.verts.new(p) for p in pts(k,c.y+d)] for k,d in((.72,.07),(.93,.055),(1,.03),(1,-.02),(.965,-.028),(.93,-.026),(.93,-.018))]; n=len(R[0])
    for a,b in zip(R,R[1:]):
        for i in range(n): bm.faces.new((a[i],a[(i+1)%n],b[(i+1)%n],b[i]))
    bm.faces.new(R[0]);bm.faces.new(R[-1]); K.ekle(_nor2(bm),'plastik')
    bm=bmesh.new(); bm.faces.new([bm.verts.new(p) for p in pts(.93,c.y-.0185)]); _nor2(bm)
    if bm.faces[:][0].normal.y>0: bmesh.ops.reverse_faces(bm,faces=bm.faces)
    zz=lambda q:(( (q.x-c.x)/.18+.5),((q.z-c.z)/.32+.5)); K.ekle(bm,'ayna_'+('sag' if s>0 else 'sol'),zz)
    a=f(Y(531),Z(371),0); K.ekle(kutu(*sorted((a.x-s*.01,a.x+s*.055)),a.y-.03,a.y+.045,a.z-.055,a.z+.06,.008),'plastik')
    K.ekle(boru([a+V((s*.04,0,.03)),a+V((s*.12,0,.03)),(c.x,c.y+.05,a.z+.03),(c.x,c.y+.05,c.z)],.013,10,kosr=.035),'plastik'); K.ekle(boru([a+V((s*.04,0,-.03)),(c.x,c.y+.05,a.z-.03),(c.x,c.y+.05,c.z-.1)],.011,10,kosr=.05),'plastik')
    K.ekle(torna((c.x,c.y+.03,c.z+.02),(0,1,0),[(.04,0),(.04,.03),(.028,.055),(0,.055)],18),'plastik')
def tavan(G):
    alt=[(-.985,Y(547),ZT),(-.985,Y(1172),ZT),(.985,Y(1172),ZT),(.985,Y(547),ZT)]; ust=[(-.89,Y(592),Z(189)),(-.89,Y(1165),Z(188)),(.89,Y(1165),Z(188)),(.89,Y(592),Z(189))]
    G.ekle(cokyuz(alt,ust,.012,3),'boya'); zt=Z(188.4)
    G.ekle(kutu(-.888,.888,Y(882)-.0025,Y(882)+.0025,zt-.004,zt+.0018,0),'fuga')
    for s in(-1,1):
        for x in range(610,1160,62): G.percin((s*.845,Y(x),zt),(0,0,1),.0085)
        for x in(640,760,880,935,1000,1060,1120): G.percin((s*.28,Y(x),zt),(0,0,1),.0075)
        for x in range(600,1165,70): G.percin((s*.94,Y(x),Z(200)),(s*.75,0,.66),.0085)
        # tavan rayi
        y0,y1=Y(596),Y(1124); G.ekle(boru([(s*.955,y0,Z(206)),(s*.945,y0-.09,Z(192)),(s*.945,y1+.05,Z(190)),(s*.955,y1,Z(203))],.0155,12,kosr=.06),'boya')
        for x in(728,929): G.ekle(boru([(s*.945,Y(x),Z(191)),(s*.945,Y(x),Z(203))],.012,8),'boya'); G.ekle(silindir((s*.95,Y(x),Z(205)),(s*.7,0,.7),.03,.012,14,.003),'boya')
    # buyuk kapak
    c=Y(818); o=yuvarla([(-.40,-.26),(-.26,-.40),(.26,-.40),(.40,-.26),(.40,.26),(.26,.40),(-.26,.40),(-.40,.26)],.06,3)
    G.ekle(uzat('Z',[(x*1.06,c+y*1.06) for x,y in o],zt-.01,zt+.028,.006),'boya')
    G.ekle(cokyuz([(x,c+y,zt+.028) for x,y in o],[(x*.93,c+y*.93,zt+.07) for x,y in o],.01,3),'boya')
    for sx in(-.22,.22):
        for sy in(-1,1):
            G.ekle(kutu(sx-.03,sx+.03,*sorted((c+sy*.3,c+sy*.47)),zt+.06,zt+.09,.006),'boya'); G.ekle(silindir((sx-.05,c+sy*.44,zt+.045),(1,0,0),.026,.1,14,.003),'boya'); G.percin((sx,c+sy*.34,zt+.09),(0,0,1),.008)
    G.ekle(boru([(-.09,c+.17,zt+.06),(-.09,c+.17,zt+.12),(.09,c+.17,zt+.12),(.09,c+.17,zt+.06)],.01,8,kosr=.03),'boya')
    # kutu kapak
    a,b=Y(1064),Y(968); G.ekle(kutu(-.33,.33,a,b,zt-.01,zt+.12,.008),'boya'); G.ekle(kutu(-.345,.345,a-.012,b+.012,zt+.12,zt+.142,.007),'boya')
    for sx in(-.2,.2): G.ekle(kutu(sx-.025,sx+.025,b+.01,b+.026,zt+.05,zt+.135,.004),'siyah'); G.ekle(kutu(sx-.02,sx+.02,a-.026,a-.01,zt+.08,zt+.135,.004),'siyah')
    for sx in(-.355,.355): G.ekle(boru([(sx,a+.14,zt+.05),(sx*1.09,a+.14,zt+.06),(sx*1.09,b-.14,zt+.06),(sx,b-.14,zt+.05)],.008,8,kosr=.02),'siyah')
    # menfez
    G.ekle(torna((.42,Y(772),zt),(0,0,1),[(.075,0),(.075,.02),(.06,.045),(.03,.055),(0,.055)],22),'boya'); G.ekle(kutu(.44,.53,Y(772)-.03,Y(772)+.03,zt,zt+.03,.008),'boya')
    # antenler
    x,y=-.6,Y(745); G.ekle(torna((x,y,zt),(0,0,1),[(.034,0),(.034,.012),(.017,.02),(.014,.075),(.009,.1),(.0065,.16),(.0035,.17),(.0026,.5),(0,.5)],14),'plastik')
    for x in(-.58,.5):
        y=Y(1083); G.ekle(kutu(x-.07,x+.07,y-.07,y+.07,zt,zt+.016,.005),'plastik'); G.ekle(torna((x,y,zt+.016),(0,0,1),[(.06,0),(.056,.05),(.045,.075),(.03,.08),(.028,.17),(.018,.18),(.018,.32),(.012,.33),(.012,.44),(0,.445)],20),'plastik')
        for a in(-.055,.055):
            for b in(-.055,.055): G.civata((x+a,y+b,zt+.016),(0,0,1),.005)
def ARKAY(z): return Y(1193) if z<=ZB-.03 else Y(1193)+(z-ZB+.03)/(ZT-ZB+.03)*(Y(1172)-Y(1193))
def fa(x,z,d=0): return V((x,ARKAY(z)+d,z))
AN=lambda z: V((0,-1,.15 if z>ZB else 0)).normalized()
RX=lambda p:(p-672)*.00439
RZ=lambda p:2.51-(p-150)*.00454
def rr(l): return [(RX(a/2+350),RZ(b/2+30)) for a,b in l]
KA=[(RX(527),RZ(208)),(RX(545),RZ(181)),(RX(665),RZ(181)),(RX(665),RZ(484)),(RX(545),RZ(484)),(RX(527),RZ(462))]
def ka(s): return [(-s*x,z) for x,z in KA]
CA=[(RX(561),RZ(209)),(RX(642),RZ(209)),(RX(642),RZ(265)),(RX(622),RZ(265)),(RX(561),RZ(247))]
def arka(G):
    kb=ZB-.03; w=lambda z:W(0,z)-.004
    pl=[(-w(Z(468)),Z(468)),(-w(ZB),ZB),(-w(ZT),ZT),(w(ZT),ZT),(w(ZB),ZB),(w(Z(468)),Z(468))]
    kk=dik(RX(452),RX(490),RZ(236),RZ(209))
    # arka duvarda iki kapi boslugu
    G.ekle(levha(fa,pl,.04,.006,[ka(1),ka(-1),kk],[kb]),'boya_arka',uv_arka)
    for s in(-1,1): G.ekle(levha(fa,ofset(ccw(ka(s)),-.03),.03,.006,[ofset(ccw(ka(s)),.02)],[kb],ust=-.055),'ic_siyah'); G.ekle(boru([fa(*q,.045) for q in ofset(ccw(ka(s)),.01)],.01,6,kapali=True),'kaucuk')
    G.ekle(kutu(RX(668),RX(676),ARKAY(1.1)-.008,ARKAY(1.1)+.004,RZ(484),RZ(347),.003),'boya')
    G.ekle(cokyuz([(RX(667.5),ARKAY(kb)-.008,kb),(RX(676.5),ARKAY(kb)-.008,kb),(RX(676.5),ARKAY(kb)+.02,kb),(RX(667.5),ARKAY(kb)+.02,kb)],[(RX(667.5),ARKAY(2.36)-.008,2.36),(RX(676.5),ARKAY(2.36)-.008,2.36),(RX(676.5),ARKAY(2.36)+.02,2.36),(RX(667.5),ARKAY(2.36)+.02,2.36)],.003,1),'boya')
    cerceve_cam(G,fa,kk,AN,b1=.024,b2=.052)
    q=dik(RX(453),RX(485),RZ(291),RZ(259),.008); G.ekle(levha(fa,q,.012,.003,ust=.009),'boya')
    for a in(457,481):
        for b in(263,287): G.percin(fa(RX(a),RZ(b),-.009),AN(RZ(b)),.007)
    for x,y in((470,166),(547,166),(615,166),(730,166),(795,166),(873,166),(423,318),(831,318),(831,347),(421,467),(866,470),(920,318),(512,318)): G.percin(fa(RX(x),RZ(y)),AN(RZ(y)))
    # ust fren lambasi
    z=RZ(167); y=ARKAY(z); G.ekle(cokyuz([(RX(627),y+.01,z-.03),(RX(717),y+.01,z-.03),(RX(712),y+.01,z+.03),(RX(632),y+.01,z+.03)],[(RX(630),y-.035,z-.026),(RX(714),y-.035,z-.026),(RX(708),y-.035,z+.022),(RX(636),y-.035,z+.022)],.007,2),'plastik'); G.ekle(kutu(RX(638),RX(706),y-.04,y-.03,z-.016,z+.012,.003),'isik_fren')
    for x in(525,818):
        c=V((RX(x),ARKAY(RZ(166)),RZ(166))); G.ekle(kutu(c.x-.04,c.x+.04,c.y-.06,c.y+.005,c.z-.032,c.z+.035,.008),'plastik'); G.ekle(torna(c+V((0,-.06,-.004)),(0,-1,-.3),[(.02,-.004),(.02,.006),(.015,.004),(0,.007)],16),'far_cam')
    # stop kafesleri
    for s in(-1,1):
        x0,x1=s*1.03,s*1.235; z0,z1=1.165,1.65; y=ARKAY(1.2); xa,xb=sorted((x0,x1))
        G.ekle(kutu(xa,xb,y-.018,y+.01,z0,z1,.006),'boya'); m=(xa+xb)/2; h=(z1-z0)
        for a,b,mt in((.70,.93,'isik_sinyal_'+('sag' if s>0 else 'sol')),(.33,.67,'isik_fren'),(.06,.30,'isik_geri')):
            G.ekle(kutu(m-.062,m+.062,y-.028,y-.015,z0+h*a-.008,z0+h*b+.008,.004),'ic_siyah'); G.ekle(kutu(m-.055,m+.055,y-.044,y-.02,z0+h*a,z0+h*b,.008,3),mt,lambda c:(c.x*18,c.z*18))
        fk=Duz((m,y-.075,z0),(1,0,0),(0,0,1),(0,-1,0)); sg=1 if fk.N.y<0 else -1
        kafes(G,lambda u,v,d=0:V((m+u,y-.075+d,z0+v)),dik(-(xb-xa)/2+.004,(xb-xa)/2-.004,.004,h-.004,.012),.024,.026,.0024,.006,'boya')
        for u in(-1,1):
            X=m+u*((xb-xa)/2-.004)
            for v in[i/13 for i in range(1,13)]: G.ekle(cubuk((X,y-.075,z0+h*v),(X,y-.012,z0+h*v),.0024,6),'boya')
            for v in(.004,h-.004): G.ekle(cubuk((X,y-.075,z0+v),(X,y-.005,z0+v),.006,8),'boya')
        for v in(.12,.88): G.percin((m+s*.115,y,z0+h*v),(0,-1,0),.007)
    # merdiven
    X0,X1=RX(847),RX(901); g=lambda x,p,d: fa(x,RZ(p),-d)
    for x in(X0,X1): G.ekle(boru([g(x,184,0),g(x,186,.075),g(x,300,.075),g(x,466,.09),g(x,469,0)],.0165,12,kosr=.04),'siyah'); [G.ekle(cokyuz([g(x-.034,p-6,0),g(x+.034,p-6,0),g(x+.034,p+6,0),g(x-.034,p+6,0)],[g(x-.034,p-6,.01),g(x+.034,p-6,.01),g(x+.034,p+6,.01),g(x-.034,p+6,.01)],.003,1),'siyah') for p in(184,468)]
    for p,d in((206,.075),(267,.075),(330,.078),(391,.083),(454,.089)): G.ekle(cubuk(g(X0,p,d),g(X1,p,d),.0135,10),'siyah')
    # sis havanlari
    for s in(-1,1):
        for x,y,dy in((1130,236,0),(1137,249,0)):
            p=V((s*(W(0,Z(y))-.0),Y(x),Z(y))); d=V((s*.62,-.5,.6)); G.ekle(torna(p+d*.03,d,[(.036,0),(.036,.085),(.043,.09),(.043,.13),(.036,.135),(.036,.235),(.0,.235)],20),'boya'); G.ekle(torna(p+d*.255,d,[(.038,-.02),(.038,.012),(.03,.018),(0,.018)],20),'kaucuk')
        f=yan(s); a=Y(1150);b=Y(1124); G.ekle(cokyuz([f(a,Z(258),0),f(b,Z(258),0),f(b,Z(236),0),f(a,Z(236),0)],[f(a,Z(257),-.085),f(b,Z(257),-.085),f(b,Z(243),-.05),f(a,Z(243),-.05)],.006,2),'boya')
def arka_kapi(ad,ust,s):
    """s=-1 sol (stepneli), +1 sag"""
    x0=s*abs(RX(527)); org=(x0,ARKAY(1.2)-.004,1.6); K=Parca(ad,ust,org); g=ofset(ccw(ka(s)),.006); c=[(-s*x,z) for x,z in CA]; kb=ZB-.03
    K.ekle(levha(fa,g,.05,.004,[c],[kb]),'boya_arka',uv_arka); cerceve_cam(K,fa,c,AN); K.ekle(levha(fa,ofset(ccw(ka(s)),.03),.03,.006,[ofset(ccw(c),-.012)],[kb],ust=-.05),'ic_gri')
    X=lambda p:-s*RX(p)
    for x,y in((537,191),(657,192),(657,318),(538,318),(657,347),(538,347),(538,470),(600,474)): K.percin(fa(X(x),RZ(y)),AN(RZ(y)))
    for z in(RZ(227),RZ(436)):
        for u in(-1,1):
            q=[(x0+u*s*.01,z-.047),(x0+u*s*.075,z-.047),(x0+u*s*.095,z-.03),(x0+u*s*.095,z+.03),(x0+u*s*.075,z+.047),(x0+u*s*.01,z+.047)]
            (K if u<0 else GG[0]).ekle(levha(fa,q,.02,.004,ust=.016),'boya')
            for dz in(-.026,.026): (K if u<0 else GG[0]).percin(fa(x0+u*s*.05,z+dz,-.016),AN(z),.007)
        K.ekle(silindir(fa(x0,z-.05,-.02),(0,0,1),.014,.1,12,.002),'boya')
    # ic yuz: kilit, tutamak, doseme percinleri (8.webp)
    i=lambda x,z,d: fa(x,z,.08+d)
    K.ekle(levha(fa,ofset(ccw([(x0-s*.06,1.12),(x0-s*.06,1.72),(-s*.0+s*.06,1.72),(s*.06,1.12)]),0),.008,.003,ust=-.082),'ic_gri2')
    K.ekle(kutu(*sorted((s*.05,s*.2)),i(0,1.6,0).y,i(0,1.6,0).y+.05,1.55,1.72,.01),'ic_plastik'); K.ekle(boru([i(s*.12,1.63,.05),i(s*.12,1.63,.09),i(s*.3,1.6,.09)],.013,10,kosr=.02),'siyah')
    K.ekle(boru([i(s*.4,1.5,0),i(s*.4,1.5,.07),i(s*.4,1.82,.07),i(s*.4,1.82,0)],.012,10,kosr=.03),'siyah')
    if s>0:
        z=RZ(364); K.ekle(silindir(fa(RX(703),z),(0,-1,0),.024,.03,18,.004),'plastik'); a=ARKAY(z)-.04; K.ekle(cokyuz([(RX(694),a,z-.018),(RX(736),a,z-.024),(RX(736),a,z+.012),(RX(694),a,z+.02)],[(RX(696),a-.016,z-.014),(RX(734),a-.016,z-.02),(RX(734),a-.016,z+.008),(RX(696),a-.016,z+.016)],.005,2),'plastik')
        K.ekle(silindir((RX(703),a-.016,z),(0,-1,0),.009,.003,14),'krom')
        q=dik(RX(732),RX(763),RZ(315),RZ(285),.008); K.ekle(levha(fa,q,.012,.003,ust=.009),'boya')
        for a in(736,759):
            for b in(289,311): K.percin(fa(RX(a),RZ(b),-.009),AN(RZ(b)),.007)
    else:
        c=V((-.54,ARKAY(1.5),1.5)); K.ekle(silindir(c,(0,-1,0),.13,.03,24,.005),'siyah'); K.ekle(silindir(c+V((0,-.03,0)),(0,-1,0),.06,.16,20,.004),'siyah')
        K.ekle(cokyuz([(c.x+.14,c.y,1.12),(c.x+.24,c.y,1.12),(c.x+.1,c.y,1.42),(c.x,c.y,1.42)],[(c.x+.14,c.y-.03,1.12),(c.x+.24,c.y-.03,1.12),(c.x+.1,c.y-.03,1.42),(c.x,c.y-.03,1.42)],.005),'siyah')
    ob=K.bitir()
    if s<0: bos('stepne_yer',(c.x,c.y-.215,1.5),ob)
    return ob
GG=[None]
# ---------------- burun ve kaput
K0=lambda s:(s*.585,Y(150),Z(383)); HB=lambda s:(s*1.128,Y(192),Z(374)); HC=lambda s:(s*1.135,Y(187),Z(422)); HD=lambda s:(s*.61,Y(145),Z(425)); LE=lambda s:(s*1.133,Y(183),Z(471)); LF_=lambda s:(s*.63,Y(139),Z(471))
def duzlem(o,u,v,n): return Duz(o,V(u)-V(o),V(v)-V(o),n)
def pj(F,l): return [((V(p)-F.O).dot(F.U),(V(p)-F.O).dot(F.V)) for p in l]
def lamba(P,F,u,v,r,mt,der=.045,cer='krom'):
    c=F(u,v,0); n=F.N
    P.ekle(torna(c-n*der,n,[(r*.18,0),(r*.5,der*.12),(r*.82,der*.45),(r*.97,der*.95),(r*1.09,der),(r*1.09,-.002),(r*.1,-.004)],28,kap=False),'reflektor'); P.ekle(torna(c-n*der*.9,n,[(r*.3,0),(r*.3,der*.35),(r*.2,der*.5),(0,der*.52)],18),mt)
    P.ekle(torna(c-n*.004,n,[(r,0),(r*.99,.006),(r*.7,.011),(r*.35,.0135),(0,.014)],28),'far_cam',lambda q:((q-c).dot(F.U)*30,(q-c).dot(F.V)*30)); P.ekle(torna(c-n*.004,n,[(r*.985,0),(r*1.1,0),(r*1.1,.012),(r*.985,.012)],28,kapali=True),cer)
def burun(G):
    for s in(-1,1):
        n=V((s*.6,1,0)); F=duzlem(HD(s),HC(s),K0(s),n); g=ccw(pj(F,[K0(s),HB(s),HC(s),HD(s)])); h=yuvarla(ofset(g,.034),.02,3)
        G.ekle(levha(F,g,.02,.005,[h]),'boya')
        bm=bmesh.new(); A=[bm.verts.new(F(*q,.005)) for q in h]; B=[bm.verts.new(F(*q,.085)) for q in ofset(ccw(h),.012)]; m=len(A)
        for i in range(m): bm.faces.new((A[i],A[(i+1)%m],B[(i+1)%m],B[i]))
        bm.faces.new(B); _nor2(bm); bmesh.ops.reverse_faces(bm,faces=bm.faces); G.ekle(bm,'ic_siyah')
        us=[q[0] for q in h]; vs=[q[1] for q in h]; um=(min(us)+max(us))/2; vm=(min(vs)+max(vs))/2
        lamba(G,F,um+s*0+(.135),vm,.074,'isik_kisa'); lamba(G,F,um-.135,vm+.0,.074,'isik_uzun')
        fk=lambda u,v,d=0,F=F: F(u,v,d-.03); gg=ofset(ccw(h),-.012); kafes(G,fk,gg,.045,.036,.0034,.007,'boya')
        for q in[gg[i] for i in range(0,len(gg),4)]: G.ekle(cubuk(F(*q,-.03),F(*q,.004),.006,8),'boya')
        # alt yuz + kose sinyali
        F2=duzlem(LF_(s),LE(s),HD(s),n); g=ccw(pj(F2,[HD(s),HC(s),LE(s),LF_(s)])); us=[q[0] for q in g]; w=max(us); u0=w*.50 ; U=lambda a:a
        c=(w*.60,.125); h=dik(c[0]-.075,c[0]+.075,c[1]-.065,c[1]+.065,.012); G.ekle(levha(F2,g,.02,.005,[h]),'boya')
        bm=bmesh.new(); A=[bm.verts.new(F2(*q,.004)) for q in h]; B=[bm.verts.new(F2(*q,.07)) for q in h]; m=len(A)
        for i in range(m): bm.faces.new((A[i],A[(i+1)%m],B[(i+1)%m],B[i]))
        bm.faces.new(B); _nor2(bm); bmesh.ops.reverse_faces(bm,faces=bm.faces); G.ekle(bm,'ic_siyah')
        lamba(G,F2,c[0],c[1],.048,'isik_sinyal_'+('sag' if s>0 else 'sol'),.035)
        k2=lambda u,v,d=0,F2=F2: F2(u,v,d-.026); gg=dik(c[0]-.09,c[0]+.09,c[1]-.08,c[1]+.08,.012); kafes(G,k2,gg,.036,.026,.0025,.0055,'boya')
        o=1 # disa dogru izgara
        for j in range(5): v=c[1]-.052+j*.026; G.ekle(cubuk(k2(c[0]+.09,v),k2(min(w-.05,c[0]+.21),v),.0045,8),'boya')
        for j in(-1,1): G.ekle(cubuk(k2(min(w-.05,c[0]+.21),c[1]-.065),k2(min(w-.05,c[0]+.21),c[1]+.065),.0055,8),'boya')
        for q in[(c[0]-.09,c[1]-.08),(c[0]+.09,c[1]+.08),(c[0]-.09,c[1]+.08),(c[0]+.09,c[1]-.08)]: G.ekle(cubuk(F2(*q,-.026),F2(*q,.002),.005,8),'boya')
        for q,FF in(((.03,.05),F2),((.03,.19),F2),((.028,.05),F),((.028,.17),F),((w-.04,.03),F2)): G.percin(FF(*q),FF.N,.008)
    # izgara
    a,b,c,d=HD(-1),HD(1),K0(1),K0(-1); A=(-.63,Y(139),Z(471));B=(.63,Y(139),Z(471)); C=(.585,Y(150),Z(383));D=(-.585,Y(150),Z(383)); F=duzlem(A,B,D,(0,1,0)); g=ccw(pj(F,[A,B,C,D])); h=ofset(g,.03)
    G.ekle(levha(F,g,.03,.006,[h],ust=.006),'siyah'); G.ekle(levha(F,h,.005,0,ust=-.05),'ic_siyah')
    r=.072; e=.036
    for j in range(-1,9):
        for i in range(-1,14):
            cx=i*r*1.5; cy=j*e*2+(e if i%2 else 0); p=[(cx+r*math.cos(t*math.pi/3),cy+e/math.sin(math.pi/3)*math.sin(t*math.pi/3)) for t in range(6)]
            for t in range(3):
                q0,q1=V(p[t]),V(p[t+1]); m=(q0+q1)/2
                if icinde(h,m.x,m.y): 
                    k=(q1-q0).normalized()*.004; nn=V((-k.y,k.x))*1.35
                    G.ekle(cokyuz([F(*(q0-nn),.03),F(*(q1-nn),.03),F(*(q1+nn),.03),F(*(q0+nn),.03)],[F(*(q0-nn*.7),.0),F(*(q1-nn*.7),.0),F(*(q1+nn*.7),.0),F(*(q0+nn*.7),.0)],0),'plastik')
    cu=(V(B)-V(A)).length/2; cv=.285
    G.ekle(yazi('BMC',lambda u,v,d=0:F(cu-u*.80,cv+v*1.05,d),.178,.014,'C:/Windows/Fonts/ariblk.ttf',ust=.012,aralik=1.06),'logo'); G.ekle(levha(F,dik(cu-.17,cu+.17,cv-.085,cv+.085,.01),.03,.004,ust=.008),'ic_siyah')
    for k in range(7): G.percin(F(.09+k*(cu*2-.24)/6,g and max(q[1] for q in g)-.014,-.006),F.N,.006,'siyah')
    # on duvar alti
    G.ekle(kutu(-.60,.60,Y(200),Y(142),Z(480),Z(468),.004),'alt_siyah')
CK=lambda px: 383-(px-150)*0 
def kaput(ust):
    org=(0,Y(438),Z(324)); K=Parca('kaput',ust,org)
    def yar(s,x,px,py): return (s*x,Y(px),Z(py))
    P=[(0,150,382),(.585,150,382),(0,285,339),(.672,285,339.5),(0,437,323),(.77,437,324),(1.10,194,373),(1.125,265,364),(1.175,430,349.5),(1.165,436,334)]
    bm=bmesh.new(); L={}
    def v(i,s):
        k=(i,s if P[i][0] else 0)
        if k not in L: L[k]=bm.verts.new(yar(s,*P[i]))
        return L[k]
    F_=[]
    for s in(-1,1):
        for q in((1,3,7,6),(3,5,9),(3,9,8,7)): F_.append(bm.faces.new([v(i,s) for i in q]))
    F_.append(bm.faces.new([v(1,-1),v(1,1),v(3,1),v(3,-1)])); F_.append(bm.faces.new([v(3,-1),v(3,1),v(5,1),v(5,-1)]))
    for i in(0,2,4):
        if (i,0) in L and not L[(i,0)].link_faces: bm.verts.remove(L[(i,0)])
    _nor2(bm)
    if sum(q.normal.z for q in bm.faces)<0: bmesh.ops.reverse_faces(bm,faces=bm.faces)
    # kalinlik
    bm.normal_update(); e=bmesh.ops.duplicate(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:]); alt=[x for x in e['geom'] if isinstance(x,bmesh.types.BMVert)]; altf=[x for x in e['geom'] if isinstance(x,bmesh.types.BMFace)]
    for x in alt: x.co.z-=.022
    bmesh.ops.reverse_faces(bm,faces=altf); se=[x for x in bm.edges if len(x.link_faces)==1]; bmesh.ops.bridge_loops(bm,edges=se); _nor2(bm)
    pahla(bm,.006,3,12); bm.normal_update(); b2=bm.copy()
    for q,k in((bm,1),(b2,-1)): bmesh.ops.delete(q,geom=[x for x in q.faces if (x.normal.z<-.2)==(k>0)],context='FACES')
    K.ekle(bm,'boya_kaput',uv_kaput); K.ekle(b2,'ic_siyah')
    z=lambda px:Z(339+(px-285)*(-16/152)) if px>285 else Z(382+(px-150)*(-43/135))
    # hava girisi
    a,b=Y(420),Y(330); x0,x1=-.29,.29; K.ekle(cokyuz([(x0,a,z(420)-.004),(x1,a,z(420)-.004),(x1,b,z(330)-.004),(x0,b,z(330)-.004)],[(x0+.03,a+.02,z(420)+.034),(x1-.03,a+.02,z(420)+.034),(x1-.05,b-.06,z(330)+.022),(x0+.05,b-.06,z(330)+.022)],.008,3),'boya')
    for k in range(7): px=412-k*10.5; K.ekle(kutu(x0+.06,x1-.06,Y(px)-.012,Y(px)+.016,z(px)+.026-k*.001,z(px)+.043-k*.0015,.006),'boya')
    # tutamak, mentese, percin
    c=V((0,Y(168),z(168))); K.ekle(boru([c+V((-.13,.0,0)),c+V((-.11,.03,.045)),c+V((.11,.03,.045)),c+V((.13,0,0))],.011,10,kosr=.03),'siyah')
    for s in(-1,1):
        for px,x in((425,.56),(425,1.0)):
            zz=z(px) if x<.8 else Z(337)+.004; q=V((s*x,Y(px),zz)); K.ekle(kutu(q.x-.04,q.x+.04,q.y-.03,q.y+.05,q.z-.008,q.z+.01,.004),'boya'); K.ekle(silindir(q+V((-.045,-.03,.012)),(1,0,0),.013,.09,12,.002),'boya'); [K.percin(q+V((o,.025,.01)),(0,0,1),.006) for o in(-.022,.022)]
        K.ekle(boru([(s*1.0,Y(290),Z(352)),(s*1.0,Y(290),Z(352)+.04),(s*1.0,Y(274),Z(353.5)+.04),(s*1.0,Y(274),Z(353.5))],.008,8,kosr=.015),'boya')
        K.ekle(boru([(s*.5,Y(250),z(250)-.03),(s*.5,Y(400),z(400)-.035)],.02,8),'ic_siyah')
        # kucuk on camurluk aynasi (oval)
    K.ekle(levha(lambda u,v,d=0:V((u,v,z(662-v/S)-.03-d)),dik(-.55,.55,Y(420),Y(295),.05),.02,.006),'ic_siyah')
    for px in range(180,430,40):
        for s in(-1,1): 
            if px>300: K.percin((s*(.672+(px-285)*.00064-.04),Y(px),z(px)+.001),(0,.1,1),.0075)
    return K.bitir()
def on_ayna(G):
    for s in(-1,1):
        b=V((s*1.13,Y(249),Z(366))); G.ekle(torna(b,(s*.3,0,1),[(.032,-.02),(.032,.02),(.022,.04),(0,.042)],16),'plastik'); t=V((s*1.2,Y(240),Z(330)))
        G.ekle(boru([b+V((0,0,.03)),V((s*1.2,Y(238),Z(352))),t,V((s*1.2,Y(240),Z(312)))],.0095,8,kosr=.05),'plastik')
        c=V((s*1.2,Y(252),Z(316))); bm=torna(c+V((0,.05,0)),(0,-1,0),[(0,0),(.05,.004),(.085,.025),(.095,.05),(.095,.056),(.088,.056),(.088,.05),(0,.05)],24)
        for v in bm.verts: v.co.z=c.z+(v.co.z-c.z)*1.25
        G.ekle(bm,'plastik'); bm=torna(c+V((0,-.0005,0)),(0,-1,0),[(.088,0),(0,.004)],24,kap=False)
        for v in bm.verts: v.co.z=c.z+(v.co.z-c.z)*1.25
        G.ekle(bm,'ayna'); G.ekle(cubuk(t+V((0,0,.02)),c+V((0,.04,.02)),.008,8),'plastik')
