---
name: menueplanung
description: Erstellt den Wochenmenüplan gemäss Aufgabenstellung.
---

# Skill: menueplanung

## Zweck
Erstellt den Wochenmenüplan gemäss Aufgabenstellung.

## Eingaben
- 02_Menuevorgaben.md
- 02_Vorlieben.json
- 02_Sondertage.json
- 04_Menuehistorie.json

Die Dateinamen entsprechen den Upload-Quellen; lokal gilt die Zuordnung in 09_ChatGPT_Upload/README.md.

## Arbeitsablauf
1. Aktuelles Datum in Europe/Zurich und nächsten Samstag bestimmen; OP04 beachten.
2. Vorgaben und sieben Planungstage laden; exakt 14 Mahlzeiten anlegen.
3. Zwei direkt vorherige Wochen auf Vollständigkeit prüfen; fehlende Historie melden. Nur auf Wunsch initialen Entwurf erstellen.
4. Sondertage reservieren, bei Konflikten Rückfrage; übrige Menüs unter Berücksichtigung der Vorlieben auswählen.
5. Menü-IDs normalisieren und auch inhaltlich auf Wiederholungen prüfen.
6. Tabelle und JSON aufbereiten.

## Ausgabe
Aktueller_Menueplan.json; Tabelle mit Datum, Wochentag, Mahlzeit, Menü-ID, Menü.

## Qualitätskontrolle
7 Tage, 14 Mahlzeiten, richtiges Datum und Mahlzeitentyp, keine Wiederholung, Sondertage und Vorlieben. Historie erst nach Freigabe ändern.

## Fehlerbehandlung
Fehlende Eingaben oder Widersprüche melden; keine Daten erfinden oder unprüfbare Ergebnisse freigeben.
