# Public speech provenance

The public speech clips use **Piper talesyntese (no_NO, medium)** from [rhasspy/piper-voices](https://huggingface.co/rhasspy/piper-voices). The repository's model metadata identifies its license as MIT. The exact voice revision used is **`6b9cfaacb4fb2e02a9621227e3c1a48bec9710c3`**, which contains the retrained voice and documents CC0 source datasets for both the Norwegian voice and its base voice.

- [Pinned talesyntese model card](https://huggingface.co/rhasspy/piper-voices/blob/6b9cfaacb4fb2e02a9621227e3c1a48bec9710c3/no/no_NO/talesyntese/medium/MODEL_CARD), preserved as [talesyntese-MODEL_CARD.md](talesyntese-MODEL_CARD.md).
- Norwegian training data: **National Library of Norway / Språkbanken, talesyntese**, [original resource catalogue URL](https://www.nb.no/sprakbanken/en/resource-catalogue/oai-nb-no-sbr-15/); license stated by the pinned model card: **CC0**. The legacy catalogue URL may move; the pinned model card records the provenance used here.
- Base voice: **rdh (nl_BE, medium)**, trained from scratch on [r-dh/dutch-vl-tts](https://github.com/r-dh/dutch-vl-tts), **CC0 1.0 Universal**. [Pinned rdh model card](https://huggingface.co/rhasspy/piper-voices/blob/6b9cfaacb4fb2e02a9621227e3c1a48bec9710c3/nl/nl_BE/rdh/medium/MODEL_CARD), preserved as [rdh-MODEL_CARD.md](rdh-MODEL_CARD.md).
- Model maintainer: **Michael Hansen / Rhasspy** and upstream contributors. The model is an external build dependency, downloaded into an ignored cache and verified against [voice.json](../voice.json). No model weights or training recordings are redistributed here.
- Synthesis engine: **OHF-Voice / Piper 1.9.3**, GPL-3.0-or-later, installed separately. Engine code and binaries are not bundled. The recordings contain newly synthesized readings of the deck text.

Generation uses length scale **1.1**, volume **0.8**, sentence silence **0.25 seconds**, and the voice's default noise settings. Each spoken part is synthesized separately, with 100 ms of leading silence and 150 ms of trailing silence to protect short word boundaries. MP3 encoding is mono, 22,050 Hz, 64 kbps. The exact scripts, model revision, cache signatures, file hashes, durations, peak/RMS levels, and clipping checks are recorded in each `audio-manifest.json`.

These recordings are synthetic reading support. They have not received human listening review, and **Bergen pronunciation/accent is unverified**. The regional references on the Bergen cards offer additional pronunciation context; their videos/audio are not downloaded or redistributed.

## Replacement of local system-voice audio

The earlier local study exports used Apple's Nora system voice. Apple's [macOS software license, section 2.F, “System Voices”](https://www.apple.com/legal/sla/docs/macOSTahoe.pdf) restricts recording/publishing/redistribution of those voices in public-sharing contexts. The public packages and media in this repository were therefore rebuilt with the pinned Piper voice. The original local files remain separate and are not committed here. This replacement applies to all three decks and to their embedded media and previews.

The earlier talesyntese revision, which referenced a different base voice, is not used. The pinned revision above explicitly documents the CC0 rdh base voice.
