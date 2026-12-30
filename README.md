# Norsk Anki

**Free software and open educational content:** [MIT software](LICENSE) · [CC BY-SA 4.0 decks and audio](LICENSE.md). Personal, educational, and commercial use, modification, and redistribution are permitted under these terms.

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

Audio is newly synthesized with **Piper talesyntese (no_NO)**. Each headword, displayed form/tense, spelling variant, and example has its own replay control. Click the button beside the part you want to hear; a tense button reads only that form. **The Bergen recordings are reading support; their Bergen pronunciation/accent has not been verified.** All clips are decoded and checked for signal, duration, and clipping; human listening was not performed. The public files replace the earlier local Apple Nora recordings because of the system-voice publication restrictions described in [VOICE.md](third_party/VOICE.md).

## Sources and licensing

[SOURCES.md](SOURCES.md) records source versions, credits, modifications, and licenses. Each deck has an `ATTRIBUTION.md`, and every card includes its references. Wiktionary contributor/history links and ShareAlike notices are retained. Required **Robyn Speer / wordfreq**, upstream corpus, and Universal Dependencies credits are included. All example sentences and translations were written for these decks; Tatoeba examples and external pronunciation recordings are not included.

Software, card templates/styles, and browser-preview JavaScript are **MIT**. Deck content, examples/translations, and generated speech are **CC BY-SA 4.0**. Both licenses allow commercial use. Retain the applicable notices and source credits, and distribute content adaptations under the required ShareAlike terms. See [LICENSE.md](LICENSE.md) for the component-by-component scope and full license texts. Speech model and dataset provenance are documented separately in [third_party/VOICE.md](third_party/VOICE.md). Upstream references do not imply endorsement.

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

`cards.json` is the editable build input for each deck: ordered HTML fields, tags, stable GUIDs, and `audioSegments` with a label, filename, and exact spoken script for each replayable part. `deck.json` holds the deck/model IDs, field order, and templates; `card.css` holds the visual design. Update the relevant `audioSegments[].script` and matching replay reference when editing spoken content and use `--generate-audio`. `verbs.json` / `words.json` retain the original structured lexical evidence and selection provenance as companion snapshots; the builder reads `cards.json` directly. The original app and its large dictionary/corpus downloads are not needed.

Stable deck/model IDs and GUIDs are retained from the local decks so imports can update existing notes. The three decks use separate note IDs and media prefixes. The build checks card counts, field layouts, unique GUIDs, SQLite integrity, sound references, audio hashes, and every embedded media file byte for byte. Results are recorded in each deck's `validation.json` and `audio-manifest.json`.

## Updating an existing import

Download and import the new `.apkg` for each deck. The update keeps the same deck/model IDs, field names/order, and note GUIDs. It replaces the whole-card narration with individual replay controls without adding study cards. In Anki's import dialog, allow updates to existing notes and note types; choose **Always** if your local edits would otherwise prevent the update. Your personal edits may be overwritten when choosing Always. [Anki's packaged-deck update documentation](https://docs.ankiweb.net/manual/importing/packaged-decks) explains the available options and review-history handling.

The buttons beside **Presens**, **Preteritum**, **Presens perfektum**, and the other displayed forms play that form alone. Slash-separated alternatives have separate buttons. Noun/article alternatives such as `ei / en bok` are displayed and spoken as `ei bok` and `en bok`. Headword pronunciation, selected spelling variants, and the example sentence can be replayed separately in all three decks. Descriptive notes, absent forms, and English translations are not read by these buttons.

Anki's deck setting **Don't play audio automatically** can be enabled for click-only listening. Without it, Anki may play the card's clips automatically in template order; individual replay buttons still work. The browser preview plays only the clicked part and stops any previous clip when another part is selected. [Anki deck audio options](https://docs.ankiweb.net/manual/deck-options) describe autoplay settings.

To run the audio-segmentation regression checks:

```sh
.venv/bin/python -m unittest discover -s tests -v
```
