import sys,cv2,numpy as np; import film_short as F; from film import frame
o=sys.argv[1]; ims=[]
for a in sys.argv[2:]:
    t,x,y,w,h=[float(v) for v in a.split(',')]; im=frame(F,t,int(t*30)); ims.append(cv2.resize(im[int(y):int(y+h),int(x):int(x+w)],(620,int(620*h/w)),interpolation=cv2.INTER_AREA))
H=max(i.shape[0] for i in ims); cv2.imwrite(o,np.hstack([np.vstack([i,np.zeros((H-i.shape[0],620,3),np.uint8)]) for i in ims]),[cv2.IMWRITE_JPEG_QUALITY,92])
