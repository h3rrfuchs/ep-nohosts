#!/usr/bin/env python3
"""Baut "EasyPrivacy ohne Hosts" aus der offiziellen EasyPrivacy-Liste.

Entfernt werden reine Host-Regeln wie
    ||tracker.example^
    ||tracker.example^$third-party
    ||tracker.example^$script,image
weil ein DNS-Filter (z. B. NextDNS mit HaGeZi) diese Hosts ohnehin sperrt.

Behalten wird alles, was DNS nicht kann:
    - Pfad- und Muster-Regeln (||site.com/collect?, /pixel.gif?, ...)
    - Regeln mit $domain=, $redirect=, $removeparam= usw. (seitenabhängig)
    - Regeln für IP-Adressen und Wildcard-Hosts (DNS-Listen enthalten sie nicht)
    - Ausnahmen (@@...) und kosmetische Regeln (##, #?#, ...)

Nur Python-Standardbibliothek, keine Fremdpakete.
"""

from __future__ import annotations

import argparse
import re
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

SOURCES = (
    "https://easylist.to/easylist/easyprivacy.txt",
    # Offizieller Spiegel im EasyList-Repo, falls easylist.to nicht erreichbar ist
    "https://raw.githubusercontent.com/easylist/easylist/gh-pages/easyprivacy.txt",
)

MAX_BYTES = 20 * 1024 * 1024   # Schutz gegen unerwartet riesige Antworten
MIN_SOURCE_RULES = 20_000      # EasyPrivacy hat deutlich mehr – sonst ist was kaputt
MIN_OUTPUT_RULES = 3_000       # Ergebnis darf nicht verdächtig klein sein
MAX_SHRINK = 0.30              # max. 30 % weniger Regeln als beim letzten Lauf

# ||host^ bzw. ||host/ – Host nur aus Buchstaben, Ziffern, Punkt, Bindestrich
HOST_RULE = re.compile(
    r"^\|\|(?P<host>[a-z0-9-]+(?:\.[a-z0-9-]+)+)\.?(?:\^\|?|/)(?:\$(?P<opts>.+))?$"
)
IPV4 = re.compile(r"^\d{1,3}(?:\.\d{1,3}){3}$")

# Optionen, die eine Host-Regel nur einschränken (Ressourcentyp, Partei).
# Der DNS-Filter sperrt den Host ohnehin komplett, diese Regeln sind also überflüssig.
DROPPABLE_OPTIONS = {
    "third-party", "3p", "~third-party", "1p", "first-party", "~first-party",
    "important", "all",
    "script", "image", "stylesheet", "xmlhttprequest", "xhr", "ping", "beacon",
    "subdocument", "frame", "media", "font", "object", "websocket", "other",
    "document", "doc",
}


def is_host_only_rule(line: str) -> bool:
    m = HOST_RULE.match(line)
    if not m:
        return False
    if IPV4.match(m.group("host")):
        return False  # IP-Adressen kann ein DNS-Filter nicht sperren
    opts = m.group("opts")
    if not opts:
        return True
    for opt in opts.split(","):
        opt = opt.strip().lower()
        # ~script usw. = "alles außer Skripte" → ebenfalls nur Einschränkung
        if opt.lstrip("~") not in DROPPABLE_OPTIONS and opt not in DROPPABLE_OPTIONS:
            return False  # z. B. domain=, redirect=, removeparam= → behalten
    return True


