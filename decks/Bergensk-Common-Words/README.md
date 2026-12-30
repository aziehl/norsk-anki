# Bergensk — common words and slang

Open **Bergensk-Words-and-Slang.apkg** in Anki to import **145 cards**: 130 word entries and 15 short slang expressions. Every heading is **one to three words**. The deck uses the same cream/green card design as the previous decks and has its own deck, model, and note IDs.

Each card contains:

- A Bergen word or short expression, with selected spellings/forms and a register label.
- A project-authored example in a readable Bergen-style spelling.
- An English meaning and example translation on the back.
- A Bokmål equivalent and a Bokmål version of the example, to clarify the dialect difference.
- Source links and synthetic reading audio.

The requested **eg, kordan, koffer, kor, and tjommi** are included, along with words such as **boss, bekkalokk, smau, kjik, bennaren, brelete, tidi, belite, sløkket, opplett,** and **slitan**. Short expressions include **gå mann, knall i padden, den e brun, kjusa deg, kule an, dryl'an,** and **høg på peren**. Longer expressions were excluded from the headings.

## Bergen usage and spelling

This is a curated study deck, not a claimed frequency-ranked “top 145.” It combines everyday speech forms, well-known Bergen vocabulary/slang, and some traditional local recognition words. **Tradisjonelt** marks traditional vocabulary; it does not mean every present-day Bergen speaker uses the word. **Fellesnorsk** identifies shared Norwegian vocabulary, including many common swears, rather than claiming those words originate in Bergen. Some western forms are explicitly marked as shared with Vestland.

Bergen dialect has no single standardized written spelling. Examples use a light, readable dialect style rather than a complete phonetic transcription. They consistently use features such as **eg, hon, e, va, ska, te, no,** and common-gender forms such as **jenten/stuen**, while retaining familiar spelling elsewhere. Actual pronunciation, verb endings, and choice of words vary by speaker, age, social setting, and variety of Bergen speech.

The **Skrivemåter / utvalgte former** field includes selected spelling variants and useful inflected forms. It is not a fabricated full conjugation table for every dialect word. The traditional **miste–mistar–mast–har muste** pattern is explicitly identified on the **mast** card. **Tjommi/kjommi**, **kordan/kossen**, **koffer/koffor/koffår**, and **dokkar/dokker/dåkkar** are grouped rather than counted as extra cards.

## Swears and colloquial words

Register labels are practical guides, not universal measurements:

| Label | Meaning |
| --- | --- |
| uformelt | Informal everyday usage |
| tradisjonelt | Traditional/local recognition vocabulary |
| mildt | Mild oath, childish body word, or mild insult |
| middels | Rude, coarse, or potentially insulting |
| sterkt | Strong swearing |
| svært sterkt | Very vulgar words/strong personal insults |

The deck includes **faen, helvete, jævlig, jævla, forbanna, satan, dæven, pokker, søren, fader, dritt, skit, ræv, ræva, kuk, pikk, fitte, føkk, bæsj,** and **dust**, with the taught meaning and usage made explicit. Many of these are shared Norwegian words used in Bergen. Tone and context can change their force substantially. **Ræva** is taught as the adjective “lousy”; **kuk/pikk** have body-word and insult uses; **fitte** is marked very vulgar and potentially sexist when directed at someone.

## Audio and preview

**Audio is synthesized reading support using Piper talesyntese (no_NO). Bergen pronunciation/accent is unverified.** The recordings read the chosen dialect spelling and example, but should not be treated as authentic Bergen pronunciation recordings. This limitation appears on the cards and preview. The linked Utdanning i Bergen/Study Bergen pages provide regional speaker videos for pronunciation reference; no third-party recordings were downloaded or redistributed.

The package embeds separate MP3 clips for each headword, selected variant/form, and example (mono, 22.05 kHz, 64 kbps). Each completed clip was decoded and checked for signal, duration, peak/RMS level, and clipping. Human listening was unavailable in the generation session. The exact scripts, file hashes, checks, and durations are recorded in `audio-manifest.json`.

Open **Preview.html** in a browser to search by Bergen spelling, English, or Bokmål, flip cards, and listen. Keep the `media/` directory alongside it. Filters cover **Bergen slang**, **swears & oaths**, **short expressions**, **everyday dialect forms**, **traditional words**, and **shared Norwegian words**. Keyboard: Space to flip, left/right arrows to move, `/` to search. The preview does not save study progress.

In Anki's browser, useful searches include `tag:bergen_slang`, `tag:banning`, `tag:kort_uttrykk`, `tag:grunnformer`, `tag:tradisjonelt`, and `tag:fellesnorsk`.

## Files and rebuilding

The `.apkg` contains the cards and audio. `Preview.html` and `media/` provide a searchable offline preview with tag filters. `Study-List.csv` is a plain bilingual list; the TSV contains HTML fields and tags for the custom note type installed by the package.

`cards.json` is the editable, self-contained build input, including all HTML fields, stable note GUIDs, tags, per-part media filenames, and exact spoken scripts in `audioSegments`. `deck.json` specifies IDs, fields, and templates; `card.css` specifies styling. The companion structured lexical JSON preserves forms, source evidence, and selection provenance. It is a snapshot for inspection; builds read `cards.json` directly.

See [the repository rebuild instructions](../../README.md#rebuild). To rebuild this deck after installing the root requirements:

```sh
.venv/bin/python scripts/build_decks.py --deck Bergensk-Common-Words
```

The builder reuses the included audio. Add `--generate-audio` to synthesize changed part scripts using the pinned Piper voice and an installed FFmpeg encoder. No original app checkout is required. `audio-manifest.json` records scripts, signatures, hashes, and signal checks; `validation.json` records package validation. Deck/model IDs and note GUIDs are stable so subsequent imports can match existing notes.

See [ATTRIBUTION.md](ATTRIBUTION.md), [SOURCES.md](../../SOURCES.md), and [LICENSE.md](../../LICENSE.md) for source credits, modifications, and redistribution terms.

## Replay one part

Click the play button beside the desired form or example. Each tense, slash-separated alternative, selected spelling variant, and example is an independent spoken part; identical forms may share the same recording. The headword button reads only the headword. Descriptive notes and absent forms have no play button.

Reimport this deck's updated `.apkg` and allow note/note-type updates to apply these controls to an existing import. IDs and field layout are retained. See [update and autoplay instructions](../../README.md#updating-an-existing-import).

## Free reuse

Software and presentation are **MIT**; study content and generated audio are **CC BY-SA 4.0**. Both permit commercial use, modification, and redistribution under their terms. Keep the applicable notices and source credits, and follow ShareAlike for content adaptations. See [LICENSE.txt](LICENSE.txt) and [the license guide](../../LICENSE.md).
