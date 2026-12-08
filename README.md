# Revision Video Lab

An editable first experiment in source-grounded, personalised maths videos.
The first sample is **Why an extra x shifts the Euler operator**, about 76 seconds.
It demonstrates delta(x^c) = c x^c, then shows why multiplying the input by x
changes the coefficient to c+1. It is not a full Euler-equations lesson.

## Licence

**Noncommercial use only.** The project's original material is licensed under the
Revision Video Lab Noncommercial License 1.0 in `LICENSE`. Commercial products,
services, internal business use, monetised content and commercial AI development
are prohibited. There is no small-business or nonprofit exemption for activities
that are themselves commercial. Third-party dependencies and models keep their
own licences; see `THIRD_PARTY_NOTICES.md`. This is source-available software.

## Current status

The first video is a rendering proof of concept, not the target teaching quality.
The learner rejected its voice and later lightweight voice auditions as robotic.
Its speech/animation timing was not adequately aligned. Those are open issues,
not completed features. See `docs/speech-quality-plan.md` for the revised approach.

## Watch and evaluate

The delivered MP4 is a 1280×720, 30 fps Manim render with offline Piper
narration and subtitles. Judge whether the algebra and timing help you understand.
This is an early draft, not a demonstration of final natural-voice quality.

Tell the assistant a timestamp, what was confusing, and whether you want a slower
step, a different picture, or a different explanation. The six named sections are
independently editable, although this first renderer still rebuilds one whole film.
Per-section render caching is a next step, not a completed feature.

## How the code works

* `lessons/euler_shift/lesson.json`: the words spoken, prerequisites, and minimum
  time for each section. Change the explanation here before paying for any voice.
* `scripts/prepare_audio.py`: creates one offline WAV file per section using
  eSpeak, measures its length, and writes `timing.json` and subtitles.
  Subtitle timings are proportional estimates, not word-level forced alignment.
* `lessons/euler_shift/scene.py`: Manim draws the equations. `MathTex` turns LaTeX
  into vector shapes; `Write` reveals them; `TransformMatchingTex` moves matching
  terms into the next line. `add_sound` adds the corresponding narration clip.
  `begin` and `finish` keep section timing consistent with the audio files.
* `scripts/check_math.py`: SymPy independently differentiates the expressions
  used in the lesson and checks that the differences simplify to zero.
* `scripts/narrate_piper.py`: replaces narration using a separately downloaded
  local Piper voice. It fits each clip to the existing section and updates subtitle
  estimates, without rebuilding the video frames. Several clips in this sample
  are accelerated to around 1.23–1.26× to fit the original draft timings.
* `vendor/manim`: the official upstream source as a pinned Git submodule, for
  reading and reference. Rendering uses the stable package pinned in requirements,
  not an untested development checkout. Upstream retains its own licence.

The model writes content and code. Manim renders every frame without model calls.
No OpenAI, Anthropic or paid voice API was used to generate this sample.

The prototype uses `en_GB-alan-medium`. Its model card is in
`docs/voice-model-card.txt`; this voice is not licensed for commercial use.
Choose a suitably licensed voice before commercialisation. Model weights are
downloaded separately and are not included in the source archive.

## Run on a normal development machine

Install Python 3.11+, FFmpeg, a LaTeX distribution including `standalone` and
`dvisvgm`, Pango/Cairo development libraries, and eSpeak NG. See the official
Manim installation guide: https://docs.manim.community/en/stable/installation.html

```bash
git clone --recurse-submodules YOUR_PRIVATE_REPOSITORY_URL
cd revision-video-lab
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scripts/check_math.py
python scripts/prepare_audio.py
manim -qm lessons/euler_shift/scene.py EulerShift
ffmpeg -y -i media/videos/scene/720p30/EulerShift.mp4 \
  -vf 'subtitles=output/euler-shift.srt' \
  -c:v libx264 -crf 20 -c:a aac -movflags +faststart output/euler-shift.mp4
```

For a higher-resolution final, use `-qh` instead of `-qm` and adjust the input path.
Do not commit API keys or `.env` files. Video outputs and generated WAVs are ignored.

To reproduce the optional Piper narration after the draft render:

```bash
pip install piper-tts==1.9.0
python -m piper.download_voices en_GB-alan-medium --download-dir voice-models
python scripts/narrate_piper.py voice-models/en_GB-alan-medium.onnx
ffmpeg -y -i media/videos/scene/720p30/EulerShift.mp4 -i output/narration.wav \
  -map 0:v:0 -map 1:a:0 -vf 'subtitles=output/euler-shift.srt' \
  -c:v libx264 -crf 20 -c:a aac -shortest -movflags +faststart output/euler-shift.mp4
```

## Next steps after reviewing the sample

1. Fix explanation and pacing from the learner's feedback.
2. Audition natural voices on exactly the same short passage.
3. Split the renderer into individual, cached scenes to make revisions cheaper.
4. Add a source/claim map and learner prerequisite profile for a real module.
5. Only then add an MCP interface; local scripts already prove the production path.

## Current limitations

No module notes were supplied, so this sample makes no claim to follow a particular
lecturer's presentation. Mathematical checks and two independent educational sources
are recorded in `docs/quality-review.md`. Automatic checks do not establish teaching
quality. Humour is deliberately limited to one brief aside.
