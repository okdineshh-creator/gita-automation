"""Runs in the cloud, not on the Mac: vo/*.wav -> exact word times, soft polish, spoken-word check. python voice_cloud.py EPISODE UPLOADED_VO_FOLDER"""
import sys,os,shutil,subprocess,re,json; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); d=os.path.abspath(sys.argv[1]); src=sys.argv[2]; shutil.rmtree(d+'/vo',ignore_errors=True); os.makedirs(d+'/vo')
import make; from faster_whisper import WhisperModel
M=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=2,download_root='/home/claude/wm'); make._M=M
n=lambda s:re.sub(r"[^a-z0-9' ]",'',s.lower().replace('’',"'").replace('…',' ')).split()
for cid,text,_ in make.script(d)[1]:
    subprocess.check_call(['ffmpeg','-v','error','-y','-i',f'{src}/{cid}.wav','-af','highpass=f=65,equalizer=f=190:t=q:w=0.9:g=1.6,equalizer=f=3300:t=q:w=1.1:g=-1.8,deesser=i=0.35:f=0.35,acompressor=threshold=-20dB:ratio=1.8:attack=15:release=180:makeup=1.2','-ar','48000','-c:a','pcm_s24le',f'{d}/vo/{cid}.wav'])
    a=subprocess.run(['ffmpeg','-v','error','-i',f'{d}/vo/{cid}.wav','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout; import numpy as np; g,_=M.transcribe(np.frombuffer(a,np.float32),language='en',beam_size=3); h=n(' '.join(s.text for s in g)); w=n(text)
    import difflib; r=difflib.SequenceMatcher(None,w,h).ratio(); print(cid,round(r,2),'' if r>.97 else f'HEARD: {" ".join(h)}')
make.voice(d)
