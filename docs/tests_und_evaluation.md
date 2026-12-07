# Tests und Evaluation

Testen in Stufen, jede baut auf der vorherigen auf. Pro Stufe: Befehl und erwartete Ausgabe.

| Stufe | Was | Befehl | Erwartet | Stand |
| --- | --- | --- | --- | --- |
| 0 | Regression: alle Tests | `uv run pytest` | alle grün (07.12.2026: 2 passed) | da |
| 1 | Validatoren erreichbar: Yanniks Beispiel wie erwartet, kaputte Datei fällt durch | `uv run pytest tests/test_validate.py` | 2 passed | da |
| 2 | Einfacher Rundkurs ist gültig | folgt (Schritt 2) | 3 Validatoren grün | geplant |
| 3 | Strecken mit Kreuzungen gültig (Modus 1) | – | – | geplant |
| 4 | Baubar (Modus 2) | – | – | geplant |
| 5 | Referenzstrecke 2025 nachbauen | – | – | geplant |
| 6 | Strecke läuft in der Simulation | – | – | geplant |

## Was die Tests prüfen

- `test_yanniks_minimalbeispiel_schema_und_geometrie_gruen`: Fällt durch, wenn `validate.py` einen Validator falsch
  aufruft oder Erfolg und Fehlschlag verwechselt (erwartet: schema grün, geometry grün, regulations rot).
- `test_kaputte_datei_faellt_durch`: Fällt durch, wenn `validate.py` alles als bestanden meldet (z. B. Exit-Code
  ignoriert).
