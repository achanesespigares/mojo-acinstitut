"""El dibujo del capítulo 22, en Python y con NumPy: tiempo en ms y vueltas en total, para comprobar que son las mismas."""
import time
def vueltas(cx,cy,tope):
    x=y=0.0
    for n in range(tope):
        if x*x+y*y>4: return n
        x,y=x*x-y*y+cx,2*x*y+cy
    return tope
t=time.perf_counter()
s=0
for f in range(720):
    cy=1.2-2.4*f/719
    for c in range(960): s+=vueltas(-2.2+3.2*c/959,cy,200)
print('python',(time.perf_counter()-t)*1e3,s)
import numpy as np
t=time.perf_counter()
cx=-2.2+3.2*np.arange(960)/959; cy=(1.2-2.4*np.arange(720)/719)[:,None]
c=cx+1j*cy; z=np.zeros_like(c); n=np.zeros(c.shape,int)
with np.errstate(all='ignore'):
    for _ in range(200):
        d=(z.real**2+z.imag**2)<=4; n+=d; z=np.where(d,z*z+c,z)
print('numpy',(time.perf_counter()-t)*1e3,n.sum())
