# Third-party material

The root noncommercial licence covers this project's own material only. It does
not change the independent licences of the projects and models listed below.

| Component | Origin | Licence / treatment |
|---|---|---|
| Manim Community | https://github.com/ManimCommunity/manim | MIT; preserved as an upstream Git submodule with its own licence |
| Kokoro model | https://huggingface.co/hexgrad/Kokoro-82M | Apache-2.0; weights downloaded separately |
| kokoro-onnx runtime | https://github.com/thewh1teagle/kokoro-onnx | MIT; installed separately |
| Piper runtime | https://github.com/OHF-Voice/piper1-gpl | Consult the installed runtime's GPL-3.0 licence; installed separately |
| Piper Alan voice | Model card recorded in docs/voice-model-card.txt | Third-party model card says no commercial use; weights and Alan audio are not included in the public publication set |
| Qwen3-TTS | https://github.com/QwenLM/Qwen3-TTS | Apache-2.0; optional runtime and weights downloaded separately |

The original Euler-shift video used the Alan voice and is kept as a private
prototype, outside the public publication set. Only the Kokoro comparison audio
is included in that set. This is not a statement that all dependencies or models
share the project's root licence.

Review each upstream licence and model card before changing what is bundled.
