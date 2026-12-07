# KI-Verzeichnis und Quellen

## Teil 1: KI-Verzeichnis

Werkzeug: Claude Code (Modell Claude Opus 5.5) in VS Code. Wird **laufend** geführt, nicht am Ende.

Arbeitsweise: Ich gebe pro Schritt Ziel und Abnahme vor. Claude schlägt einen Plan vor, setzt ihn nach meinem Okay um
(Tests zuerst). Ich lese jeden Diff, prüfe die Tests und committe selbst. Fachliche Entscheidungen treffe ich.

| # | Datum | Eingabe (sinngemäß) | Ergebnis | Meine Prüfung / Änderung |
| --- | --- | --- | --- | --- |
| 1 | 07.12.2026 | Schritt 1: Repo, track-description als Submodul, Validatoren aufrufen | `validate.py`, 2 Tests | Änderungen gelesen, Tests selbst ausgeführt, Teststrecke ausgetauscht |

## Teil 2: Quellen

| Quelle | wofür genutzt |
| --- | --- |
| [CAuDri/track-description](https://github.com/CAuDri/track-description) (MIT, Stand 308dba9 vom 03.11.2026) | Streckenformat, Regelwerk-Werte, 3 Validatoren; als Git-Submodul eingebunden, nicht verändert |
| CAuDri-Regelwerk 2026 | Vorgaben für Strecken (Radien, Kreuzungen, Schilder) |