def fetch(url: str) -> str:
    if not url.startswith("https://"):
        raise ValueError(f"Nur HTTPS erlaubt: {url}")
    req = urllib.request.Request(url, headers={"User-Agent": "easyprivacy-nohosts-builder"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        if resp.status != 200:
            raise RuntimeError(f"HTTP {resp.status}")
        data = resp.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise RuntimeError("Antwort zu groß")
    return data.decode("utf-8")  # strikt: kaputte Kodierung → Abbruch


def download() -> tuple[str, str]:
    errors = []
    for url in SOURCES:
        try:
            return url, fetch(url)
        except Exception as exc:  # nächste Quelle versuchen
            errors.append(f"{url}: {exc}")
    raise SystemExit("Download fehlgeschlagen:\n  " + "\n  ".join(errors))


def validate_source(text: str) -> list[str]:
    lines = text.splitlines()
    if not lines or not lines[0].startswith("[Adblock Plus"):
        raise SystemExit("Quelle sieht nicht wie eine Filterliste aus (Header fehlt).")
    if not any(l.startswith("! Title: EasyPrivacy") for l in lines[:30]):
        raise SystemExit("Quelle ist nicht EasyPrivacy (Titel fehlt).")
    rules = sum(1 for l in lines if l.strip() and not l.startswith("!"))
    if rules < MIN_SOURCE_RULES:
        raise SystemExit(f"Quelle hat nur {rules} Regeln – vermutlich unvollständig.")
    return lines


def count_rules(lines: list[str]) -> int:
    return sum(1 for l in lines if l.strip() and not l.startswith(("!", "[")))


def build(lines: list[str], source_url: str) -> tuple[list[str], int, int]:
    header, body = [], []
    in_header = True
    for line in lines[1:]:
        if in_header and line.startswith("!"):
            header.append(line)
            continue
        in_header = False
        body.append(line)

    kept, dropped = [], 0
    for line in body:
        stripped = line.strip()
        if stripped and is_host_only_rule(stripped):
            dropped += 1
        else:
            kept.append(line)

    # Leere Abschnitte (Kommentar ohne Regeln darunter) und doppelte Leerzeilen aufräumen
    cleaned: list[str] = []
    for line in kept:
        if not line.strip() and (not cleaned or not cleaned[-1].strip()):
            continue
        cleaned.append(line)

    now = datetime.now(timezone.utc).strftime("%d %b %Y %H:%M UTC")
    src_header = {}
    for h in header:
        if ":" in h:
            k, v = h[1:].split(":", 1)
            src_header.setdefault(k.strip(), v.strip())

    out = [
        "[Adblock Plus 2.0]",
        "! Title: EasyPrivacy (ohne Hosts)",
        f"! Version: {src_header.get('Version', 'unbekannt')}",
        f"! Last modified: {now}",
        "! Expires: 6 hours",
        "! Description: EasyPrivacy ohne reine Host-Regeln, zur Ergänzung eines DNS-Filters.",
        f"! Source: {source_url}",
        f"! Source commit: {src_header.get('Commit', 'unbekannt')}",
        "! Original: EasyPrivacy by the EasyList authors – https://easylist.to/",
        "! Licence: https://easylist.to/pages/licence.html (GPLv3 / CC BY-SA 3.0)",
        "! Modified: reine Host-Regeln automatisch entfernt.",
        "!",
        *cleaned,
    ]
    return out, len(body), dropped


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--input", type=Path, help="Lokale Datei statt Download (zum Testen)")
    args = ap.parse_args()

    if args.input:
        source_url, text = str(args.input), args.input.read_text(encoding="utf-8")
    else:
        source_url, text = download()

    lines = validate_source(text)
    out, total, dropped = build(lines, source_url)
    new_rules = count_rules(out)

    if new_rules < MIN_OUTPUT_RULES:
        raise SystemExit(f"Ergebnis hat nur {new_rules} Regeln – Abbruch, alte Liste bleibt.")
    if args.out.exists():
        old_rules = count_rules(args.out.read_text(encoding="utf-8").splitlines())
        if old_rules and new_rules < old_rules * (1 - MAX_SHRINK):
            raise SystemExit(
                f"Ergebnis schrumpft von {old_rules} auf {new_rules} Regeln – Abbruch, alte Liste bleibt."
            )

    # Nur die Regeln vergleichen: ändert sich nichts außer dem Header, nicht neu schreiben
    if args.out.exists():
        old = args.out.read_text(encoding="utf-8").splitlines()
        if [l for l in old if not l.startswith("!")] == [l for l in out if not l.startswith("!")]:
            print("Keine Regeländerungen.")
            return

    args.out.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"Quelle: {source_url}")
    print(f"Regeln entfernt: {dropped}, Regeln behalten: {new_rules}")


if __name__ == "__main__":
    sys.exit(main())
