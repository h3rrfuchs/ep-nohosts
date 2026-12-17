# EasyPrivacy ohne Hosts

Eine täglich automatisch erzeugte Fassung von [EasyPrivacy](https://easylist.to/), aus der alle reinen Host-Regeln
(`||tracker.example^`, auch mit `$third-party` o. ä.) entfernt sind. Gedacht als Ergänzung zu einem
DNS-Filter wie NextDNS mit HaGeZi, der diese Hosts bereits sperrt.

Behalten werden:

- Pfad- und Muster-Regeln (`||site.com/collect?`, `/pixel.gif?`, …)
- Host-Regeln mit `$domain=`, `$redirect=` usw. (seitenabhängig, kann DNS nicht abbilden)
- Regeln für IP-Adressen
- Ausnahmen (`@@`) und kosmetische Regeln

## Abonnieren

```
https://raw.githubusercontent.com/<BENUTZER>/<REPO>/main/easyprivacy-nohosts.txt
```

## Lizenz

Die Filterregeln stammen von den EasyList-Autoren und stehen unter GPLv3 bzw. CC BY-SA 3.0
(https://easylist.to/pages/licence.html). Diese Fassung ist automatisch verändert: Reine Host-Regeln wurden entfernt.
