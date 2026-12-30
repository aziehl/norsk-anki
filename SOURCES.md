# Sources, attribution, and modifications

These decks adapt the existing **Norsk Word of the Day** study data. Original app word IDs and canonical ranks are retained where available. Selection, teaching senses, primary forms, English learner notes, spelling-variant groups, word-family explanations, and thematic tags were edited for the decks. The verb deck contains 50 newly written Norwegian/English example pairs. The 500-word deck contains 451 new pairs and 49 reused from that verb deck. The Bergen examples, translations, and Bokmål comparisons were written for the Bergen deck. No Tatoeba sentence pairs are included.

The public snapshots preserve the resulting cards and lexical evidence without bundling the original app's raw corpus responses or unrelated content. Source versions below describe the inputs used by that original editorial pipeline; rebuilding the published decks uses the included `cards.json` snapshots.

## English Wiktionary and Kaikki

- Work: Norwegian Bokmål entries by **English Wiktionary contributors**.
- [English Wiktionary](https://en.wiktionary.org/) and [Kaikki.org / wiktextract Norwegian Bokmål extraction](https://kaikki.org/dictionary/Norwegian%20Bokm%C3%A5l/index.html).
- Wiktionary dump: **2026-07-06**; Kaikki extraction: **2026-07-09**.
- Original local extraction SHA-256: `53812cdf115ef0a2b8f4a3bcbe7c814912adc94db868c9f146fbe0556db1aeb9`.
- License: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Adapted material includes English lexical senses and inflections. Modifications include selecting learner senses and modern paradigms, distinguishing homonyms, correcting extraction fields, adding compound tense constructions, and writing new explanatory text. Each Bokmål card links to the corresponding entry and contributor history; `verbs.json` / `words.json` preserve source inflection evidence. Source evidence may include alternatives that are not taught on the card. Wiktionary/Kaikki example sentences and audio were not copied.

The Bergen `ræva` adjective card additionally references [Norwegian Wiktionary contributors, ræva](https://no.wiktionary.org/wiki/r%C3%A6va), with [contributor history](https://no.wiktionary.org/w/index.php?title=r%C3%A6va&action=history), under the same CC BY-SA 4.0 attribution. Its example and translation are new.

## Frequency: wordfreq

- **Robyn Speer**, [wordfreq](https://github.com/rspeer/wordfreq), revision [`912caf64b657478d1dff1138efdc078947d54bb1`](https://github.com/rspeer/wordfreq/tree/912caf64b657478d1dff1138efdc078947d54bb1).
- Data: CC BY-SA 4.0 with source-specific notices; upstream code: Apache-2.0.
- Required upstream attribution is preserved in [third_party/wordfreq-NOTICE.md](third_party/wordfreq-NOTICE.md).

The source app used Norwegian word-frequency evidence to order candidates. The decks retain its canonical rank and selection provenance. Raw wordfreq datasets and code are not included. Credit also belongs to the sources identified in that NOTICE: **Google Books Ngrams and Syntactic Ngrams, the University of Leeds Centre for Translation Studies / Leeds Internet Corpus, Wikipedia contributors, ParaCrawl, OPUS OpenSubtitles 2018 / OpenSubtitles, and Marc Brysbaert et al., creators of the freely available SUBTLEX word lists**. The NOTICE preserves the specific terms and links.

## Morphology: Universal Dependencies Norwegian Bokmål

- [UD Norwegian Bokmål](https://github.com/UniversalDependencies/UD_Norwegian-Bokmaal), revision [`396d11f0c2bd290a2a2711015c04ac25bc3dcc06`](https://github.com/UniversalDependencies/UD_Norwegian-Bokmaal/tree/396d11f0c2bd290a2a2711015c04ac25bc3dcc06).
- License: CC BY-SA 4.0.
- Contributors credited upstream: **Lilja Øvrelid, Fredrik Jørgensen, Petter Hohle, Thea Tollersrud, Ingerid Løyning Dale, Per Erik Solberg, and Andre Kåsen**.
- [Preserved upstream README](third_party/UD-Norwegian-Bokmaal-README.md) describes the Norwegian Dependency Treebank, National Library of Norway, University of Oslo collaboration, conversion, and bibliography.

The app pipeline used lemma, part-of-speech, and morphology evidence for candidate selection. Deck morphology and teaching senses were subsequently edited. Treebank sentences and raw corpus files are not included.

## Additional frequency evidence in the original app

[UiO Text Laboratory LIA dialect word lists](https://tekstlab.uio.no/dialektord) informed observed-form review in Bokmål and Bergen, retrieved **2026-09-29**. Raw response SHA-256 values were `c08c986e051a312cc36dbc5483d2a2e990637b791f58d3bd08e91cb909b1c725` (Bokmål) and `cbeb0ec633faf24a0c6dc8d61393ee3840b5b88a0bd28004d56ff2151257fbc6` (Bergen). The source page did not state a redistribution license. The public decks include neither those raw lists nor their separate source ranks/counts; only the app's canonical rank and project-authored teaching selection are retained. Bergen cards are thematically organized and do not claim a measured frequency ranking.

[Leipzig Corpora Collection](https://wortschatz.uni-leipzig.de/en/documentation), **Norwegian Bokmål Wikipedia 2014, 100K**, supplied supplemental discovery evidence to the original app pipeline under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The archive, retrieved **2026-09-29**, had SHA-256 `6571b72c984633a3db40bc16e0036db0734c6cbc4ce4b6a5226ee4a77adbddac`. Corpus sentences and separate source counts/ranks are not included in these decks. The credit is retained for provenance.

## Editorial references and Bergen vocabulary

[Bokmålsordboka / Ordbøkene](https://ordbokene.no/), maintained by **Språkrådet and Universitetet i Bergen**, was consulted to check senses, modal forms, permission constructions, directions, and spelling variants. Each applicable card links to its individual lookup. Definitions and example prose from these pages are not reproduced.

The Bergen selection also uses factual word/spelling checks against **Martin Skjekkeland / Store norske leksikon; Bergen kommune; Utdanning i Bergen; Study Bergen; brgnsr.no; Frode Bjerkestrand / Bergens Tidende; Bergens Tidende Brandstudio; Norwegian Language Learning; and Det Norske Akademis ordbok**. Exact URLs, source IDs, the contribution of each source, and notes about the authored examples are in [the Bergen attribution file](decks/Bergensk-Common-Words/ATTRIBUTION.md). Source article prose, ordering, and external example sentences were not reproduced. Some shared Norwegian swears are deliberately included and labeled; the deck does not claim that all vocabulary is exclusive to Bergen.

## Audio and packaging

All public audio is newly generated using **Piper talesyntese**, pinned to the model revision and hashes in [voice.json](voice.json). Its Norwegian dataset and Dutch base-voice dataset are CC0, as recorded in the preserved model cards. See [third_party/VOICE.md](third_party/VOICE.md) for full provenance and the public-audio replacement notice. No Apple system-voice clips are included.

Build-time tools: [genanki 0.13.1](https://github.com/kerrickstaley/genanki) (MIT), [Piper 1.9.3](https://github.com/OHF-Voice/piper1-gpl) (GPL-3.0-or-later), and [FFmpeg](https://ffmpeg.org/) with the LAME MP3 encoder (licenses depend on the installed build). These tools and their binaries are external dependencies and are not vendored in this repository or embedded in the `.apkg` files. The build script invokes the encoder and synthesis engine to create new speech from the included text.

## Redistribution

This collection is free software and open educational content. Original software, card templates/styles, and preview JavaScript are MIT-licensed. Deck content and generated audio are CC BY-SA 4.0. Both permit commercial use, modification, and redistribution under their respective terms. [LICENSE.md](LICENSE.md) specifies the component scopes; these grants retain the upstream attribution and ShareAlike obligations described here.

Retain the source credits, modification notices, per-card Wiktionary links/history, and applicable CC BY-SA 4.0 terms when redistributing deck content or adaptations. The deck selection and editorial presentation are modifications of the attributed inputs. License links and full CC BY-SA 4.0 legal text are included under [licenses/](licenses/). Third-party source notices retain their own terms. Sources do not sponsor or endorse these decks.
