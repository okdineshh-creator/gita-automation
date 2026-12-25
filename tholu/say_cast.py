"""A scene with several voices. python voice/say_cast.py EPISODE [c3 ...]   reads script.txt + cast.json (who, style per line)
N and Y = Dinesh's own voice (storyteller / the person in the story). O A K = invented voices: one sample each is made first, then copied for every line."""
import sys,os,json,time; ROOT=os.path.expanduser('~/GitaFolder/tholu'); os.environ.setdefault('HF_HOME',ROOT+'/models/hf'); sys.path.insert(0,ROOT+'/draw')
import torch,soundfile as sf; from make import script
torch.set_num_threads(int(os.environ.get('THREADS','6'))); torch.set_grad_enabled(False)
from voxcpm import VoxCPM
d=os.path.abspath(sys.argv[1]); only=sys.argv[2:]; C=json.load(open(d+'/cast.json')); L=ROOT+'/models/VoxCPM2'; V=ROOT+'/voice/'; os.makedirs(d+'/vo',exist_ok=True)
H=V+'dinesh_ref_hq.wav'; ME=H if os.path.exists(H) else V+'dinesh_ref_rat11.wav'
NEW=dict(O=('An old Indian man, seventy years old, deep rough gravelly warm voice, Indian English accent, slow','My son, I have seen many wars. Sit down here, and drink some water before the sun comes up.'),
 A=('A young Indian man, thirty years old, strong clear voice, Indian English accent, emotional','I see my teachers, my uncles and my brothers. They are all standing there in front of me.'),
 K=('A young Indian man, very calm smooth deep gentle voice, Indian English accent, peaceful, slow','Be still, my friend. Breathe slowly, and listen to what I am going to tell you now.'))
m=VoxCPM.from_pretrained(L if os.path.exists(L) else 'openbmb/VoxCPM2',load_denoiser=False,optimize=False,device='cpu'); sr=m.tts_model.sample_rate; ST=int(os.environ.get('STEPS','14')); SD=int(os.environ.get('SEED','11'))
REF=dict(N=ME,Y=ME)
for k,(who,line) in NEW.items():
    p=f'{V}cast_{k}.wav'; REF[k]=p
    if not os.path.exists(p): torch.manual_seed(7); sf.write(p,m.generate(text=f'({who}){line}',cfg_value=2.0,inference_timesteps=ST),sr); print('voice',k,'made',flush=True)
for cid,text,_ in script(d)[1]:
    p=f'{d}/vo/{cid}.wav'
    if (only and cid not in only) or (os.path.exists(p) and not only): continue
    torch.manual_seed(SD); t=time.time(); w=m.generate(text=f"({C[cid]['style']}){text}",reference_wav_path=REF[C[cid]['who']],cfg_value=2.0,inference_timesteps=ST)
    if os.path.exists(p): os.makedirs(d+'/vo/old',exist_ok=True); os.replace(p,f'{d}/vo/old/{cid}_{int(time.time())}.wav')
    sf.write(p,w,sr,subtype='PCM_24'); print(cid,C[cid]['who'],round(len(w)/sr,1),'s in',round(time.time()-t),'s',flush=True)
print('VOICE DONE',flush=True)
