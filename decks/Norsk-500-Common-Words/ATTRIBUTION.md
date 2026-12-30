# Sources and modifications

The deck adapts the existing **Norsk Word of the Day** data in `NorskWordOfTheDay/Resources/words.json`, together with the project's local Kaikki dictionary extraction. Original app IDs and canonical ranks are retained in the export; requested additions without app entries receive stable export IDs. The source file hash and per-entry dictionary evidence are recorded in `words.json`.

**Lexical material:** English Wiktionary contributors, Norwegian Bokmål entries, via [Kaikki.org / wiktextract](https://kaikki.org/dictionary/Norwegian%20Bokm%C3%A5l/index.html), extraction 2026-07-09 from the 2026-07-06 Wiktionary dump. The local extraction's SHA-256 is `53812cdf115ef0a2b8f4a3bcbe7c814912adc94db868c9f146fbe0556db1aeb9`. Adapted Wiktionary lexical material is licensed under [Creative Commons Attribution-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-sa/4.0/). Each card links to its Wiktionary entry and contributor history. Preserve applicable attribution and ShareAlike terms when redistributing adapted lexical material.

Modifications include selecting learner senses, separating homonyms, correcting the part of speech for the taught use, selecting principal verb forms, grouping standard spelling variants, adding common compound tense patterns, correcting malformed dictionary extraction fields, and writing learner notes. The forms for *dra*, *rom*, *kort*, and several requested word-family additions received explicit corrections or supplements. Unselected source forms remain visible in the source evidence where available.

**Examples:** 451 Norwegian/English pairs were newly written for this deck, and 49 were reused from the preceding 50-verb study deck. No app-sourced Tatoeba or dictionary example sentences were retained in these 500 cards. Only notices applicable to these decks are included in [SOURCES.md](../../SOURCES.md).

**Frequency and morphology evidence:** [rspeer/wordfreq](https://github.com/rspeer/wordfreq), revision `912caf64b657478d1dff1138efdc078947d54bb1` (Apache-2.0 code; data CC BY-SA 4.0 with upstream notices), and [Universal Dependencies Norwegian Bokmål](https://github.com/UniversalDependencies/UD_Norwegian-Bokmaal), revision `396d11f0c2bd290a2a2711015c04ac25bc3dcc06` (CC BY-SA 4.0), as used by the existing content pipeline. This deck records the app's canonical rank; it does not redistribute raw LIA responses or their separate counts. See [SOURCES.md](../../SOURCES.md) and [wordfreq notices](../../third_party/wordfreq-NOTICE.md).

**Editorial references:** [Bokmålsordboka / Ordbøkene](https://ordbokene.no/), maintained by Språkrådet and Universitetet i Bergen. Consulted for the requested families and variants, including [imellom](https://ordbokene.no/bm/imellom), [gjennom/igjennom](https://ordbokene.no/bm/igjennom), [heldigvis](https://ordbokene.no/bm/heldigvis), [uheldigvis](https://ordbokene.no/bm/uheldigvis), [sannsynligvis](https://ordbokene.no/bm/sannsynligvis), [sannsynlig](https://ordbokene.no/bm/sannsynlig), [antakelig/antagelig](https://ordbokene.no/bm/antagelig), [høyre/høgre](https://ordbokene.no/bm/h%C3%B8gre), [sør/syd](https://ordbokene.no/bm/s%C3%B8r), [øst/aust](https://ordbokene.no/bm/%C3%B8st), [dit](https://ordbokene.no/bm/dit), and [gjennomgang](https://ordbokene.no/bm/gjennomgang). Definitions and example sentences from these reference pages were not copied.

**Audio:** Piper talesyntese (no_NO), encoded to MP3. See [voice provenance and licenses](../../third_party/VOICE.md).

**Packaging:** [genanki 0.13.1](https://github.com/kerrickstaley/genanki), MIT-licensed. The deck contains generated study data and media, not the library or audio-encoding executables.


Deck content and lexical adaptations: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Frequency evidence credits **Robyn Speer** and the upstream sources retained in [wordfreq-NOTICE.md](../../third_party/wordfreq-NOTICE.md). The public audio replaces the local Nora recordings; those recordings are not included.

Audio update: each displayed form/tense, selected spelling variant, and example is synthesized as a separate replayable part using the same pinned voice. Examples, lexical sources, and attribution remain as recorded above.

Free reuse: original software, card templates/styles, and preview JavaScript are MIT-licensed. Deck content and generated audio are CC BY-SA 4.0. Commercial use, modification, and redistribution are permitted under those terms; retain upstream credits and applicable ShareAlike obligations. See [LICENSE.txt](LICENSE.txt) and [the component license guide](../../LICENSE.md).
