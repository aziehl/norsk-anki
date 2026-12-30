# Norsk — 500 common Bokmål words

Open **Norsk-500-Common-Words.apkg** in Anki to import **500 notes and 500 Norwegian → English cards**, with **separate replay controls for words, forms, variants, and examples**. This is a separate deck from the earlier 50-verb deck, with separate note IDs and media filenames.

Each front shows a Norwegian word, relevant forms and spelling variants, and **one Norwegian example**. Flip the card for its **English meaning and the example's English translation**. Verbs have their principal forms plus an expandable full learner paradigm; nouns show gender and singular/plural forms; adjectives show relevant agreement and comparison forms. Pronouns include useful subject, object, and possessive forms. Uninflected words are identified as such.

**Preview.html** is an interactive browser preview of all 500 cards. It supports Norwegian/English search, card flipping, audio playback, and filters for directions, requested word families, and parts of speech. Keep the `media/` directory beside it. Keyboard shortcuts: Space to flip, left/right arrows to move, and `/` to search. The preview does not record Anki review progress.

## Selection

The deck combines **450 of the app's original top 500 words** with **50 additions** for the requested word families and directions. It includes the first 441 app entries by canonical rank, nine additional everyday words from that same original top 500, and the 50 additions. The result is exactly 500 distinct headword cards. It is a personalized frequency-based study selection rather than an unmodified corpus top 500. `words.json` preserves the original app IDs/ranks where available and marks requested additions.

The requested spellings have been normalized to **mellom**, **gjennom**, **heldigvis**, and **sannsynligvis**. Misspellings are not taught as alternative Norwegian forms. Standard spelling variants share a card, while selected related words have their own cards:

| Main word/family | Included forms and related words |
| --- | --- |
| mellom | imellom, innimellom; between versus occasionally/in between |
| gjennom | igjennom, gjennomføre, gjennomgå, gjennomgang |
| heldig | heldig, heldige, heldigere, heldigst, heldigste; heldigvis, uheldig, uheldigvis, dessverre |
| sannsynlig | sannsynlig, sannsynlige, mer/mest sannsynlig; sannsynligvis, usannsynlig, sannsynlighet |
| probability expressions | antakelig/antagelig, trolig, muligens, kanskje, with differences explained |
| directions | 62 direction/location cards, including compass points, left/right, forward/backward, and movement/location pairs |

Common standard inflections and selected spelling variants are included. Word-family notes distinguish inflections, spelling variants, derivations, opposites, and near-synonyms. These are not claims to enumerate every possible compound, historical spelling, or dialect form. Bokmål is the main written standard throughout.

See **Word-Families-and-Directions.md** for a compact reference to the requested families and direction contrasts. In Anki's browser, search `tag:directions`, `tag:family`, `tag:spelling_variants`, or `tag:requested_addition` to find these groups.

## Examples and forms

All 500 cards have a project-authored example and English translation: 451 pairs were written for this export and 49 were carried forward from the preceding 50-verb study deck. Existing Wiktionary/Tatoeba example text from the app was replaced. The app's dictionary forms and senses were checked for common mismatches, with explicit corrections for homonyms such as **rom** (room, not rum), **la** (let, not load), and **gjelde** (apply/be valid), and for frequent uses such as **lære** (learn/teach), **drive** (run/operate), and **lure på** (wonder).

The noun tables distinguish articles/gender from forms. Abstract and mass nouns may have no ordinary plural in the taught sense. Some noun plurals are relevant only to countable or related senses. Comparisons and participles can also have specialized meanings. A dash in a verb table marks an absent or uncommon form not taught for that sense.

Norwegian uses the same finite verb form for every subject. Compound tense rows are constructions rather than additional inflectional endings: `skal` often expresses a plan/obligation, and `vil` can express a prediction. Modal verbs are handled separately. Present participles do not act as a general equivalent of the English progressive tense. Adjectival gender/number agreement of past participles is outside the verb paradigm.

## Audio

Audio uses **Piper talesyntese (no_NO)**. The word, each displayed form/tense, selected spelling variants, and example sentence have separate clips and replay buttons. Explanatory notes remain printed on the card. Recordings are synthetic speech, encoded as mono MP3 at 22.05 kHz / 64 kbps, and work offline after import. See [voice provenance](../../third_party/VOICE.md).

Every MP3 was decoded and checked for duration, non-silent signal, peak level, RMS, and clipping. Human listening was unavailable in the generation session. `audio-manifest.json` records the exact spoken script, checks, duration, and file hash of each clip.

## Files and rebuilding

The `.apkg` contains the cards and audio. `Preview.html` and `media/` provide a searchable offline preview with tag filters. `Study-List.csv` is a plain bilingual list; the TSV contains HTML fields and tags for the custom note type installed by the package.

`cards.json` is the editable, self-contained build input, including all HTML fields, stable note GUIDs, tags, per-part media filenames, and exact spoken scripts in `audioSegments`. `deck.json` specifies IDs, fields, and templates; `card.css` specifies styling. The companion structured lexical JSON preserves forms, source evidence, and selection provenance. It is a snapshot for inspection; builds read `cards.json` directly.

See [the repository rebuild instructions](../../README.md#rebuild). To rebuild this deck after installing the root requirements:

```sh
.venv/bin/python scripts/build_decks.py --deck Norsk-500-Common-Words
```

The builder reuses the included audio. Add `--generate-audio` to synthesize changed part scripts using the pinned Piper voice and an installed FFmpeg encoder. No original app checkout is required. `audio-manifest.json` records scripts, signatures, hashes, and signal checks; `validation.json` records package validation. Deck/model IDs and note GUIDs are stable so subsequent imports can match existing notes.

See [ATTRIBUTION.md](ATTRIBUTION.md), [SOURCES.md](../../SOURCES.md), and [LICENSE.md](../../LICENSE.md) for source credits, modifications, and redistribution terms.

## Replay one part

Click the play button beside the desired form or example. Each tense, slash-separated alternative, selected spelling variant, and example is an independent spoken part; identical forms may share the same recording. The headword button reads only the headword. Descriptive notes and absent forms have no play button.

Reimport this deck's updated `.apkg` and allow note/note-type updates to apply these controls to an existing import. IDs and field layout are retained. See [update and autoplay instructions](../../README.md#updating-an-existing-import).

## Free reuse

Software and presentation are **MIT**; study content and generated audio are **CC BY-SA 4.0**. Both permit commercial use, modification, and redistribution under their terms. Keep the applicable notices and source credits, and follow ShareAlike for content adaptations. See [LICENSE.txt](LICENSE.txt) and [the license guide](../../LICENSE.md).
