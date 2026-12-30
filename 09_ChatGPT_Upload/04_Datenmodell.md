# Datenmodell
ISO-Datum YYYY-MM-DD; Mahlzeit = Frühstück | Mittagessen | Abendessen. Mengen numerisch positiv; Einheiten g, kg, ml, dl, l, Stück, EL, TL. Keine Umrechnung Stück in Gramm ohne belegten Umrechnungsfaktor.
- Menüplan: startdatum, enddatum, personen, menues[] mit datum, mahlzeit, menue_id, menue.
- Historie: wochen[] mit startdatum, enddatum, menues[] im gleichen Format, freigegeben_am (nach tatsächlicher Freigabe).
- Rezeptliste: rezepte[] mit menue_id, menue, personen, zutaten[] (zutat, menge, einheit, gruppe), zubereitung[], zeit_minuten.
- Einkaufsliste: positionen[] mit zutat, gruppe, gesamtmenge, einheit und pro_gericht[] (menue_id, menge). Bei nicht kompatiblen Einheiten getrennte Positionen.
- Sondertage: sondertage[] mit datum, mahlzeit, menue, menue_id, verbindlich.
Beispiele sind künstliche, unvollständige Muster; niemals als freigegebene Historie einlesen.
