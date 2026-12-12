# APK 2.3: ricava il tubo neon della grafica «Ciuchino» (path #nShapeC in src/template.html) dal contorno della foto dall alto più le 4 ruote.
# Uso (dalla cartella della repo): pip install opencv-python-headless; python3 tools/neon-ciuchino.py
import cv2, numpy as np
S=8; W,H=360,366
im=cv2.imread('src/assets/confort/ciuchino-alto.webp', cv2.IMREAD_UNCHANGED)
x,y,w,h=103.5,30,153,318
a=cv2.resize(im[:,:,3], (int(w*S), int(h*S)), interpolation=cv2.INTER_AREA)
m=np.zeros((H*S,W*S),np.uint8)
X,Y=int(x*S),int(y*S); m[Y:Y+a.shape[0], X:X+a.shape[1]]=np.maximum(m[Y:Y+a.shape[0], X:X+a.shape[1]], a)
m=(m>100).astype(np.uint8)*255
def rrect(x0,y0,w0,h0,r):
    t=np.zeros_like(m); r=int(r*S)
    x0,y0,x1,y1=int(x0*S),int(y0*S),int((x0+w0)*S),int((y0+h0)*S)
    cv2.rectangle(t,(x0+r,y0),(x1-r,y1),255,-1); cv2.rectangle(t,(x0,y0+r),(x1,y1-r),255,-1)
    for cx,cy in ((x0+r,y0+r),(x1-r,y0+r),(x0+r,y1-r),(x1-r,y1-r)): cv2.circle(t,(cx,cy),r,255,-1)
    return t
for (wx,wy) in ((88,73),(248,73),(88,257),(248,257)): m|=rrect(wx,wy,24,54,7)
# axles join wheels? classic tube doesn't; keep union only. fill holes
cnts,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
m=np.zeros_like(m); cv2.drawContours(m,cnts,-1,255,-1)
k=lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*int(r*S)+1,)*2)
m=cv2.dilate(m,k(12)); m=cv2.erode(m,k(6))   # +6 di contorno, angoli concavi arrotondati (r 6)
cnts,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
c=max(cnts,key=cv2.contourArea)
c=cv2.approxPolyDP(c,0.12*S,True)[:,0,:]/S
d='M'+'L'.join(f'{px:.1f} {py:.1f}'.replace('.0 ',' ').replace('.0','') if False else f'{px:.1f} {py:.1f}' for px,py in c)+'Z'
print(d); print(len(c), len(d), c[:,0].min(), c[:,0].max(), c[:,1].min(), c[:,1].max())
