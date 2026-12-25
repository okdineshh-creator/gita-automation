"""a clean preview sheet of the long video's scenes"""
import film_long as L,cv2,numpy as np,sys
N=[('open',4),('wheel',3),('home',15),('lamp',7),('cave',7),('ages',7),('ridge',16),('light',9),('names',3),('came',16),('path',5),('leaf2',7)]
ims=[]
for n,t in N: ims.append(cv2.resize(L.lframe(n,int(t*24)),(800,450),interpolation=cv2.INTER_AREA))
g=8; rows=[np.hstack([np.pad(i,((0,0),(0,g),(0,0))) for i in ims[k:k+3]])[:,:-g] for k in range(0,12,3)]; im=np.vstack([np.pad(r,((0,g),(0,0),(0,0))) for r in rows])[:-g]; cv2.imwrite('/home/claude/work/Long_video_scenes_preview.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,91]); print(im.shape)
