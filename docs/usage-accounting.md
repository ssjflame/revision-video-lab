# Usage accounting

Keep four separate budgets: assistant planning/coding/review, speech inference,
rendering, and one-time dependency/model setup. Do not attribute setup to each
future clip. Count unsuccessful generations and repairs, not just accepted ones.

## What can be measured here

* Local TTS: wall-clock generation seconds, audio seconds, model, device, settings,
  and output file size. No hosted inference bill and no API-billed text tokens.
* Speech tokens: a generative speech model uses internal codec tokens. Those are
  not ChatGPT tokens. If output IDs are not captured, report the count as unknown;
  don't infer an exact count from recording length.
* Assistant: this ChatGPT session does not expose exact input/output/reasoning
  token accounting to the project. Report this as unavailable, not zero. Visible
  text tokenisation alone would miss context, tools and reasoning.
* A future API backend should log the provider's returned usage fields verbatim,
  including cache/reasoning fields where exposed. Store model and dated rates.

## Current measured baselines

For the final lightweight auditions, the local measurements were:

| Voice | Audio seconds | Generation seconds |
|---|---:|---:|
| Piper Alan | 32.65 | 1.87 |
| Kokoro George | 27.75 | 13.11 |
| Kokoro Heart | 27.69 | 10.30 |

These generation times exclude downloads and package installation. They describe
this CPU environment, not a benchmark of the user's Mac. Local inference paid
API spend was zero. The assistant's subscription usage was not measurable here.

## Quality-preserving reductions

1. Cache audio by model revision, voice, text, instructions, seed and settings.
   Reuse accepted output; do not regenerate it just to change a visual.
2. Regenerate an affected phrase group, not isolated words or an entire course.
3. Use small previews for visual layout. Render full resolution after review.
4. Reuse tested animation components; don't rewrite their code for each lesson.
5. Retrieve only the lesson's relevant notes and prerequisite records.
6. Bound retries. Log why an output failed before producing another candidate.
7. Keep accepted lesson facts and source references in structured files so each
   edit does not require re-researching the whole module.
8. Use a stronger model for explanation and mathematical review when necessary;
   economise on routine formatting rather than cutting the accuracy checks.

Report cost per accepted minute and incremental edit cost separately. A cheap
failed voice is not the best value merely because it generates quickly.
