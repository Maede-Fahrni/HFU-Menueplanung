---
name: qualitaetskontrolle
description: Prüft alle Akzeptanzkriterien und dokumentiert Ergebnisse.
---

# Skill: qualitaetskontrolle

## Zweck
Prüft alle Akzeptanzkriterien und dokumentiert Ergebnisse.

## Eingaben
- 00_Aufgabe.docx
- 00_Akzeptanzkriterien.md
- 06_Testfaelle.md
- 04_Menuehistorie.json
- 04_Aktueller_Menueplan.json
- 04_Aktuelle_Rezepte.json
- 04_Aktuelle_Einkaufsliste.json
- PDF-Dateien

Die Dateinamen entsprechen den Upload-Quellen; lokal gilt die Zuordnung in 09_ChatGPT_Upload/README.md.

## Arbeitsablauf
1. Alle Testfälle T01–T17 prüfen (wöchentliche und projektweite Tests unterscheiden).
2. Datum, Anzahl, Mahlzeitentypen, IDs und Historie prüfen.
3. Rezepte, Einkauf, Vorlieben, Sondertage und Sortierung vergleichen.
4. PDFs öffnen und Layout kontrollieren.
5. Evaluationsnachweise und Praxisdokumentation bei Projektabnahme prüfen.
6. Für jeden Test Ist-Ergebnis, Status und Beleg festhalten.

## Ausgabe
Testprotokoll.md mit Test-ID, Soll, Ist, Status, Beleg, Prüfer und Datum.

## Qualitätskontrolle
Status BESTANDEN, NICHT BESTANDEN, NICHT PRÜFBAR oder OFFEN. Keine vollständige Abnahme bei offenen Pflichtkriterien. Freigabe nur durch Hauptverantwortlichen.

## Fehlerbehandlung
Fehlende Eingaben oder Widersprüche melden; keine Daten erfinden oder unprüfbare Ergebnisse freigeben.
