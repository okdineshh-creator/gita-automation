"""Dinesh's own voice: SOFT, CALM, CLEAN (25 Dec 2026). python say_soft.py EPISODE_FOLDER [c3 c5 ...]
Same free voice engine as draw/say.py, with a soft close-to-the-mic reading and more refining steps (16 instead of 10).
A better reference recording: put voice/dinesh_ref_hq.wav (48 kHz, 15-20 s) in place and it is used by itself."""
import sys,os,time; ROOT=os.path.expanduser('~/GitaFolder/tholu'); os.environ.setdefault('HF_HOME',ROOT+'/models/hf'); sys.path.insert(0,ROOT+'/draw')
import torch,soundfile as sf; from make import script
torch.set_num_threads(int(os.environ.get('THREADS','6'))); torch.set_grad_enabled(False)
from voxcpm import VoxCPM
H=ROOT+'/voice/dinesh_ref_hq.wav'; R=H if os.path.exists(H) else ROOT+'/voice/dinesh_ref_rat11.wav'; STYLE=os.environ.get('STYLE','(soft, calm and warm storyteller, gentle and close to the microphone, clear words, natural pace)')
d=os.path.abspath(sys.argv[1]); only=sys.argv[2:]; os.makedirs(d+'/vo',exist_ok=True); L=ROOT+'/models/VoxCPM2'
m=VoxCPM.from_pretrained(L if os.path.exists(L) else 'openbmb/VoxCPM2',load_denoiser=False,optimize=False,device='cpu'); sr=m.tts_model.sample_rate
for cid,text,_ in script(d)[1]:
    p=f'{d}/vo/{cid}.wav'
    if (only and cid not in only) or (os.path.exists(p) and not only): continue
    torch.manual_seed(int(os.environ.get('SEED','11'))); t=time.time(); w=m.generate(text=STYLE+text,reference_wav_path=R,cfg_value=2.0,inference_timesteps=int(os.environ.get('STEPS','16')))
    if os.path.exists(p): os.makedirs(d+'/vo/old',exist_ok=True); os.replace(p,f'{d}/vo/old/{cid}_{int(time.time())}.wav')
    sf.write(p,w,sr,subtype='PCM_24'); print(cid,round(len(w)/sr,1),'s in',round(time.time()-t),'s',flush=True)
print('VOICE DONE',flush=True)
