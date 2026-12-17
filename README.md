# EasyPrivacy ohne Hosts

Inoffizielle, täglich automatisch erzeugte Fassung von [EasyPrivacy](https://easylist.to/),
aus der alle reinen Host-Regeln entfernt sind. Gedacht für Safari-Content-Blocker wie
[wBlock](https://github.com/0xCUB3/wBlock), die zusammen mit einem DNS-Filter laufen,
der diese Hosts bereits sperrt.

## Wozu

Ein DNS-Filter sperrt ganze Domains. Ein Content-Blocker im Browser kann darüber hinaus
einzelne Pfade, seitenabhängige Regeln und Seitenelemente blockieren. Host-Regeln, die der
DNS-Filter schon abdeckt, kosten im Browser nur Platz und Kompilierzeit. Diese Liste enthält
deshalb nur den Teil von EasyPrivacy, den DNS nicht leisten kann – etwa ein Sechstel der Regeln.

## Voraussetzungen

Diese Liste ist **kein vollständiger Ersatz** für EasyPrivacy. Sie setzt voraus:

- einen DNS-Filter mit umfassender Tracker-Blockliste, z. B. NextDNS mit HaGeZi Multi PRO++
- CNAME-Uncloaking im DNS-Filter (bei NextDNS: „Block Disguised Third-Party Trackers“).
  Ein Großteil der entfernten Host-Regeln betrifft getarnte First-Party-Tracker, die nur
  so erkannt werden.
- dass der DNS-Filter im Browser tatsächlich greift (bei NextDNS prüfbar unter
  https://test.nextdns.io)

Ohne DNS-Filter ist die originale EasyPrivacy die bessere Wahl.

## Was entfernt wird

Reine Host-Regeln wie `||tracker.example^` – auch mit Optionen, die nur Ressourcentyp oder
Herkunft einschränken (`$third-party`, `$script`, `$image` usw.).

## Was erhalten bleibt

- Pfad- und Muster-Regeln (`||site.com/collect?`, `/pixel.gif?`, …)
- Host-Regeln mit `$domain=`, `$redirect=` usw. (seitenabhängig, kann DNS nicht abbilden)
- Regeln für IP-Adressen
- Ausnahmen (`@@`) und kosmetische Regeln

## Wie die Liste entsteht

- Eine GitHub Action lädt EasyPrivacy täglich von easylist.to (Ersatz: offizieller
  GitHub-Spiegel des EasyList-Projekts) und filtert sie mit einem Python-Skript, das nur die
  Standardbibliothek nutzt.
- Vor dem Veröffentlichen wird geprüft, ob die Quelle vollständig ist und das Ergebnis
  plausibel bleibt. Schlägt eine Prüfung fehl oder schrumpft die Liste um mehr als 30 %,
  wird nichts veröffentlicht und die bisherige Fassung bleibt bestehen.
- Der Header der Liste nennt Version und Commit der verwendeten EasyPrivacy-Fassung.

## Abonnieren

```
https://raw.githubusercontent.com/h3rrfuchs/ep-nohosts/main/easyprivacy-nohosts.txt
```

## Hinweise

- Inoffizielles Projekt ohne Verbindung zu den EasyList-Autoren. Probleme, die auch mit
  der originalen EasyPrivacy auftreten, bitte dort melden:
  https://github.com/easylist/easylist/issues
- Bereitgestellt ohne Gewähr.

## Lizenz

**Filterliste (`easyprivacy-nohosts.txt`):** Bearbeitung von EasyPrivacy,
Quelle: The EasyList authors (https://easylist.to/).
Änderung: Reine Host-Regeln wurden automatisch entfernt.
Lizenz: [CC BY-SA 3.0 Unported](https://creativecommons.org/licenses/by-sa/3.0/)
oder eine spätere Version. Original-Lizenz: https://easylist.to/pages/licence.html

**Skript und Workflow:** [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/),
siehe `LICENSE`. Frei verwendbar ohne Bedingungen.

## Entstehung

Skript und Workflow wurden mit Unterstützung von KI (Claude Opus 5.5 von Anthropic) erstellt.
