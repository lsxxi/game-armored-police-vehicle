"""Modelleme kiti. Birim metre, +Y ileri (Godot -Z), +X sag, +Z yukari.
Yan gorunus referansi (1.webp) piksel olcusuyle okunur: Y(px), Z(py)."""
import bpy, bmesh, math, random
from mathutils import Vector as V, Matrix as M
from mathutils.geometry import delaunay_2d_cdt
S=.00514
def Y(px): return (662-px)*S
def Z(py): return (673-py)*S
def yz(l): return [(Y(a),Z(b)) for a,b in l]
random.seed(7)
def temizle(): bpy.ops.wm.read_factory_settings(use_empty=True)
# ---------- 2B
def alan(p): return .5*sum(p[i-1][0]*p[i][1]-p[i][0]*p[i-1][1] for i in range(len(p)))
def ccw(p): p=[tuple(q) for q in p]; return p if alan(p)>0 else p[::-1]
def ofset(p,d):
    """ccw cokgeni d kadar ice (d>0) kaydirir, kose sayisi degismez"""
    n=len(p); r=[]
    for i in range(n):
        a,b,c=V(p[i-1]),V(p[i]),V(p[(i+1)%n]); e=(b-a).normalized(); f=(c-b).normalized()
        n1=V((-e.y,e.x)); n2=V((-f.y,f.x)); k=1+n1.dot(n2); m=(n1+n2)/max(k,.35); q=b+m*d; r.append((q.x,q.y))
    return r
def yuvarla(p,r,n=4):
    """koseleri yaylar; r sayi ya da kose basina liste"""
    o=[];N=len(p)
    for i in range(N):
        q=r[i] if isinstance(r,(list,tuple)) else r
        a,b,c=V(p[i-1]),V(p[i]),V(p[(i+1)%N]); u=(a-b);w=(c-b); q=min(q,.45*u.length,.45*w.length)
        if q<=1e-5: o.append((b.x,b.y)); continue
        A=b+u.normalized()*q; C=b+w.normalized()*q
        for k in range(n+1):
            t=k/n; g=A*(1-t)**2+b*2*t*(1-t)+C*t*t; o.append((g.x,g.y))
    return o
def dik(x0,x1,y0,y1,r=0,n=4):
    p=[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]; return yuvarla(p,r,n) if r else p
def daire(cx,cy,r,n=24,f=0): return [(cx+r*math.cos(2*math.pi*(i+f)/n),cy+r*math.sin(2*math.pi*(i+f)/n)) for i in range(n)]
def icinde(p,x,y):
    c=False
    for i in range(len(p)):
        (a,b),(d,e)=p[i-1],p[i]
        if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a: c=not c
    return c
# ---------- yuzey esleme: f(u,v,derinlik)->V
class Duz:
    """Duzlem: O kose, U ve V eksen; derinlik -N yonunde (N=UxV disari)"""
    def __init__(s,O,U,W,N=None):
        s.O=V(O);s.U=V(U).normalized();w=V(W);s.V=(w-s.U*w.dot(s.U)).normalized();s.N=s.U.cross(s.V)
        if N is not None and s.N.dot(V(N))<0: s.N=-s.N
    def __call__(s,u,v,d=0): return s.O+s.U*u+s.V*v-s.N*d
# ---------- 3B ilkeller (bmesh)
def _nor(bm): bmesh.ops.recalc_face_normals(bm,faces=bm.faces); return bm
def pahla(bm,b,seg=1,aci=30):
    if b>0:
        e=[e for e in bm.edges if len(e.link_faces)==2 and math.degrees(e.calc_face_angle(0))>aci]
        if e: bmesh.ops.bevel(bm,geom=e,offset=b,segments=seg,profile=.5,affect='EDGES',clamp_overlap=True)
    return bm
def _doldur(halkalar,kirik):
    vs=[];ed=[]
    for h in halkalar:
        o=len(vs); vs+=[V(p) for p in h]; ed+=[(o+i,o+(i+1)%len(h)) for i in range(len(h))]
    for (a,b) in kirik: o=len(vs); vs+=[V(a),V(b)]; ed.append((o,o+1))
    r=delaunay_2d_cdt(vs,ed,[],0,1e-6); out=[]
    for f in r[2]:
        x=sum(r[0][i].x for i in f)/3; y=sum(r[0][i].y for i in f)/3
        if icinde(halkalar[0],x,y) and not any(icinde(h,x,y) for h in halkalar[1:]): out.append(f)
    return r[0],out
