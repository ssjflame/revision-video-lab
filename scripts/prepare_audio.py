"""Generate replaceable narration clips and a timed subtitle file without an AI API.

ESPEAK_BIN and ESPEAK_DATA_PARENT optionally point to a portable eSpeak install.
Timing is saved separately so replacing a voice does not rewrite the maths code.
"""
import json
import os
from pathlib import Path
import subprocess
import textwrap
import wave

ROOT = Path(__file__).resolve().parents[1]
LESSON = ROOT / "lessons/euler_shift"
data = json.loads((LESSON / "lesson.json").read_text())
audio_dir = LESSON / "audio"
audio_dir.mkdir(exist_ok=True)
timings, subtitles = [], []
cursor = 0.0

def stamp(seconds):
    millis = round(seconds * 1000)
    h, rest = divmod(millis, 3600000)
    m, rest = divmod(rest, 60000)
    s, ms = divmod(rest, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

for segment in data["segments"]:
    dest = audio_dir / f"{segment['id']}.wav"
    command = [os.environ.get("ESPEAK_BIN", "espeak-ng")]
    if os.environ.get("ESPEAK_DATA_PARENT"):
        command += ["--path=" + os.environ["ESPEAK_DATA_PARENT"]]
    command += ["-v", "en-gb", "-s", "178", "-p", "43", "-w", str(dest), segment["text"]]
    subprocess.run(command, check=True)
    with wave.open(str(dest)) as wav:
        duration = wav.getnframes() / wav.getframerate()
    length = max(segment["minimum_seconds"], duration + 1.0)
    timings.append({"id": segment["id"], "start": cursor, "duration": length, "speech_duration": duration})
    # Small subtitle chunks, approximately timed by word count (not forced alignment).
    words = segment["text"].split()
    for index in range(0, len(words), 10):
        chunk = words[index:index + 10]
        start = cursor + 0.25 + duration * index / len(words)
        end = cursor + 0.25 + duration * (index + len(chunk)) / len(words)
        subtitles.append(f"{len(subtitles)+1}\n{stamp(start)} --> {stamp(end)}\n" + "\n".join(textwrap.wrap(" ".join(chunk), 60)) + "\n")
    cursor += length

(LESSON / "timing.json").write_text(json.dumps(timings, indent=2) + "\n")
(ROOT / "output/euler-shift.srt").write_text("\n".join(subtitles))
print(f"Prepared {len(timings)} scenes; total duration {cursor:.2f}s")
