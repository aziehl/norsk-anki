#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Norsk Anki contributors
"""Migrate whole-card recordings to independently replayable forms and examples."""

import copy
import hashlib
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ROW = re.compile(r'(<tr><th[^>]*>)(.*?)(</th><td>)(.*?)(</td></tr>)', re.S)
DESCRIPTIVE_ROWS = {"Bøyning", "Andre former"}


def plain_text(value):
    value = re.sub(r'\[sound:[^]]+\]', '', value)
    return html.unescape(re.sub(r'<[^>]*>', '', value)).strip()


def form_variants(value):
    """Expand noun article shorthand so each clip reads a complete form."""
    parts = [s.strip() for s in value.split(" / ")]
    if len(parts) > 1:
        last = re.fullmatch(r'(en|ei|et) (.+)', parts[-1])
        if last and all(part in {"en", "ei", "et"} for part in parts[:-1]):
            parts[:-1] = [part + " " + last.group(2) for part in parts[:-1]]
    return [p for p in parts if p and p not in {"—", "–", "-"}]


def split_card(original, entry):
    if "audioSegments" in original:
        return copy.deepcopy(original)
    card = copy.deepcopy(original)
    fields = card["fields"]
    stem = Path(card.pop("audioFile")).stem
    card.pop("audioScript", None)
    segments = []

    def segment(part_id, label, spoken, field):
        script = spoken.strip()
        if not script.endswith((".", "!", "?")):
            script += "."
        digest = hashlib.sha256(script.encode()).hexdigest()[:12]
        audio_file = stem + "__" + digest + ".mp3"
        segments.append({"id": part_id, "label": label, "field": field,
                         "script": script, "audioFile": audio_file})
        title = html.escape(label + ": " + spoken, quote=True)
        return ('<span class="audio-part" data-audio-label="' + title
                + '" title="' + title + '">[sound:' + audio_file + ']</span>')

    headword = entry.get("display", "å " + entry["lemma"])
    word_audio = segment("word", "Uttale", headword, "Audio")
    fields["Audio"] = '<span class="audio-label">Uttale</span> ' + word_audio
    example_field = "Example" if "Example" in fields else "Sentence"
    example = plain_text(fields[example_field])
    fields[example_field] = (html.escape(example) + " "
                             + segment("example", "Eksempel", example, example_field))
    principal = {}
    row_number = 0

    def annotate_row(match):
        nonlocal row_number
        label, value = plain_text(match[2]), plain_text(match[4])
        variants = form_variants(value)
        if label in DESCRIPTIVE_ROWS or not variants:
            return match[0]
        row_number += 1
        rendered = []
        for index, variant in enumerate(variants, 1):
            control = segment("form-" + str(row_number) + "-" + str(index), label,
                              variant, "Forms")
            principal.setdefault(variant.rstrip("!"), control)
            rendered.append('<span class="form-variant">' + html.escape(variant) + " " + control + '</span>')
        return match[1] + match[2] + match[3] + " / ".join(rendered) + match[5]

    if fields.get("Forms"):
        fields["Forms"] = ROW.sub(annotate_row, fields["Forms"])
    if fields.get("EnglishForms"):
        # These rows put the Norwegian principal form in the left-hand cell.
        def annotate_english(match):
            control = principal.get(plain_text(match[2]))
            return (match[1] + match[2] + " " + control + match[3] + match[4] + match[5]
                    if control else match[0])
        fields["EnglishForms"] = ROW.sub(annotate_english, fields["EnglishForms"])
    for field in ["Aliases", "Variants"]:
        if not fields.get(field):
            continue
        # The companion lexical snapshot retains the exact selected variants.
        variants = entry.get("aliases", [])
        if not variants:
            continue
        if field == "Aliases":
            variants = [headword] + variants
        parts = []
        for index, variant in enumerate(variants, 1):
            for subindex, spelling in enumerate(form_variants(variant), 1):
                control = segment(field.lower() + "-" + str(index) + "-" + str(subindex),
                                  "Variant", spelling, field)
                parts.append('<span class="form-variant">' + html.escape(spelling) + " " + control + '</span>')
        fields[field] = ('<div class="aliases"><div class="label">'
                         + ('Andre skrivemåter' if field == "Aliases" else 'Skrivemåter / utvalgte former')
                         + '</div>' + " / ".join(parts) + '</div>')
    card["audioSegments"] = segments
    return card


def validate_segments(card):
    segments = card["audioSegments"]
    if len(segments) < 2 or len({s["id"] for s in segments}) != len(segments):
        raise ValueError("Missing or duplicate speech parts")
    files = {}
    for part in segments:
        name = part["audioFile"]
        if Path(name).name != name or not name.endswith(".mp3") or not part["script"].strip():
            raise ValueError("Invalid speech part")
        if name in files and files[name] != part["script"]:
            raise ValueError("Conflicting speech scripts for " + name)
        files[name] = part["script"]
    references = re.findall(r'\[sound:([^]]+)\]', " ".join(card["fields"].values()))
    if set(references) != set(files):
        raise ValueError("Speech parts and replay controls do not match")
    return files


def main():
    for folder in sorted((ROOT / "decks").iterdir()):
        if not folder.is_dir():
            continue
        source = folder / ("verbs.json" if "Top-50" in folder.name else "words.json")
        evidence = json.loads(source.read_text(encoding="utf-8"))
        cards_path = folder / "cards.json"
        cards = json.loads(cards_path.read_text(encoding="utf-8"))
        if len(cards) != len(evidence["entries"]):
            raise ValueError("Card/evidence count mismatch")
        updated = []
        for card, entry in zip(cards, evidence["entries"]):
            card = split_card(card, entry)
            validate_segments(card)
            updated.append(card)
            entry.pop("audio", None)
            entry.pop("audioScript", None)
            entry["audioSegments"] = copy.deepcopy(card["audioSegments"])
        for path, data in [(cards_path, updated), (source, evidence)]:
            path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(folder.name + ": " + str(sum(len(c["audioSegments"]) for c in updated)) + " spoken parts")


if __name__ == "__main__":
    main()
