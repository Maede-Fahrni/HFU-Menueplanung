---
name: pdf-erstellung
description: Erstellt drei druckbare PDF-Dateien.
---

# Skill: pdf-erstellung

## Zweck
Erstellt drei druckbare PDF-Dateien.

## Eingaben
- 04_Aktueller_Menueplan.json
- 04_Aktuelle_Rezepte.json
- 04_Aktuelle_Einkaufsliste.json
- 02_PDF_Vorgaben.md

Die Dateinamen entsprechen den Upload-Quellen; lokal gilt die Zuordnung in 09_ChatGPT_Upload/README.md.

## Arbeitsablauf
1. Vollständigkeit der Eingaben prüfen.
2. Menüplan als A4 quer, Einkaufsliste und Rezepte als A4 hoch gemäss freigegebenen PDF-Vorgaben formatieren.
3. Zeitraum, Personen, Sortierung und Entwurfsstatus nach Bedarf ausweisen; Seiten nummerieren.
4. Dateien öffnen und auf Lesbarkeit, Umbrüche, abgeschnittene Inhalte und Vollständigkeit prüfen.

## Ausgabe
Menueplan.pdf, Einkaufsliste.pdf, Rezeptliste.pdf.

## Qualitätskontrolle
Drei separate, lesbare und druckbare PDF-Dateien; Inhalt deckt sich mit JSON.

## Fehlerbehandlung
Fehlende Eingaben oder Widersprüche melden; keine Daten erfinden oder unprüfbare Ergebnisse freigeben.
