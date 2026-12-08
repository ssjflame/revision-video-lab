"""Compare the existing Piper voice with two local Kokoro voices.

No hosted inference or paid API. Model files are downloaded separately.
Usage: python scripts/audition_voices.py --models /path/to/voice-models
Each output uses the same passage. No pitch shifting or post-render speedup.
"""
import argparse
import io
import json
from pathlib import Path
import subprocess
import time
import wave

import numpy as np
import onnxruntime as ort
from scipy.signal import resample_poly
import soundfile as sf
from piper import PiperVoice
from piper.config import SynthesisConfig
from kokoro_onnx import Kokoro

parser = argparse.ArgumentParser()
parser.add_argument('--models', type=Path, required=True)
args = parser.parse_args()
out = Path(__file__).resolve().parents[1] / 'output/voice-auditions'
out.mkdir(parents=True, exist_ok=True)

# The same wording, with meaningful phrase groups for the original voice.
# Commas, questions and full stops give neural models useful prosodic cues.
blocks = [
    "Here's the neat part about this differential equation. The powers of x aren't random decoration; they're doing a job.",
    "Differentiate x squared, and the power drops to one. Multiply by x, and you're back to x squared.",
    "See the pattern? The equation keeps bringing the same power back. That's why we try x to the r: it turns a differential equation into ordinary algebra. And the best bit? You can check the answer by plugging it straight back into the original equation.",
]
passage = ' '.join(blocks)
(out/'passage.txt').write_text(passage+'\n')
results=[]

def save(name, audio, rate, elapsed, details):
    # Match perceived loudness across voices so the louder one doesn't win unfairly.
    path=out/(name+'.wav')
    sf.write(path, audio, rate, subtype='PCM_16')
    subprocess.run(['ffmpeg','-v','error','-y','-i',str(path),
                    '-af','loudnorm=I=-18:TP=-2:LRA=7',
                    '-ar','24000','-ac','1','-c:a','libmp3lame','-b:a','128k',
                    str(out/(name+'.mp3'))],check=True)
    duration=len(audio)/rate
    results.append(dict(name=name,duration_seconds=round(duration,2),
                        generation_seconds=round(elapsed,2),**details))
    print(f'{name}: {duration:.2f}s audio, generated in {elapsed:.2f}s',flush=True)

start=time.monotonic()
voice=PiperVoice.load(str(args.models/'en_GB-alan-medium.onnx'))
parts=[np.zeros(round(0.15*24000),dtype=np.float32)]
for i,text in enumerate(blocks):
    buffer=io.BytesIO()
    with wave.open(buffer,'wb') as wav:
        voice.synthesize_wav(text,wav,SynthesisConfig(
            length_scale=[0.90,0.98,0.92][i], noise_scale=0.58,
            noise_w_scale=0.42,sentence_silence=0.16))
    audio,rate=sf.read(io.BytesIO(buffer.getvalue()),dtype='float32')
    if rate!=24000:
        from math import gcd
        common=gcd(rate,24000)
        audio=resample_poly(audio,24000//common,rate//common)
    parts += [audio,np.zeros(round([0.38,0.48,0.2][i]*24000),dtype=np.float32)]
save('A-piper-with-pauses',np.concatenate(parts),24000,time.monotonic()-start,
     dict(engine='Piper',voice='en_GB-alan-medium',
          changes='Phrase grouping, explicit pauses, modest synthesis pacing variation; no post-render acceleration.',
          licence_note='Existing prototype voice; its model card excludes commercial use.'))

# Keep CPU usage predictable. These are local ONNX inference calls, not API calls.
options=ort.SessionOptions()
options.intra_op_num_threads=4
options.inter_op_num_threads=1
session=ort.InferenceSession(str(args.models/'kokoro/kokoro-v1.0.onnx'),
                            sess_options=options,providers=['CPUExecutionProvider'])
kokoro=Kokoro.from_session(session,str(args.models/'kokoro/voices-v1.0.bin'))
for name,voice,language in [('B-kokoro-george','bm_george','en-gb'),
                            ('C-kokoro-heart','af_heart','en-us')]:
    start=time.monotonic()
    audio,rate=kokoro.create(passage,voice=voice,speed=0.90,lang=language,
                            sentence_pause=0.3,clause_pause=0.1)
    save(name,audio,rate,time.monotonic()-start,
         dict(engine='Kokoro 82M via ONNX',voice=voice,language=language,
              changes='Alternative neural voice, punctuation-led phrasing and explicit sentence/clause pauses.',
              licence_note='Model Apache-2.0; ONNX inference library MIT.'))
(out/'results.json').write_text(json.dumps(results,indent=2)+'\n')
