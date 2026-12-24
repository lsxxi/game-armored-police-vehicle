"""Agaclar: genis yaprakli ve ladin. Yaprak kartlari + govde."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
import random
H=os.path.dirname(os.path.abspath(__file__)); R=random.Random(4); temizle()
def kart(P,c,n,b,uvh,don_):
    n=V(n).normalized(); u=n.orthogonal().normalized(); w=n.cross(u); a=don_; u,w=u*math.cos(a)+w*math.sin(a),w*math.cos(a)-u*math.sin(a); bm=bmesh.new(); bm.faces.new([bm.verts.new(V(c)+u*x*b+w*y*b) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]); x0,y0=uvh
    P.ekle(bm,'yaprak',lambda q:(x0+(((q-V(c)).dot(u)/b)+1)*.25,y0+(((q-V(c)).dot(w)/b)+1)*.25))
A=Parca('agac',None); g=[(0,0,-.1),(.05,.03,1.4),(-.04,.08,2.8),(.06,.0,4.4)]
for i,(a,b) in enumerate(zip(g,g[1:])): A.ekle(cokyuz([V(a)+V((math.cos(t),math.sin(t),0))*(.20-.045*i) for t in[k*math.pi/4 for k in range(8)]],[V(b)+V((math.cos(t),math.sin(t),0))*(.155-.045*i) for t in[k*math.pi/4 for k in range(8)]],0),'kabuk')
ku=[]
for i in range(15):
    t=R.uniform(0,6.28); h=R.uniform(2.6,6.4); r=1.75*math.sin(min(1,max(.12,(h-1.9)/4.9))*math.pi)**.6*R.uniform(.55,1); c=V((r*math.cos(t),r*math.sin(t),h)); ku.append((c,R.uniform(.85,1.25))); A.ekle(cubuk((0,0,max(1.6,h-1.5)),c,.035,5),'kabuk')
for c,r in ku:
    for k in range(34): d=V((R.gauss(0,1),R.gauss(0,1),R.gauss(0,.8))).normalized(); kart(A,c+d*r*R.uniform(.55,1),d+V((R.uniform(-.5,.5),R.uniform(-.5,.5),R.uniform(-.2,.6))),R.uniform(.26,.42),(R.choice((0,.5)),.5),R.uniform(0,6))
A.bitir(180)
B=Parca('ladin',None); B.ekle(torna((0,0,-.1),(0,0,1),[(.17,0),(.11,3.5),(.02,7.9),(0,8)],8),'kabuk')
for i in range(24):
    h=.9+i*.295; r=2.05*(1-(h-.5)/7.9)**.85; n=max(5,int(r*9))
    for k in range(n):
        t=2*math.pi*k/n+i*.7+R.uniform(-.15,.15); L=r*R.uniform(.85,1.1); d=V((math.cos(t),math.sin(t),-.32)).normalized(); w=V((-math.sin(t),math.cos(t),R.uniform(-.25,.25))); g=L*.30+.10; p=V((0,0,h+.12)); bm=bmesh.new(); bm.faces.new([bm.verts.new(q) for q in(p-w*g*.6,p+d*L-w*g*.6,p+d*L+w*g*.6,p+w*g*.6)]); x0=R.choice((0,.5)); B.ekle(bm,'yaprak',lambda q,p=p,d=d,w=w,L=L,g=g,x0=x0:(x0+.5*max(0,min(1,(q-p).dot(d)/L)),.25+(q-p).dot(w)/w.length/(g*1.3)*.25))
B.bitir(180); disa(H+'/../model/agac.glb')
