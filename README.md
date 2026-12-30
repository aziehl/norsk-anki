# Norsk Anki

Three Norwegian → English flashcard decks, with forms, one example sentence per card, an English meaning and example translation on the back, and embedded Norwegian speech.

| Deck | Cards | Download |
| --- | ---: | --- |
| [50 common Bokmål verbs](decks/Norsk-Top-50-Verbs/) | 50 | [Norsk-Top-50-Verbs.apkg](decks/Norsk-Top-50-Verbs/Norsk-Top-50-Verbs.apkg?raw=true) |
| [500 common Bokmål words](decks/Norsk-500-Common-Words/) | 500 | [Norsk-500-Common-Words.apkg](decks/Norsk-500-Common-Words/Norsk-500-Common-Words.apkg?raw=true) |
| [Bergensk words and slang](decks/Bergensk-Common-Words/) | 145 | [Bergensk-Words-and-Slang.apkg](decks/Bergensk-Common-Words/Bergensk-Words-and-Slang.apkg?raw=true) |

Download an `.apkg` and open it in Anki. Each package includes its audio; studying works offline. Each deck also includes a searchable `Preview.html`, a CSV study list, and an HTML-field TSV export. Keep `media/` beside the preview when opening it locally. The `.apkg` is the recommended import; TSV import requires the matching custom note type and separate media copying.

The verb selection is the original Norsk Word of the Day app's 48 highest-ranked verbs plus **kjøre** and **tillate**. Cards include principal forms, relevant participles/passives, compound tense constructions, and usage notes. **Gå, kunne, burde, skulle, få, tillate,** and **kjøre** cover the requested movement, modal, and permission senses.

The 500-word selection combines 450 entries from the app's original top 500 with 50 word-family and direction additions. It includes **mellom, gjennom, heldigvis, sannsynligvis**, related words, common standard variants, and 62 direction/location cards. These are curated frequency-informed selections, rather than universal corpus rankings.

The Bergen deck contains **130 word entries and 15 short expressions**, each one to three words, including **eg, kordan, koffer, kor, tjommi**, local slang, colloquial words, and common swears. It distinguishes local, traditional, western, and shared Norwegian usage and includes register labels and Bokmål comparisons. Bergen spelling and usage vary by speaker.

Audio is newly synthesized with **Piper talesyntese (no_NO)**. It reads the Norwegian word/forms and example. **The Bergen recordings are reading support; their Bergen pronunciation/accent has not been verified.** All 695 clips were decoded and checked for signal, duration, and clipping; human listening was not performed. The public files replace the earlier local Apple Nora recordings because of the system-voice publication restrictions described in [VOICE.md](third_party/VOICE.md).

## Sources and licensing

[SOURCES.md](SOURCES.md) records source versions, credits, modifications, and licenses. Each deck has an `ATTRIBUTION.md`, and every card includes its references. Wiktionary contributor/history links and ShareAlike notices are retained. Required **Robyn Speer / wordfreq**, upstream corpus, and Universal Dependencies credits are included. All example sentences and translations were written for these decks; Tatoeba examples and external pronunciation recordings are not included.

Deck content and lexical adaptations are **CC BY-SA 4.0**; build code is **MIT**. See [LICENSE.md](LICENSE.md). Speech model and dataset provenance are documented separately in [third_party/VOICE.md](third_party/VOICE.md). Upstream references do not imply endorsement.

## Rebuild

Python 3.9 or newer is required. The committed media allow package rebuilding without synthesis, a model download, or the original app checkout:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/build_decks.py
```

To build one deck, add `--deck Norsk-Top-50-Verbs`, `--deck Norsk-500-Common-Words`, or `--deck Bergensk-Common-Words`.

For speech generation, install FFmpeg with `libmp3lame` support and make `ffmpeg` available on PATH, then run:

```sh
.venv/bin/python scripts/build_decks.py --generate-audio
```

Use `--encoder /path/to/ffmpeg` if needed. The builder downloads the pinned, checksum-verified Piper model into the ignored `.cache/piper/` directory. Unchanged audio is reused. `--check-audio` decodes and signal-checks cached clips again. Engine/model binaries are not committed. The packages are not expected to be byte-identical across rebuilds because Anki timestamps and speech synthesis can vary.

`cards.json` is the editable build input for each deck: ordered HTML fields, tags, stable GUIDs, media filename, and the exact plain-text speech script. `deck.json` holds the deck/model IDs, field order, and templates; `card.css` holds the visual design. Update the relevant `audioScript` when editing spoken content and use `--generate-audio`. `verbs.json` / `words.json` retain the original structured lexical evidence and selection provenance as companion snapshots; the builder reads `cards.json` directly. The original app and its large dictionary/corpus downloads are not needed.

Stable deck/model IDs and GUIDs are retained from the local decks so imports can update existing notes. The three decks use separate note IDs and media prefixes. The build checks card counts, field layouts, unique GUIDs, SQLite integrity, sound references, audio hashes, and every embedded media file byte for byte. Results are recorded in each deck's `validation.json` and `audio-manifest.json`.
