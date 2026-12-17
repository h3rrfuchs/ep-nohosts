# EasyPrivacy ohne Hosts

Eine täglich automatisch erzeugte Fassung von [EasyPrivacy](https://easylist.to/), aus der alle reinen Host-Regeln
(`||tracker.example^`, auch mit `$third-party` o. ä.) entfernt sind. Gedacht als Ergänzung zu einem
DNS-Filter wie NextDNS mit HaGeZi, der diese Hosts bereits sperrt, solange CNAME-Tracker aufgedeckt werden.

Behalten werden:

- Pfad- und Muster-Regeln (`||site.com/collect?`, `/pixel.gif?`, …)
- Host-Regeln mit `$domain=`, `$redirect=` usw. (seitenabhängig, kann DNS nicht abbilden)
- Regeln für IP-Adressen
- Ausnahmen (`@@`) und kosmetische Regeln

## Abonnieren

```
https://raw.githubusercontent.com/h3rrfuchs/ep-nohosts/main/easyprivacy-nohosts.txt
```

## Lizenz

**Filterliste (`easyprivacy-nohosts.txt`):** Bearbeitung von EasyPrivacy,
Quelle: The EasyList authors (https://easylist.to/).
Änderung: Reine Host-Regeln wurden automatisch entfernt.
Lizenz: [CC BY-SA 3.0 Unported](https://creativecommons.org/licenses/by-sa/3.0/)
oder eine spätere Version. Original-Lizenz: https://easylist.to/pages/licence.html

**Skript und Workflow:** [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/),
siehe. Frei verwendbar ohne Bedingungen.

## Entstehung

Skript und Workflow wurden mit Unterstützung von KI (Claude Opus 5.5 by Anthropic) erstellt.
