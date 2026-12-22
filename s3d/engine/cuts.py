"""look at every cut frame by frame. run inside the episode folder: python ../engine/cuts.py picture.mp4 out.png 5 14.5 ..."""
import subprocess,numpy as np,cv2,sys,os; sys.path.insert(0,os.getcwd())
pic,out=sys.argv[1],sys.argv[2]; C=[float(x) for x in sys.argv[3:]]; sys.argv=['final.py',pic,'mix.wav',out,'216','384']; import final as Q
R=[]
for c in C:
    a=round(c*30)-6; r=subprocess.run(['ffmpeg','-v','error','-ss','%.4f'%(a/30-.004),'-i',pic,'-frames:v','14','-vf','scale=216:384:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout; F=np.frombuffer(r,np.uint8).reshape(-1,384,216,3); R.append(np.hstack([Q.draw(F[i].copy(),a+i) for i in range(14)]))
cv2.imwrite(out,np.vstack(R)[...,::-1])
