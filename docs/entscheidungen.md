# Entscheidungen

Laufendes Protokoll, Schema: **Problem → Lösung → Grenze**.

## E1: track-description als Git-Submodul (07.12.2026)
- **Problem:** Format, Regelwerk-Werte und Validatoren gehören Yannik bzw. CAuDri und ändern sich weiter.
- **Lösung:** Als Submodul unter `extern/` einbinden statt kopieren. PISTE liest nur daraus und ruft die Validatoren
  als eigene Prozesse auf (`src/piste/validate.py`).
- **Grenze:** Ändert sich das Format, kann PISTE brechen. Der Submodul-Stand ist festgehalten und wird bewusst
  aktualisiert (zuletzt 308dba9, 03.11.2026).
