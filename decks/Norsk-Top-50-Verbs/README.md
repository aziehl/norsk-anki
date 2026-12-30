# Norsk Word of the Day — 50 common Bokmål verbs

Open **Norsk-Top-50-Verbs.apkg** in Anki to import the deck. It contains **50 notes, 50 Norwegian → English cards, and independently replayable audio for each form and example**. The media travel with the package; no voice service or internet connection is needed while studying.

Open **Preview.html** in a browser to browse all 50 cards, flip them, and play the audio. Keep the adjacent `media/` directory with the preview. Use Space to flip and the arrow keys to move. This preview is separate from Anki and does not record study progress.

## Card content

The front contains the Bokmål infinitive, present, past, present perfect, past perfect, imperative, past participle, present participle, and s-passive where used. For nonmodal verbs it also shows future, future perfect, conditional, and conditional perfect constructions. Each card has **one Norwegian example sentence**. The back gives the English meaning, translations of the four principal forms, the example's English translation, and usage notes.

Modal verbs have their principal forms plus common modal constructions instead of mechanically generated combinations such as *skal skulle*. English modals do not have a complete one-to-one tense correspondence with Norwegian. A dash marks a form that is absent or not ordinarily taught for that sense; it does not claim that no rare literary occurrence exists. Present participles often function as adjectives, sometimes with a distinct meaning. Norwegian does not use `-ende` as a general English-style progressive tense. Compound tense rows use `har` as the general perfect auxiliary; contextual `er` constructions are possible with some motion/change verbs. Adjectival gender/number agreement and every dialectal or historical spelling are outside this verb paradigm.

The primary modern form is shown in the tables; common alternative Bokmål spellings are listed below. Homonyms are separated by sense: *la* means let, *gjelde* means apply/be valid, and *klare* means manage. The raw source evidence is retained in `verbs.json`, including alternative forms that were excluded from the learning card because they belong to another sense or are historical.

Requested vocabulary is covered as follows:

| English | Card |
| --- | --- |
| walk; go | **gå** — går, gikk, har gått |
| can; could | **kunne** — kan, kunne, har kunnet |
| should; ought to | **burde** — bør, burde, har burdet |
| shall; be going to; be supposed to | **skulle** — skal, skulle, har skullet |
| be allowed to | **få**, especially *få lov til å* |
| allow; allowed | **tillate** — tillater, tillot, har tillatt; *er tillatt* |
| drive | **kjøre** — kjører, kjørte, har kjørt |

## Selection and audio

Selection uses the existing app's `NorskWordOfTheDay/Resources/words.json`, sorted by its `rank`: **the first 48 entries marked `verb`, plus the requested kjøre and tillate**. Those two replace jobbe and tenke from the unmodified first 50. This is a frequency-informed study selection, not a claim to be a universal corpus-independent top 50. The source ranks and stable word IDs are retained per card.

Audio is synthetic Norwegian speech from **Piper talesyntese (no_NO)**, encoded as mono 22.05 kHz / 64 kbps MP3. Each primary form, compound-tense construction, and Norwegian example has its own clip and adjacent replay button. Extra alternative spellings and explanatory modal patterns remain printed on the card. Every clip was decoded and checked for signal, duration, and clipping; human listening was not performed. The audio also appears as separate files in `media/`. See [voice provenance](../../third_party/VOICE.md).

## Files and rebuilding

The `.apkg` contains the cards and audio. `Preview.html` and `media/` provide a searchable offline preview with tag filters. `Study-List.csv` is a plain bilingual list; the TSV contains HTML fields and tags for the custom note type installed by the package.

`cards.json` is the editable, self-contained build input, including all HTML fields, stable note GUIDs, tags, per-part media filenames, and exact spoken scripts in `audioSegments`. `deck.json` specifies IDs, fields, and templates; `card.css` specifies styling. The companion structured lexical JSON preserves forms, source evidence, and selection provenance. It is a snapshot for inspection; builds read `cards.json` directly.

See [the repository rebuild instructions](../../README.md#rebuild). To rebuild this deck after installing the root requirements:

```sh
.venv/bin/python scripts/build_decks.py --deck Norsk-Top-50-Verbs
```

The builder reuses the included audio. Add `--generate-audio` to synthesize changed part scripts using the pinned Piper voice and an installed FFmpeg encoder. No original app checkout is required. `audio-manifest.json` records scripts, signatures, hashes, and signal checks; `validation.json` records package validation. Deck/model IDs and note GUIDs are stable so subsequent imports can match existing notes.

See [ATTRIBUTION.md](ATTRIBUTION.md), [SOURCES.md](../../SOURCES.md), and [LICENSE.md](../../LICENSE.md) for source credits, modifications, and redistribution terms.

## Replay one part

Click the play button beside the desired form or example. Each tense, slash-separated alternative, selected spelling variant, and example is an independent spoken part; identical forms may share the same recording. The headword button reads only the headword. Descriptive notes and absent forms have no play button.

Reimport this deck's updated `.apkg` and allow note/note-type updates to apply these controls to an existing import. IDs and field layout are retained. See [update and autoplay instructions](../../README.md#updating-an-existing-import).

## Free reuse

Software and presentation are **MIT**; study content and generated audio are **CC BY-SA 4.0**. Both permit commercial use, modification, and redistribution under their terms. Keep the applicable notices and source credits, and follow ShareAlike for content adaptations. See [LICENSE.txt](LICENSE.txt) and [the license guide](../../LICENSE.md).
