# Sources, modifications, and licenses

This study deck adapts the existing **Norsk Word of the Day** dataset. App IDs, frequency order, and source inflections are preserved in `verbs.json`. Primary forms, learner meanings, and grammatical notes were edited for the deck; all 50 example sentences and their English translations were newly written for this export. Existing Tatoeba example sentences were not copied.

**Lexical material:** English Wiktionary contributors, Norwegian Bokmål verb entries, via [Kaikki.org / wiktextract](https://kaikki.org/dictionary/Norwegian%20Bokm%C3%A5l/index.html), extraction dated 2026-07-09 from the Wiktionary dump dated 2026-07-06, as recorded in the project's source ledger. The local extraction has SHA-256 `53812cdf115ef0a2b8f4a3bcbe7c814912adc94db868c9f146fbe0556db1aeb9`. English Wiktionary-derived lexical adaptations are distributed under [Creative Commons Attribution-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-sa/4.0/). Every card links to its Wiktionary entry and contributor history. Retain attribution and the applicable ShareAlike terms when redistributing adapted lexical content. Modifications include choosing a modern principal paradigm, separating homonyms, omitting historical alternatives from the card, adding compound tense patterns, and writing learner explanations.

**Frequency and morphology evidence:** the project uses [rspeer/wordfreq](https://github.com/rspeer/wordfreq) at revision `912caf64b657478d1dff1138efdc078947d54bb1` (code Apache-2.0; included frequency data CC BY-SA 4.0 with additional upstream notices) and [Universal Dependencies Norwegian Bokmål](https://github.com/UniversalDependencies/UD_Norwegian-Bokmaal) at revision `396d11f0c2bd290a2a2711015c04ac25bc3dcc06` (CC BY-SA 4.0). The deck retains the app's canonical rank rather than exporting raw LIA response data or its separate counts. See [SOURCES.md](../../SOURCES.md) and [third_party/wordfreq-NOTICE.md](../../third_party/wordfreq-NOTICE.md) for source versions, contributors, and upstream credits.

**Editorial verification:** [Bokmålsordboka / Ordbøkene](https://ordbokene.no/), maintained by Språkrådet and Universitetet i Bergen, was consulted for the requested modal and permission senses. See [kunne](https://ordbokene.no/bm/kunne), [burde](https://ordbokene.no/bm/burde), [skulle](https://ordbokene.no/bm/skulle), [få](https://ordbokene.no/bm/f%C3%A5), [tillate](https://ordbokene.no/bm/tillate), and [kjøre](https://ordbokene.no/bm/kj%C3%B8re). Definitions and example sentences from these pages were not reproduced. Each card also provides its corresponding reference link.

**Speech:** Piper talesyntese (no_NO). See [voice provenance and licenses](../../third_party/VOICE.md). These are newly synthesized readings, not Apple system-voice recordings.

**Packaging:** built with [genanki 0.13.1](https://github.com/kerrickstaley/genanki), MIT license. The deck contains generated study data and MP3 media, not the genanki library itself.


Deck content and lexical adaptations: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Frequency evidence credits **Robyn Speer** and the upstream sources retained in [wordfreq-NOTICE.md](../../third_party/wordfreq-NOTICE.md). The public audio replaces the local Nora recordings; those recordings are not included.

Audio update: each displayed form/tense, selected spelling variant, and example is synthesized as a separate replayable part using the same pinned voice. Examples, lexical sources, and attribution remain as recorded above.

Free reuse: original software, card templates/styles, and preview JavaScript are MIT-licensed. Deck content and generated audio are CC BY-SA 4.0. Commercial use, modification, and redistribution are permitted under those terms; retain upstream credits and applicable ShareAlike obligations. See [LICENSE.txt](LICENSE.txt) and [the component license guide](../../LICENSE.md).
