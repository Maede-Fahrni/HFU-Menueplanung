---
name: ki-evaluation
description: Vergleicht KI-Tools anhand einer gewichteten Entscheidungsmatrix.
---

# Skill: ki-evaluation

## Zweck
Vergleicht KI-Tools anhand einer gewichteten Entscheidungsmatrix.

## Eingaben
- 00_Aufgabe.docx
- 01_Evaluationskriterien.md
- Entscheidungsmatrix.xlsx
- identischer Testdatensatz

Die Dateinamen entsprechen den Upload-Quellen; lokal gilt die Zuordnung in 09_ChatGPT_Upload/README.md.

## Arbeitsablauf
1. Kandidaten, Gewichte und Bewertungsregeln freigeben.
2. Identischen Prompt und Testdaten in jedem Tool unter dokumentierten Bedingungen verwenden.
3. Ergebnisse und Nachweise je Kriterium dokumentieren; Bewertung 1 bis 5 vergeben.
4. Excel-Matrix mit tatsächlichen Werten befüllen; gewichtete Punkte und Rang prüfen.
5. Kosten und Grenzen zum Testdatum dokumentieren; keine ungeprüften Behauptungen.
6. Entscheid und Folgen im ADR begründen und freigeben lassen.

## Ausgabe
Entscheidungsmatrix.xlsx, Evaluationsprotokoll.md, ADR-001_Toolauswahl.md.

## Qualitätskontrolle
Keine fehlenden Bewertungen als Null behandeln. Gewichte = 100%; Rang nur nach vollständiger Bewertung. Kein automatischer Entscheid bei Gleichstand.

## Fehlerbehandlung
Fehlende Eingaben oder Widersprüche melden; keine Daten erfinden oder unprüfbare Ergebnisse freigeben.
