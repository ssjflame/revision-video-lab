# Speech quality: revised approach

## What failed

The learner rejected Piper and both Kokoro auditions as audibly synthetic.
Changing sentence spacing improved some rhythm but did not fix the voice's
underlying sound. Several added gaps were too long. Treat these as rejected
baselines, not approved production voices.

## What human-speech research changes

Prosody is organised around meaning and phrasing, not a random pitch curve or a
fixed silence after every punctuation mark. Cole and Shattuck-Hufnagel (2011)
found that listeners' imitations preserved pitch-accent and phrase-boundary
structure more consistently than details such as the exact duration of pauses.
This supports focusing on which words and boundaries matter, rather than adding
arbitrary gaps everywhere. It does not prescribe universal pause lengths.

Székely et al. (2019) distinguished spontaneous conversational speech from written
text read aloud. Their podcast-trained voice was preferred for the tested speech
and conversation prompts compared with the other training sources. Filled pauses
improved perceived authenticity in their study, but removing them improved
fluency. This is not a reason to sprinkle "um" into maths instruction. The useful
lesson is that suitable delivery and training data matter, not just punctuation.

StyleTTS 2 (Li et al., NeurIPS 2023) models speaking style rather than treating
naturalness as a post-processing effect. Its strong results are from its tested
datasets/listeners; they are not proof that a particular maths narration will
sound human.

## Production rules derived for this project

1. Use a model with meaningful style conditioning, then test it by listening.
2. Generate connected phrases or a short paragraph. Do not synthesise isolated
   words and stitch them together. Preserve coarticulation and sentence context.
3. Mark the intended contrast: e.g. differentiation lowers a power, while the
   outside x restores it. Emphasise the contrast rather than every technical noun.
4. Let the model generate its own short boundaries first. Add silence only where
   an actual visual-thinking pause is needed; do not duplicate existing silence.
5. Express energy through engaged delivery, changes in stress and phrase contour.
   Do not create energy by global pitch shifting, constant loudness, or forcing
   every sentence to sound surprised.
6. Keep the speaker identity and broad direction consistent across lesson chunks.
   Regenerate a whole affected phrase group if a word needs changing.
7. Establish pronunciation separately for symbols, exponents and names. Keep
   display text separate from the spoken form.
8. Generate approved speech first, align words/phrases, then schedule animation.
   Do not time-stretch a finished recording to rescue arbitrary animation timing.

These are engineering choices informed by the sources, not universal findings
claimed by those papers.

## Next local candidate

Qwen3-TTS-12Hz-1.7B-CustomVoice supports natural-language direction of delivery.
The smaller 0.6B CustomVoice model does not support that instruction feature in
the official inference code. Test the 1.7B model with one English native speaker
and the same passage before considering a full video. VoxCPM2 is another candidate
with voice-design and style control, but has not been auditioned here.

An instruction example:

> Explain this to one student in a warm, lively conversational voice. Sound
> interested, not theatrical. Connect the phrases naturally. Emphasise the
> contrast between lowering the power and bringing it back. Use short meaningful
> boundaries without exaggerated gaps. Preserve exactly the supplied words.

Neither instruction support nor parameter count guarantees the desired result.

## Acceptance checks

* User explicitly approves the voice after listening.
* No conspicuous synthetic buzz, repeated fixed melody, chopped joins or
  overlong gaps. Avoid audio processing that hides these behind music.
* Same mathematical words and no omissions, insertions or misread exponents.
* Engaged delivery with natural emphasis; no constant exaggerated excitement.
* Compare at matched loudness, recording voice/settings, duration and compute.
* Inspect speech and visuals together before accepting a final lesson.

## Sources

Cole & Shattuck-Hufnagel (2011), *The phonology and phonetics of perceived
prosody: What do listeners imitate?*, INTERSPEECH.
https://www.isca-archive.org/interspeech_2011/cole11_interspeech.pdf

Székely et al. (2019), *Spontaneous conversational speech synthesis from found
data*, INTERSPEECH.
https://www.isca-archive.org/interspeech_2019/szekely19b_interspeech.pdf

Li et al. (2023), *StyleTTS 2*, NeurIPS.
https://arxiv.org/abs/2306.07691

Official Qwen3-TTS documentation and inference code:
https://github.com/QwenLM/Qwen3-TTS
https://github.com/QwenLM/Qwen3-TTS/blob/main/qwen_tts/inference/qwen3_tts_model.py

Official VoxCPM2 documentation:
https://github.com/OpenBMB/VoxCPM
