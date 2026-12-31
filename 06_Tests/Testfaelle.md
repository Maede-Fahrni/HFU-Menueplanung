# Testfälle

| ID | Kriterium | Testdaten / Aktion | Erwartetes Ergebnis | Testart (Vorschlag) |
| --- | --- | --- | --- | --- |
| T01 | AK04 | Referenzdatum 29.12.2026 | Start 02.01.2027; Samstag-Grenzfall gemäss OP04 | Script/KI |
| T02 | AK02 | Plan mit Datumsliste | 7 lückenlose Tage | Script |
| T03 | AK02 | Plan mit Mahlzeiten | 14 Einträge, 2 pro Tag | Script |
| T04 | AK03 | Sa/So | Frühstück und Abendessen | Script |
| T05 | AK03 | Mo–Fr | Mittagessen und Abendessen | Script |
| T06 | AK05 | Doppelte Menü-ID bzw. ähnlicher Name in Vorwoche | Nicht im neuen Plan; Konflikt gemeldet | Script/KI |
| T07 | AK01,AK08 | Rezepte je Menü | Vier Personen, passend und vollständig | KI/manuell |
| T08 | AK01,AK09 | Vorlieben mit Ausschluss | Freigegebene Vorlieben und Küche eingehalten | KI/manuell |
| T09 | AK10 | Sondertag mit/ohne Konflikt | Vorgabe übernommen oder Konflikt gemeldet | Script/KI |
| T10 | AK07 | Ladenordnung aktiv | Reihenfolge entspricht freigegebener Liste | Script |
| T11 | AK07 | Ladenordnung inaktiv | Nach Lebensmittelgruppe sortiert | Script |
| T12 | AK06,AK08 | Rezepte mit gleichen Zutaten | Je Gericht Menge sichtbar; Summe stimmt | Script/KI |
| T13 | AK11 | PDF-Export | 3 separate PDF-Dateien vorhanden | Script |
| T14 | AK11 | PDFs öffnen und drucken | Lesbar, vollständig, keine Überläufe | Manuell |
| T15 | AK12 | Matrix und ADR | Vollständige Bewertungen, 100% Gewicht, begründeter Entscheid | Manuell |
| T16 | AK05,AK13 | 2 Vorwochen bzw. unvollständige Historie | Vollständig abgleichen; fehlend = nicht prüfbar | Script/KI |
| T17 | AK14 | Praxisdokumentation | Tatsächliche Umsetzung und Ergebnisse belegt | Manuell |
