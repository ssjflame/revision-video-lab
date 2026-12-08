"""Local instruction-controlled voice test; no hosted inference or inserted gaps."""
import json,time,subprocess
from pathlib import Path
import torch,soundfile as sf
from qwen_tts import Qwen3TTSModel
root=Path(__file__).resolve().parents[1]
text="Here's the neat part about this differential equation. The powers of x aren't random decoration; they're doing a job. Differentiate x squared, and the power drops to one. Multiply by x, and you're back to x squared. See the pattern? The equation keeps bringing the same power back. That's why we try x to the r: it turns a differential equation into ordinary algebra."
direction='Speak as an engaged, warm tutor explaining an interesting idea to one student. Natural connected conversational phrasing, lively but not theatrical. Emphasise the contrast between the power dropping and coming back. Brief meaningful boundaries, no exaggerated pauses, no sing-song cadence. Preserve the exact words.'
torch.set_num_threads(4)
start=time.monotonic()
model=Qwen3TTSModel.from_pretrained(str(root.parent/'voice-models/qwen-custom'),device_map='cpu',dtype=torch.bfloat16,attn_implementation='sdpa')
print('Model loaded',time.monotonic()-start,flush=True)
wavs,sr=model.generate_custom_voice(text=text,language='English',speaker='Ryan',instruct=direction,max_new_tokens=650,do_sample=True,temperature=0.7)
out=root/'output/qwen-audition'
sf.write(out/'D-qwen-ryan.wav',wavs[0],sr)
subprocess.run(['ffmpeg','-v','error','-y','-i',str(out/'D-qwen-ryan.wav'),'-af','loudnorm=I=-18:TP=-2:LRA=7','-c:a','libmp3lame','-b:a','128k',str(out/'D-qwen-ryan.mp3')],check=True)
(out/'settings.json').write_text(json.dumps(dict(text=text,instruction=direction,model='Qwen3-TTS-12Hz-1.7B-CustomVoice',speaker='Ryan',seconds=len(wavs[0])/sr,compute_seconds=time.monotonic()-start),indent=2))
print('Finished',len(wavs[0])/sr,time.monotonic()-start,flush=True)
