---
name: rezepterstellung
description: Erstellt Zutaten und Zubereitung je Menü.
---

# Skill: rezepterstellung

## Zweck
Erstellt Zutaten und Zubereitung je Menü.

## Eingaben
- 04_Aktueller_Menueplan.json
- 02_Menuevorgaben.md
- 02_Vorlieben.json

Die Dateinamen entsprechen den Upload-Quellen; lokal gilt die Zuordnung in 09_ChatGPT_Upload/README.md.

## Arbeitsablauf
1. Alle Menü-IDs des aktuellen Plans laden.
2. Pro Menü ein Rezept für vier Personen mit Zutaten, Mengen, Einheiten und Gruppen erstellen.
3. Zubereitung in nachvollziehbaren Schritten beschreiben und geschätzte Zeit nennen.
4. Überprüfen, ob sämtliche Zutaten und Rezepte den Menü-IDs entsprechen.

## Ausgabe
Aktuelle_Rezepte.json; Rezeptliste pro Menü.

## Qualitätskontrolle
Jedes Menü hat ein Rezept, Mengen sind positiv und für vier Personen, keine ausgeschlossenen Zutaten gemäss freigegebener Liste.

## Fehlerbehandlung
Fehlende Eingaben oder Widersprüche melden; keine Daten erfinden oder unprüfbare Ergebnisse freigeben.
