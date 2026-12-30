# Projekt Menüplanung – Starterpaket
Version 1.0.0 · 29.12.2026 · Status: Entwurf / noch nicht abgenommen

## Schnellstart
1. ZIP entpacken und den Ordner Menueplanung in VS Code öffnen.
2. Originalaufgabe und Akzeptanzkriterien lesen. Offene Punkte in 00_Projektmanagement besprechen.
3. Gleiche Testaufgabe in den Kandidaten ausführen; 01_Evaluation/Entscheidungsmatrix.xlsx bewerten, Nachweise dokumentieren und ADR freigeben.
4. In ChatGPT in der Seitenleiste ein Projekt «Menüplanung» erstellen. Falls angeboten, projektbezogene Erinnerung wählen.
5. Projektanweisungen aus 00_Projektmanagement/Projektanweisungen.md in Projekteinstellungen kopieren.
6. Die Dateien aus 09_ChatGPT_Upload einzeln als Projektquellen hochladen; nicht den gesamten ZIP-Ordner als einzige Quelle. Die Projektanweisungen selbst nicht zusätzlich als konkurrierende Anweisungsquelle nötig.
7. Vorlieben, Ladenordnung, Sondertage und Menühistorie lokal mit echten Daten ergänzen; die Upload-Kopien aktualisieren und alte Projektquellen ersetzen.
8. Im Projekt einen Chat «04 – Wöchentliche Menüplanung» eröffnen und den Prompt aus 07_Dokumentation/Prompts.md verwenden.
9. Entwurf und Prüfprotokoll prüfen; erst nach Freigabe Historie aktualisieren und archivieren.

## Ordner und Zuständigkeit
| Ordner | Zweck |
|---|---|
| 00_Projektmanagement | Originalaufgabe, Auftrag, Akzeptanzkriterien, Entscheidungen |
| 01_Evaluation | Kriterien, Testprotokoll der Tools, Excel-Matrix, ADR |
| 02_Vorgaben | Fachregeln und Konfiguration |
| 03_Skills | Wiederverwendbare Arbeitsabläufe, je ein SKILL.md |
| 04_Daten | Veränderliche JSON-Dateien und Beispiele |
| 05_Ergebnisse | Freigegebene Wochen mit Startdatum im Namen |
| 06_Tests | Testkonzept, Testfälle, Prüfprotokoll |
| 07_Dokumentation | Anleitung, Prompts und Praxisdokumentation |
| 08_App | Reservierte Struktur für spätere optionale Entwicklung |
| 09_ChatGPT_Upload | Eindeutig benannte Kopien für ChatGPT-Projektquellen |

## Wichtige Grenzen
Lokale Dateien sind führend; ChatGPT synchronisiert sie nicht automatisch. Markdown-Skills sind hier Arbeitsanleitungen, keine nativ installierten Skills. Ein Skill allein garantiert keine korrekte Ausführung. Die Menühistorie beginnt leer (keine erfundenen Vorwochen); eine vollständige Prüfung ist erst mit echten Daten möglich. Beispiele sind separat gekennzeichnet. Das Starterpaket enthält keine fertig entwickelte App und keine bereits durchgeführte KI-Evaluation.

## Pflege
Für jede Änderung Versionsstand in CHANGELOG.md nachführen. Upload-Dateien nach Änderungen neu erzeugen (optional mit scripts/sync_uploads.py). Keine Passwörter, API-Schlüssel oder privaten Ernährungsdaten in ein öffentliches Repository einchecken. Git optional: git init; git add .; git commit -m "Initiale Projektstruktur".
# HFU-Menueplanung
