"""Replace the draft narration without rebuilding animation frames.

Usage: python scripts/narrate_piper.py /path/to/en_GB-alan-medium.onnx
Install piper-tts separately. The voice is downloaded separately under its own
licence. Existing scene durations remain fixed; speech is sped up only if needed.
"""
import json
from pathlib import Path
import subprocess
import sys
import textwrap
import wave

ROOT = Path(__file__).resolve().parents[1]
LESSON = ROOT / 'lessons/euler_shift'
segments = json.loads((LESSON/'lesson.json').read_text())['segments']
timings = json.loads((LESSON/'timing.json').read_text())
directory = LESSON/'audio/piper'
directory.mkdir(parents=True, exist_ok=True)
subtitles = []
concat = []

def stamp(seconds):
    ms=round(seconds*1000)
    h,ms=divmod(ms,3600000); m,ms=divmod(ms,60000); s,ms=divmod(ms,1000)
    return f'{h:02}:{m:02}:{s:02},{ms:03}'

for segment, timing in zip(segments, timings):
    raw=directory/(segment['id']+'-raw.wav')
    fitted=directory/(segment['id']+'.wav')
    subprocess.run([sys.executable,'-m','piper','-m',sys.argv[1],'-f',str(raw)],
                   input=segment['text'],text=True,check=True)
    with wave.open(str(raw)) as w:
        duration=w.getnframes()/w.getframerate()
    available=timing['duration']-0.8
    tempo=max(1.0,duration/available)
    filters=f'atempo={tempo},adelay=250:all=1,apad,atrim=duration={timing["duration"]}'
    subprocess.run(['ffmpeg','-v','error','-y','-i',str(raw),'-af',filters,
                    '-ar','48000','-ac','1',str(fitted)],check=True)
    # Enforce exact sample counts after resampling; avoid cumulative clip drift.
    with wave.open(str(fitted), 'rb') as w:
        params = w.getparams()
        frames = w.readframes(w.getnframes())
    target_bytes = round(timing['duration'] * params.framerate) * params.sampwidth * params.nchannels
    frames = (frames + b'\0' * max(0, target_bytes-len(frames)))[:target_bytes]
    with wave.open(str(fitted), 'wb') as w:
        w.setparams(params)
        w.writeframes(frames)
    concat.append(f"file '{fitted.as_posix()}'")
    words=segment['text'].split()
    speech_duration=duration/tempo
    for i in range(0,len(words),10):
        chunk=words[i:i+10]
        start=timing['start']+0.25+speech_duration*i/len(words)
        end=timing['start']+0.25+speech_duration*(i+len(chunk))/len(words)
        subtitles.append(f'{len(subtitles)+1}\n{stamp(start)} --> {stamp(end)}\n'+
                         '\n'.join(textwrap.wrap(' '.join(chunk),60))+'\n')
    print(f'{segment["id"]}: original {duration:.2f}s, playback {tempo:.2f}×')

playlist=directory/'concat.txt'
playlist.write_text('\n'.join(concat))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(playlist),
                '-c:a','pcm_s16le',str(ROOT/'output/narration.wav')],check=True)
(ROOT/'output/euler-shift.srt').write_text('\n'.join(subtitles))
