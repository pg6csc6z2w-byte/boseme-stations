#!/usr/bin/env python3
"""Prüft die Senderliste für BoseMe / SoundTouch.

  stations.py            prüft die Dateien und ob die Streams per HTTP laufen
  stations.py --write    trägt das Ergebnis zusätzlich als httpConfirmed ein
"""
import json
import re
import subprocess
import sys
from pathlib import Path

V1 = Path(__file__).resolve().parent.parent / "v1"
INDEX = V1 / "stations.json"
AUDIO_TYPES = ("audio/mpeg", "audio/aac", "audio/aacp", "audio/mp3")


def read(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        sys.exit(f"Datei fehlt: {path}")
    except json.JSONDecodeError as error:
        sys.exit(f"Kein gültiges JSON: {path} ({error})")


def stream_url(station):
    """Liest die Adresse aus der Senderdatei und prüft die Angaben."""
    sid = station["id"]
    if not re.fullmatch(r"[a-z0-9-]+", sid):
        sys.exit(f"Ungültige id: {sid!r} (nur a-z, 0-9 und -)")
    url = read(V1 / "stations" / f"{sid}.json")["audio"]["streamUrl"]
    if not url.startswith("http://"):
        sys.exit(f"{sid}: streamUrl muss mit http:// beginnen")
    return url


def probe(url):
    """Lädt wenige Sekunden. Ein Live-Stream endet mit curl-Code 28 (Zeitlimit)."""
    result = subprocess.run(
        ["curl", "-sL", "-m", "6", "-o", "/dev/null", "-w",
         "%{http_code}\t%{content_type}\t%{url_effective}\t%{size_download}", url],
        capture_output=True, text=True)
    code, ctype, final, size = result.stdout.split("\t")
    if final.lower().startswith("https://"):
        return False, "leitet auf HTTPS um"
    if code != "200":
        return False, f"HTTP {code}" if code != "000" else "nicht erreichbar"
    if ctype.split(";")[0].strip().lower() not in AUDIO_TYPES:
        return False, f"kein MP3/AAC ({ctype or 'ohne Typ'})"
    if int(float(size)) < 10_000:
        return False, "liefert kaum Daten"
    return True, ctype


def main(save):
    index = read(INDEX)
    ids = [s["id"] for s in index["stations"]]
    if len(ids) != len(set(ids)):
        sys.exit("Eine id ist doppelt vergeben")
    urls = [stream_url(s) for s in index["stations"]]
    for station, url in zip(index["stations"], urls):
        ok, note = probe(url)
        station["httpConfirmed"] = ok
        print(f"{'OK    ' if ok else 'FEHLER'} {station['name']:<34} {note}")
    if save:
        INDEX.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("v1/stations.json aktualisiert")


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--write"]):
        sys.exit(__doc__)
    main(bool(sys.argv[1:]))
