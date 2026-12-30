---
name: einkaufsliste
description: Erstellt die Einkaufsliste aus den tatsächlichen Rezepten.
---

# Skill: einkaufsliste

## Zweck
Erstellt die Einkaufsliste aus den tatsächlichen Rezepten.

## Eingaben
- 04_Aktuelle_Rezepte.json
- 02_Ladenordnung.json

Die Dateinamen entsprechen den Upload-Quellen; lokal gilt die Zuordnung in 09_ChatGPT_Upload/README.md.

## Arbeitsablauf
1. Alle Zutaten mit Menge je Menü extrahieren.
2. Einheiten nur bei nachweisbarer Kompatibilität vereinheitlichen (z. B. kg in g).
3. Gleiche Zutaten in kompatiblen Einheiten summieren; Detailmengen pro Gericht erhalten.
4. Bei aktivierter freigegebener Ladenordnung deren Reihenfolge anwenden; unbekannte Gruppen unter Sonstiges. Sonst nach Lebensmittelgruppe sortieren.
5. Vollständigkeit und Summen gegen Rezepte prüfen.

## Ausgabe
Aktuelle_Einkaufsliste.json und Tabelle mit Gruppe, Zutat, Gesamtmenge, Einheit und Mengen je Gericht.

## Qualitätskontrolle
Alle Rezeptzutaten vorhanden, Summen stimmen, Gruppierung und Sortierung korrekt.

## Fehlerbehandlung
Fehlende Eingaben oder Widersprüche melden; keine Daten erfinden oder unprüfbare Ergebnisse freigeben.