def levha(f,poly,t=.01,b=.003,delik=(),kirik=(),ust=0,arka=True):
    """kenari pahli kalin levha. kirik: v sabit katlama cizgileri. ust: disari kayma (m)"""
    P=ccw(poly); H=[ccw(h) for h in delik]; ic=[(P,ofset(P,b))]+[(h,ofset(h,-b)) for h in H]
    def bol(p,q):
        a,c=[],[]
        for i in range(len(p)):
            p0,p1,q0,q1=p[i],p[(i+1)%len(p)],q[i],q[(i+1)%len(q)]; a.append(p0);c.append(q0); ks=[]
            for k in kirik:
                s=lambda m,n:(k-m[1])/(n[1]-m[1]) if (m[1]-k)*(n[1]-k)<0 else None
                x,y=s(p0,p1),s(q0,q1)
                if x is None and y is None: continue
                ks.append((x if x is not None else y,y if y is not None else x))
            for x,y in sorted(ks):
                a.append((p0[0]+(p1[0]-p0[0])*x,p0[1]+(p1[1]-p0[1])*x)); c.append((q0[0]+(q1[0]-q0[0])*y,q0[1]+(q1[1]-q0[1])*y))
        return a,c
    ic=[bol(*x) for x in ic]; bm=bmesh.new(); xs=[p[0] for p in P]
    kc=[((min(xs)-.1,k),(max(xs)+.1,k)) for k in kirik]
    for halk,d in(([q for _,q in ic],0),([p for p,_ in ic],t)):
        if d and not arka: continue
        vs,fs=_doldur(halk,kc); m={}
        for tr in fs:
            for i in tr:
                if i not in m: m[i]=bm.verts.new(f(vs[i].x,vs[i].y,d-ust))
            bm.faces.new([m[i] for i in tr])
    for p,q in ic:
        A=[bm.verts.new(f(*x,-ust)) for x in q]; B=[bm.verts.new(f(*x,b-ust)) for x in p]; C=[bm.verts.new(f(*x,t-ust)) for x in p]; n=len(p)
        for i in range(n):
            j=(i+1)%n
            if b>0: bm.faces.new((A[i],A[j],B[j],B[i]))
            bm.faces.new((B[i],B[j],C[j],C[i]))
    bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=2e-5); bmesh.ops.dissolve_degenerate(bm,edges=bm.edges,dist=1e-6)
    return _nor(bm)
def kabuk(noktalar,yuzler,t=.006):
    """serbest cokgen yuzey, ice dogru kalinlik"""
    bm=bmesh.new(); v=[bm.verts.new(p) for p in noktalar]
    for f in yuzler: bm.faces.new([v[i] for i in f])
    return bm
def kutu(x0,x1,y0,y1,z0,z1,b=.004,seg=2):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts: v.co=V((x0+(x1-x0)*(v.co.x+.5),y0+(y1-y0)*(v.co.y+.5),z0+(z1-z0)*(v.co.z+.5)))
    _nor(bm); return pahla(bm,min(b,.45*min(abs(x1-x0),abs(y1-y0),abs(z1-z0))),seg)
def cokyuz(alt,ust,b=.004,seg=2):
    """alt ve ust ayni sayida 3B nokta halkasi"""
    bm=bmesh.new(); a=[bm.verts.new(p) for p in alt]; c=[bm.verts.new(p) for p in ust]; n=len(a)
    bm.faces.new(a);bm.faces.new(c)
    for i in range(n): bm.faces.new((a[i],a[(i+1)%n],c[(i+1)%n],c[i]))
    return pahla(_nor(bm),b,seg)
def uzat(ek,cizgi,w0,w1,b=.004,seg=2,aci=30):
    f={'X':lambda u,v,w:(w,u,v),'Y':lambda u,v,w:(u,w,v),'Z':lambda u,v,w:(u,v,w)}[ek]
    return cokyuz([f(u,v,w0) for u,v in cizgi],[f(u,v,w1) for u,v in cizgi],b,seg)
def yon(p,d):
    d=V(d).normalized(); return M.Translation(V(p))@d.to_track_quat('Z','Y').to_matrix().to_4x4()
def torna(p,d,prof,n=24,kapali=False,kap=True):
    bm=bmesh.new(); T=yon(p,d); hal=[]
    for r,h in prof:
        hal.append([bm.verts.new(T@V((0,0,h)))] if r<=1e-7 else [bm.verts.new(T@V((r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),h))) for i in range(n)])
    if not kapali and kap:
        for h in(hal[0],hal[-1]):
            if len(h)>1: bm.faces.new(h)
    cift=list(zip(hal,hal[1:]))+([(hal[-1],hal[0])] if kapali else [])
    for a,c in cift:
        for i in range(n):
            j=(i+1)%n
            if len(a)==1: bm.faces.new((a[0],c[j],c[i]))
            elif len(c)==1: bm.faces.new((a[i],a[j],c[0]))
            else: bm.faces.new((a[i],a[j],c[j],c[i]))
    return _nor(bm)
