"""free voice for an episode (a copy of Dinesh's own voice). Slow and memory hungry: close other apps, never while drawing.
   python say.py EPISODE_FOLDER [c3 c5 ...]      makes vo/c1.wav, vo/c2.wav ... from script.txt; name blocks to record only those again
   CALM=1 python say.py ...                      soft bedtime reading instead of the lively one"""
import sys,os,time; H_=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(H_); os.environ.setdefault('HF_HOME',ROOT+'/models/hf'); sys.path.insert(0,H_)
import torch,soundfile as sf; from make import script
torch.set_num_threads(int(os.environ.get('THREADS',str(min(4,os.cpu_count() or 2))))); torch.set_grad_enabled(False)
from voxcpm import VoxCPM
R=next((p for p in(ROOT+'/voice/dinesh_ref_rat11.wav','/mnt/user-data/uploads/GitaChannel/voice/dinesh_ref_rat11.wav') if os.path.exists(p)),None); RT='I kept waiting for him to give up, he never did. And I saw myself in him, because my life is hard right now too. So I picked up the bucket, carried it outside, and tipped it.'
L=ROOT+'/models/VoxCPM2'; d=os.path.abspath(sys.argv[1]); only=sys.argv[2:]; os.makedirs(d+'/vo',exist_ok=True); calm=os.environ.get('CALM')=='1'; seed=int(os.environ.get('SEED','11'))
m=VoxCPM.from_pretrained(L if os.path.exists(L) else 'openbmb/VoxCPM2',load_denoiser=False,optimize=False,device='cpu'); sr=m.tts_model.sample_rate
for cid,text,_ in script(d)[1]:
    p=f'{d}/vo/{cid}.wav'
    if (only and cid not in only) or (os.path.exists(p) and not only): continue
    torch.manual_seed(seed); t=time.time()
    w=m.generate(text='(calm, slow, soft and warm late-night storyteller, speaking gently, relaxed pauses)'+text,reference_wav_path=R,cfg_value=2.0,inference_timesteps=10) if calm else m.generate(text=text,reference_wav_path=R,prompt_wav_path=R,prompt_text=RT,cfg_value=2.0,inference_timesteps=10)
    if os.path.exists(p): os.makedirs(d+'/vo/old',exist_ok=True); os.replace(p,f'{d}/vo/old/{cid}_{int(time.time())}.wav')
    sf.write(p,w,sr); print(cid,round(len(w)/sr,1),'s in',round(time.time()-t),'s',flush=True)
print('VOICE DONE',flush=True)
