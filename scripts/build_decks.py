#!/usr/bin/env python3
"""Build the three Anki decks from the editable, self-contained card snapshots."""

import argparse
import array
import csv
import hashlib
import html
import json
import math
import re
import shutil
import sqlite3
import subprocess
import tempfile
import urllib.request
import wave
import zipfile
from pathlib import Path

import genanki

ROOT = Path(__file__).resolve().parents[1]
DECKS = ROOT / "decks"
SYNTHESIS = {"length_scale": 1.1, "volume": 0.8, "sentence_silence": 0.25}


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def audio_signature(card, voice):
    settings = {"script": card["audioScript"], "voice": voice, "synthesis": SYNTHESIS,
                "engine": "piper-tts==1.9.3", "encoding": "mp3-mono-22050-64k-v1"}
    return hashlib.sha256(json.dumps(settings, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def load_voice(cache, info):
    from piper_tts import PiperVoice

    cache.mkdir(parents=True, exist_ok=True)
    for name, expected in info["files"].items():
        target = cache / name
        if not target.exists():
            pending = cache / (name + ".download")
            urllib.request.urlretrieve(info["downloadBase"] + name, pending)
            require(sha256(pending) == expected, "Voice download checksum mismatch: " + name)
            pending.replace(target)
        require(sha256(target) == expected, "Voice checksum mismatch: " + name)
    return PiperVoice.load(cache / info["modelFile"])


def inspect_audio(path, encoder):
    with tempfile.TemporaryDirectory() as temp:
        raw = Path(temp) / "decoded.wav"
        subprocess.run([encoder, "-v", "error", "-y", "-i", str(path),
                        "-c:a", "pcm_s16le", str(raw)], check=True, capture_output=True, timeout=60)
        with wave.open(str(raw)) as wav:
            require(wav.getnchannels() == 1 and wav.getsampwidth() == 2
                    and wav.getframerate() == 22050, "Unexpected audio format: " + path.name)
            seconds = wav.getnframes() / wav.getframerate()
            samples = array.array("h", wav.readframes(wav.getnframes()))
    require(bool(samples), "Empty audio: " + path.name)
    peak = max(abs(s) for s in samples)
    rms = math.sqrt(sum(s * s for s in samples) / len(samples))
    clipped = sum(abs(s) >= 32767 for s in samples)
    require(seconds > 0.5 and peak > 200 and rms > 30 and clipped < len(samples) * 0.001,
            "Audio signal check failed: " + path.name)
    return {"seconds": round(seconds, 3), "bytes": path.stat().st_size,
            "sha256": sha256(path), "peakDbFS": round(20 * math.log10(peak / 32768), 2),
            "rmsDbFS": round(20 * math.log10(rms / 32768), 2), "clippedSamples": clipped}


def ensure_audio(card, folder, manifest, info, args, voice_holder):
    name = card["audioFile"]
    require(Path(name).name == name and name.endswith(".mp3"), "Invalid media filename")
    target = folder / "media" / name
    signature = audio_signature(card, info)
    previous = manifest.get(name, {})
    valid = (target.exists() and previous.get("signature") == signature
             and previous.get("sha256") == sha256(target))
    if not valid:
        require(args.generate_audio, "Audio missing or changed for " + name + "; use --generate-audio")
        if not voice_holder:
            voice_holder.append(load_voice(args.voice_cache, info))
        from piper_tts import SynthesisConfig

        with tempfile.TemporaryDirectory() as temp:
            raw = Path(temp) / "speech.wav"
            with wave.open(str(raw), "wb") as wav:
                voice_holder[0].synthesize_wav(card["audioScript"], wav,
                                              syn_config=SynthesisConfig(**SYNTHESIS))
            pending = target.with_suffix(".pending.mp3")
            subprocess.run([args.encoder, "-v", "error", "-y", "-i", str(raw),
                            "-c:a", "libmp3lame", "-b:a", "64k", "-ac", "1", "-ar", "22050",
                            str(pending)], check=True, capture_output=True, timeout=60)
            checks = inspect_audio(pending, args.encoder)
            pending.replace(target)
        manifest[name] = {"script": card["audioScript"], "signature": signature,
                          "voice": info["name"], "modelRevision": info["revision"],
                          "synthesis": SYNTHESIS, **checks}
        write_json(folder / "audio-manifest.json", manifest)
    elif args.check_audio:
        checks = inspect_audio(target, args.encoder)
        require(checks["sha256"] == previous["sha256"], "Audio changed during validation")
    return target


def render(template, fields):
    result = template
    for key, value in fields.items():
        result = result.replace("{{" + key + "}}", value)
    require(not re.search(r"\{\{[^}]+\}\}", result), "Unresolved card template field")
    return re.sub(r"\[sound:([^]]+)\]", lambda m: '<audio controls preload="none" src="media/'
                  + html.escape(m.group(1), quote=True) + '"></audio>', result)


def write_preview(folder, schema, cards, css):
    template = schema["templates"][0]
    data = [{"label": html.unescape(c["fields"].get("Word", c["fields"].get("Lemma", ""))),
             "front": render(template["qfmt"], c["fields"]),
             "back": render(template["afmt"], c["fields"]), "tags": c["tags"],
             "search": html.unescape(" ".join(c["fields"].values())).lower()}
            for c in cards]
    payload = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    title = html.escape(schema["title"])
    preview = """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>__TITLE__</title>
<style>__CSS__
body{margin:0;background:#f3f1e9;color:#183b36;font:16px system-ui}
nav{padding:14px;display:flex;flex-wrap:wrap;gap:8px;max-width:850px;margin:auto}
button,input,select{padding:9px;border:1px solid #acb9aa;border-radius:6px;font:inherit}
input{flex:1;min-width:140px}#card{max-width:800px;margin:auto}#status{padding:8px}
footer{max-width:800px;margin:16px auto;padding:14px;font-size:13px}
</style><nav aria-label="Study controls"><input id="search" placeholder="Search words or translations" aria-label="Search">
<select id="tag" aria-label="Filter by tag"><option value="">All tags</option></select>
<select id="word" aria-label="Choose card"></select><button id="prev">←</button>
<button id="flip">Show English</button><button id="next">→</button><span id="status" aria-live="polite"></span></nav>
<article class="card" id="card"></article><footer>__TITLE__ · Synthetic Piper talesyntese reading support.
Bergen accent is unverified. Space: flip; arrows: previous/next; /: search.
Source credits are on each card and in ATTRIBUTION.md. This preview does not save study progress.</footer>
<script>const cards=__DATA__;
const search=document.getElementById('search'),tag=document.getElementById('tag'),word=document.getElementById('word'),
card=document.getElementById('card'),status=document.getElementById('status'),flip=document.getElementById('flip');
let ids=[],current=0,back=false;
for(const name of [...new Set(cards.flatMap(c=>c.tags))].sort()){const o=document.createElement('option');o.value=name;o.textContent=name;tag.append(o)}
function draw(){for(const a of card.querySelectorAll('audio'))a.pause();
if(!ids.length){card.textContent='No matching cards.';status.textContent='0';return}
const i=ids[current];word.value=i;card.innerHTML=back?cards[i].back:cards[i].front;
flip.textContent=back?'Show Norwegian':'Show English';status.textContent=(current+1)+' / '+ids.length}
function apply(){const q=search.value.toLocaleLowerCase('nb');ids=cards.map((c,i)=>({c,i})).filter(({c})=>c.search.includes(q)&&(!tag.value||c.tags.includes(tag.value))).map(({i})=>i);
word.replaceChildren();for(const i of ids){const o=document.createElement('option');o.value=i;o.textContent=(i+1)+' · '+cards[i].label;word.append(o)}current=0;back=false;draw()}
function move(n){if(!ids.length)return;current=(current+n+ids.length)%ids.length;back=false;draw()}
search.oninput=apply;tag.onchange=apply;word.onchange=()=>{current=ids.indexOf(Number(word.value));back=false;draw()};
flip.onclick=()=>{back=!back;draw()};document.getElementById('prev').onclick=()=>move(-1);document.getElementById('next').onclick=()=>move(1);
document.addEventListener('keydown',e=>{if(/INPUT|SELECT|TEXTAREA/.test(document.activeElement.tagName))return;
if(e.code==='Space'){e.preventDefault();flip.click()}if(e.code==='ArrowLeft')move(-1);if(e.code==='ArrowRight')move(1);if(e.key==='/'){e.preventDefault();search.focus()}});apply();</script></html>
"""
    preview = preview.replace("__TITLE__", title).replace("__CSS__", css).replace("__DATA__", payload)
    (folder / "Preview.html").write_text(preview, encoding="utf-8")


def validate_package(path, folder, schema, cards, media):
    with zipfile.ZipFile(path) as archive, tempfile.TemporaryDirectory() as temp:
        require(archive.testzip() is None, "Corrupt package")
        packaged_media = read_json_bytes(archive.read("media"))
        require(set(packaged_media.values()) == {p.name for p in media}, "Media list mismatch")
        dbpath = Path(temp) / "collection.anki2"
        dbpath.write_bytes(archive.read("collection.anki2"))
        with sqlite3.connect(dbpath) as db:
            require(db.execute("pragma integrity_check").fetchone()[0] == "ok", "SQLite corruption")
            for table in ["notes", "cards"]:
                require(db.execute("select count(*) from " + table).fetchone()[0] == len(cards),
                        "Incorrect " + table + " count")
            require(db.execute("select count(distinct guid) from notes").fetchone()[0] == len(cards),
                    "Duplicate note GUID")
            for (fields,) in db.execute("select flds from notes"):
                values = fields.split("\x1f")
                require(len(values) == len(schema["fields"]), "Field count mismatch")
                require(len(re.findall(r"\[sound:[^]]+\]", fields)) == 1, "Missing audio reference")
                for name in re.findall(r"\[sound:([^]]+)\]", fields):
                    require(name in packaged_media.values(), "Missing embedded audio")
        for member, name in packaged_media.items():
            require(archive.read(member) == (folder / "media" / name).read_bytes(),
                    "Embedded media differs: " + name)


def read_json_bytes(data):
    return json.loads(data.decode("utf-8"))


def build(folder, args, voice_holder):
    schema, cards = read_json(folder / "deck.json"), read_json(folder / "cards.json")
    css = (folder / "card.css").read_text(encoding="utf-8")
    info = read_json(ROOT / "voice.json")
    require(len(cards) == schema["expectedCards"], "Unexpected source card count")
    require(len({c["guid"] for c in cards}) == len(cards), "Duplicate source GUID")
    require([c["due"] for c in cards] == list(range(1, len(cards) + 1)), "Invalid card order")
    manifest_path = folder / "audio-manifest.json"
    manifest = read_json(manifest_path) if manifest_path.exists() else {}
    (folder / "media").mkdir(exist_ok=True)
    model = genanki.Model(schema["modelID"], schema["modelName"],
                          fields=[{"name": f} for f in schema["fields"]],
                          templates=schema["templates"], css=css,
                          sort_field_index=schema["sortFieldIndex"])
    deck = genanki.Deck(schema["deckID"], schema["title"], description=schema["description"])
    media = []
    for i, card in enumerate(cards, 1):
        require(set(card["fields"]) == set(schema["fields"]), "Source field mismatch")
        required = ["Order", "English", "Translation", "Audio",
                    "Word" if "Word" in card["fields"] else "Lemma",
                    "Example" if "Example" in card["fields"] else "Sentence",
                    "Sources" if "Sources" in card["fields"] else "Source"]
        require(all(card["fields"][f].strip() for f in required), "Empty required card field")
        require(card["fields"]["Audio"] == "[sound:" + card["audioFile"] + "]", "Source audio mismatch")
        require(bool(card["audioScript"].strip()), "Empty speech script")
        media.append(ensure_audio(card, folder, manifest, info, args, voice_holder))
        deck.add_note(genanki.Note(model=model, fields=[card["fields"][f] for f in schema["fields"]],
                                  guid=card["guid"], tags=card["tags"], due=card["due"]))
        if i % 25 == 0 or i == len(cards):
            print(folder.name + ": " + str(i) + "/" + str(len(cards)), flush=True)
    write_json(manifest_path, {c["audioFile"]: manifest[c["audioFile"]] for c in cards})
    package = genanki.Package(deck)
    package.media_files = [str(p) for p in media]
    path = folder / schema["package"]
    with tempfile.TemporaryDirectory() as temp:
        raw = Path(temp) / "raw.apkg"
        package.write_to_file(str(raw))
        with zipfile.ZipFile(raw) as source, zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as target:
            for member in source.infolist():
                target.writestr(member.filename, source.read(member.filename))
    validate_package(path, folder, schema, cards, media)
    write_preview(folder, schema, cards, css)
    with (folder / (path.stem + ".tsv")).open("w", encoding="utf-8", newline="") as stream:
        stream.write("#separator:Tab\n#html:true\n#notetype:" + schema["modelName"] + "\n#deck:"
                     + schema["title"] + "\n#tags column:" + str(len(schema["fields"]) + 1)
                     + "\n#columns:" + "\t".join(schema["fields"] + ["Tags"]) + "\n")
        csv.writer(stream, delimiter="\t", lineterminator="\n").writerows(
            [[c["fields"][f] for f in schema["fields"]] + [" ".join(c["tags"])] for c in cards])
    with (folder / "Study-List.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["Norwegian", "English", "Example", "Translation"])
        writer.writerows([[html.unescape(c["fields"].get("Word", c["fields"].get("Lemma"))),
                           html.unescape(c["fields"]["English"]),
                           html.unescape(c["fields"].get("Example", c["fields"].get("Sentence"))),
                           html.unescape(c["fields"]["Translation"])] for c in cards])
    report = {"notes": len(cards), "cards": len(cards), "embeddedAudioFiles": len(media),
              "sqliteIntegrity": "ok", "allMediaMatchedByteForByte": True,
              "audioTotalSeconds": round(sum(manifest[p.name]["seconds"] for p in media), 1),
              "packageBytes": path.stat().st_size, "packageSHA256": sha256(path),
              "sourceCardsSHA256": sha256(folder / "cards.json"),
              "audioReview": "All MP3s decoded and signal-checked at synthesis; hashes verified at build. Human listening not performed.",
              "voice": info["name"], "bergenAccentVerified": False}
    write_json(folder / "validation.json", report)
    print(json.dumps(report, ensure_ascii=False), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--deck", action="append", choices=sorted(p.name for p in DECKS.iterdir() if p.is_dir()),
                        help="Build only this folder; repeat to select several")
    parser.add_argument("--generate-audio", action="store_true", help="Synthesize missing or changed clips")
    parser.add_argument("--check-audio", action="store_true", help="Decode and inspect all cached MP3s")
    parser.add_argument("--encoder", default=shutil.which("ffmpeg"), help="FFmpeg executable with libmp3lame")
    parser.add_argument("--voice-cache", type=Path, default=ROOT / ".cache" / "piper")
    args = parser.parse_args()
    if args.generate_audio or args.check_audio:
        require(bool(args.encoder), "FFmpeg is required for audio generation or decoding")
    voice_holder = []
    for folder in sorted(DECKS.iterdir()):
        if folder.is_dir() and (not args.deck or folder.name in args.deck):
            build(folder, args, voice_holder)


if __name__ == "__main__":
    main()