def silindir(p,d,r,h,n=20,b=.0): return torna(p,d,[(r-b,0),(r,b),(r,h-b),(r-b,h)] if b else [(r,0),(r,h)],n)
def cubuk(a,b,r,n=8): a=V(a);b=V(b); return silindir(a,b-a,r,(b-a).length,n)
def boru(pts,r,n=10,yum=0,kapali=False,kosr=0,kn=4):
    """kosr: koseleri bukum yaricapi; yum: Catmull-Rom alt bolme"""
    P=[V(p) for p in pts]
    if kosr:
        Q=[] if kapali else [P[0]]; N=len(P); rng=range(N) if kapali else range(1,N-1)
        for i in rng:
            a,b,c=P[i-1],P[i],P[(i+1)%N]; q=min(kosr,.45*(a-b).length,.45*(c-b).length); A=b+(a-b).normalized()*q; C=b+(c-b).normalized()*q
            for k in range(kn+1): t=k/kn; Q.append(A*(1-t)**2+b*2*t*(1-t)+C*t*t)
        if not kapali: Q.append(P[-1])
    elif yum and len(P)>2:
        Q=[];E=[P[0]*2-P[1]]+P+[P[-1]*2-P[-2]]
        for i in range(1,len(E)-2):
            a,b,c,d=E[i-1:i+3]
            for k in range(yum): t=k/yum; Q.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
        Q.append(P[-1])
    else: Q=P
    bm=bmesh.new(); hal=[]; L=len(Q); N=(Q[1]-Q[0]).orthogonal().normalized()
    for i,p in enumerate(Q):
        if kapali: t=((Q[(i+1)%L]-p).normalized()+(p-Q[i-1]).normalized()).normalized()
        else:
            t1=(Q[min(i+1,L-1)]-p); t0=(p-Q[max(i-1,0)]); t=((t1.normalized() if t1.length else V())+(t0.normalized() if t0.length else V())).normalized()
        N=(N-t*N.dot(t)).normalized(); B=t.cross(N); hal.append([bm.verts.new(p+r*(N*math.cos(2*math.pi*j/n)+B*math.sin(2*math.pi*j/n))) for j in range(n)])
    for a,c in zip(hal,hal[1:]):
        for i in range(n): j=(i+1)%n; bm.faces.new((a[i],a[j],c[j],c[i]))
    if kapali:
        a,c=hal[-1],hal[0]; o=min(range(n),key=lambda k:sum((a[i].co-c[(i+k)%n].co).length for i in range(n)))
        for i in range(n): j=(i+1)%n; bm.faces.new((a[i],a[j],c[(j+o)%n],c[(i+o)%n]))
    else: bm.faces.new(hal[0]); bm.faces.new(hal[-1])
    return _nor(bm)
def kure(p,r,o=(1,1,1),n=16):
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=n,v_segments=n//2,radius=r)
    for v in bm.verts: v.co=V((v.co.x*o[0]+p[0],v.co.y*o[1]+p[1],v.co.z*o[2]+p[2]))
    return bm
def yazi(metin,f,boy,d=.002,font='C:/Windows/Fonts/arialbd.ttf',ust=0,ort=True,aralik=1):
    """f duzlemine kabartma yazi"""
    c=bpy.data.curves.new('y','FONT'); c.body=metin; c.font=bpy.data.fonts.load(font,check_existing=True); c.size=boy; c.extrude=d/2; c.resolution_u=3; c.space_character=aralik
    if ort: c.align_x='CENTER'; c.align_y='CENTER'
    o=bpy.data.objects.new('y',c); bpy.context.scene.collection.objects.link(o); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bm=bmesh.new(); bm.from_mesh(me); bpy.data.objects.remove(o); bpy.data.meshes.remove(me)
    for v in bm.verts: v.co=f(v.co.x,v.co.y,-(v.co.z+d/2+ust))
    return _nor(bm)
def donustur(bm,m): bmesh.ops.transform(bm,matrix=m,verts=bm.verts); return bm
def don(bm,p,ek,der): return donustur(bm,M.Translation(V(p))@M.Rotation(math.radians(der),4,ek)@M.Translation(-V(p)))
def ayna(bm,s):
    if s<0:
        for v in bm.verts: v.co.x*=-1
        bmesh.ops.reverse_faces(bm,faces=bm.faces)
    return bm
