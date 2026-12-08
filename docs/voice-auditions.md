# Local voice auditions

Three readings of the same approximately 30-second passage. No hosted inference,
paid API, cloned user voice, or newly trained model is involved. Model weights
and software must be downloaded once; synthesis then runs on the CPU locally.

## What to listen for

Compare the question "See the pattern?", the shift into "That's why", the phrase
"x to the r", and the final question "And the best bit?". Listen for variation in
emphasis, pitch, pace, meaningful pauses, and any strange word pronunciations.
Do not infer voice quality from volume: all MP3s are loudness-normalised to the
same target. Their lengths are allowed to vary naturally; none is time-stretched.

* A: existing Piper `en_GB-alan-medium`, regenerated in three phrase groups with
  inserted pauses and modest changes to synthesis pacing and variability. This
  tests how much production changes can help the existing voice. These controls
  do not add an emotion-conditioning system or train a more expressive speaker.
* B: Kokoro `bm_george`, British male, synthesis speed 0.90, with punctuation and
  sentence/clause pause controls.
* C: Kokoro `af_heart`, American female, with the same settings as B.

Kokoro is a different pretrained neural speech model. The ONNX package runs its
weights locally; it is not a paid intermediary selling access to another API.
Its available controls are more limited than a model that explicitly accepts
acting directions. A pleasant reading does not establish full emotional range.

## How the code works

`scripts/audition_voices.py` contains the passage and voice settings. It loads the
existing Piper model, synthesises phrase groups, and inserts actual silence between
them. It then loads Kokoro once and synthesises the same passage in two voices.
SoundFile writes the waveforms; FFmpeg normalises loudness and exports MP3s.
`results.json` records durations and measured generation time for this CPU.

No pitch-shifting is used. Piper pacing is set during synthesis; Kokoro also
generates at its requested pace rather than speeding up or slowing down a finished
recording. These files are voice tests only, not replacements for the video.

## Reproduce

Install Python, FFmpeg and these Python packages in a virtual environment:

```bash
pip install piper-tts==1.9.0 kokoro-onnx==0.6.1 soundfile==0.14.0 scipy
python -m piper.download_voices en_GB-alan-medium --download-dir voice-models
```

Download these two files into `voice-models/kokoro/`:

https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.1/kokoro-v1.0.onnx

https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.1/voices-v1.0.bin

Then run:

```bash
python scripts/audition_voices.py --models voice-models
```

The script writes `output/voice-auditions/`. Model weights are not bundled here.

## Sources and licences

Kokoro model: Apache-2.0. ONNX runtime wrapper: MIT.

https://huggingface.co/hexgrad/Kokoro-82M

https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md

https://github.com/thewh1teagle/kokoro-onnx

The existing Alan voice has a different restriction: its model card says it is
not licensed for commercial use. Keep it as a private comparison; see the included
`docs/voice-model-card.txt` before any future commercial release.

## Next decision

Choose based on listening, not the model's claimed quality. If none is good enough,
the next experiment should be a more expressive local model or a short direct
Gemini/ElevenLabs audition, rather than further pitch manipulation of a weak voice.
