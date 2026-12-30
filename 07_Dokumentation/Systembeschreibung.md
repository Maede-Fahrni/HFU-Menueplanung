# Systembeschreibung
ChatGPT-Projekt bündelt Anweisungen, Dateien und Chats. Die lokale Ordnerstruktur in VS Code ist führend. Fachliche Vorgaben und JSON-Daten sind von ausführenden Skills getrennt. Die Ausgabe besteht aus JSON-Daten, drei PDFs und Testprotokoll.

```mermaid
flowchart TD
 A[Vorgaben und Historie] --> B[Menüplanung]
 B --> C[Rezepte]
 C --> D[Einkaufsliste]
 B --> E[PDF-Erstellung]
 C --> E
 D --> E
 E --> F[Qualitätskontrolle]
 F -->|Korrektur nötig| B
 F -->|Bestanden| G[Benutzerfreigabe]
 G --> H[Archiv und Historie]
```
Grenzen: Keine automatische Synchronisierung, keine produktive Datenbank, keine Bestellung. Native Skill-Installation ist nicht Teil dieses Pakets.
