import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import detay as D, govde as B, ic as I
from kit import *
H=os.path.dirname(os.path.abspath(__file__)); C=H+'/../model/'
a=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
if not a or 'teker' in a: temizle(); D.teker(); disa(C+'teker.glb')
if not a or 'alt' in a: temizle(); kok=bos('arac',(0,0,0)); A=Parca('alt',kok); D.alt(A,kok); D.motor(A); A.bitir(); disa(C+'alt.glb')
if not a or 'ic' in a: temizle(); kok=bos('arac',(0,0,0)); IC=Parca('ic',kok); I.ic(IC,kok); IC.bitir(); disa(C+'ic.glb')
if not a or 'govde' in a:
    temizle(); kok=bos('arac',(0,0,0)); G=Parca('govde',kok); B.GG[0]=G
    B.yan_govde(G); B.tavan(G); B.burun(G); B.on_ayna(G)
    r1=[(552,229),(579,232.5),(612,227.5),(503.5,330),(637,329),(692.5,328.5),(503.5,390),(612,357.5),(692.5,356.5),(692.5,401),(667,452),(504,448),(504,494),(569,493.5),(642,492.5)]
    r2=[(740,226.5),(796,225),(853,225),(911,226),(740,328),(770,328.5),(855,327.5),(916,327.5),(797,355.5),(855,355.5),(916,354),(741,387.5),(908.5,398.5),(741,445),(877,450),(741,491),(798,491),(853,491)]
    for s,n in((-1,'sol'),(1,'sag')): B.kapi('kapi_on_'+n,G,kok,s,B.KAPI1,B.CAM1,r1,True); B.kapi('kapi_orta_'+n,G,kok,s,B.KAPI2,B.CAM2,r2,False)
    B.arka(G); B.arka_kapi('kapi_arka_sol',kok,-1); B.arka_kapi('kapi_arka_sag',kok,1); B.kaput(kok)
    D.oncam(G); D.silecekler(kok); D.snorkel(G); D.tepe(G); D.tampon(G)
    G.bitir(); disa(C+'govde.glb')