# ---------- kafes
def _kirp(p,ek,k):
    x=[]
    for i in range(len(p)):
        a,b=p[i-1],p[i]
        if (a[ek]-k)*(b[ek]-k)<0: t=(k-a[ek])/(b[ek]-a[ek]); x.append(a[1-ek]+(b[1-ek]-a[1-ek])*t)
    return sorted(x)
def kafes(P,f,poly,ax,ay,r=.0022,cer=.004,mt='boya',ust=0,n=6):
    p=ccw(poly); xs=[q[0] for q in p]; ys=[q[1] for q in p]
    for ek,adim,lo,hi in((0,ax,min(xs),max(xs)),(1,ay,min(ys),max(ys))):
        if not adim: continue
        k=max(1,round((hi-lo)/adim))
        for i in range(1,k):
            c=lo+(hi-lo)*i/k; x=_kirp(p,ek,c)
            for a,b in zip(x[::2],x[1::2]):
                q=lambda w:f(c,w,-(ust+(r if ek else 0))) if ek==0 else f(w,c,-(ust+r))
                P.ekle(cubuk(q(a),q(b),r,n),mt)
    if cer: P.ekle(boru([f(*q,-ust) for q in p],cer,8,kapali=True),mt)
# ---------- nesne
class Parca:
    def __init__(s,ad,ust=None,org=(0,0,0)): s.ad=ad;s.ust=ust;s.org=V(org);s.v=[];s.f=[];s.m=[];s.uv=[];s.mats=[]
    def ekle(s,bm,mt='boya',uv=None):
        if mt not in s.mats: s.mats.append(mt)
        k=s.mats.index(mt); o=len(s.v); bm.verts.index_update(); bm.normal_update()
        s.v+=[(v.co-s.org)[:] for v in bm.verts]
        for f in bm.faces:
            s.f.append([v.index+o for v in f.verts]); s.m.append(k); n=f.normal; a=max(range(3),key=lambda i:abs(n[i]))
            for v in f.verts:
                c=v.co; s.uv.append(uv(c) if uv else ((c.y,c.z),(c.x,c.z),(c.x,c.y))[a])
        bm.free(); return s
    def percin(s,p,d,r=.0095,mt='boya'):
        """bombe basli zirh percini"""
        return s.ekle(torna(V(p)-V(d).normalized()*.001,d,[(r*1.45,0),(r*1.45,r*.22),(r,r*.3),(r*.86,r*.7),(r*.45,r*.92),(0,r*.96)],10),mt)
    def civata(s,p,d,r=.009,mt='civata',pul=True):
        d=V(d).normalized(); p=V(p)-d*.001
        if pul: s.ekle(silindir(p,d,r*1.5,r*.35,14),mt); p=p+d*r*.35
        s.ekle(torna(p,d,[(r,0),(r,r*.75),(r*.85,r*.95),(0,r*.95)],6),mt); return s
    def bitir(s,aci=40):
        me=bpy.data.meshes.new(s.ad); me.from_pydata(s.v,[],s.f)
        for m in s.mats: me.materials.append(bpy.data.materials.get(m) or bpy.data.materials.new(m))
        me.polygons.foreach_set('material_index',s.m); u=me.uv_layers.new(name='UV'); u.data.foreach_set('uv',[x for c in s.uv for x in c])
        me.polygons.foreach_set('use_smooth',[True]*len(s.f)); me.update(); me.set_sharp_from_angle(angle=math.radians(aci))
        ob=bpy.data.objects.new(s.ad,me); bpy.context.scene.collection.objects.link(ob); yerlestir(ob,s.org,s.ust)
        w=ob.modifiers.new('wn','WEIGHTED_NORMAL'); w.keep_sharp=True; w.weight=70
        return ob
def yerlestir(ob,org,ust):
    ob['o']=tuple(org); u=V(ust['o']) if ust else V(); ob.location=V(org)-u
    if ust: ob.parent=ust
def bos(ad,p,ust=None,d=None):
    o=bpy.data.objects.new(ad,None); bpy.context.scene.collection.objects.link(o); yerlestir(o,p,ust)
    if d: o.rotation_mode='QUATERNION'; o.rotation_quaternion=V(d).to_track_quat('Y','Z')   # Godot'ta -Z = d
    return o
def disa(yol):
    bpy.ops.export_scene.gltf(filepath=yol,export_format='GLB',export_apply=True,export_yup=True,export_texcoords=True,export_tangents=False,export_animations=False,export_materials='EXPORT')
    n=0
    for o in bpy.data.objects:
        if o.type=='MESH': k=sum(len(p.vertices)-2 for p in o.data.polygons); n+=k
    print('AKTARILDI',yol,len(bpy.data.objects),'nesne',n,'ucgen')
