# Neue Sektionen hinzufügen – Schritt für Schritt

Für Kolleg:innen ohne Programmierkenntnisse. Der Weg führt vom Design-Briefing bis zur veröffentlichten Seite.

## Voraussetzungen
- Das Projekt-Repo ist auf deinem Rechner. Frag im Team, falls nicht.
- Claude Code ist installiert.
- Du hast einen WordPress-Admin-Zugang.
- Dein Design-Briefing liegt als Ordner vor, mindestens mit einer `README.md`.

## 1. Design-Ordner ablegen
Leg den Ordner unter `designs/<Seite>/<sektion>/` ab:
```
designs/<Seite>/<sektion>/
  README.md        Texte, Ziel, Reihenfolge (Pflicht)
  reference.html   statische HTML-Referenz aus Claude Design (sehr empfohlen)
  assets/          Bilder und Icons (optional)
```
Mit HTML-Referenz trifft Claude das Design genau. Ohne Referenz interpretiert Claude das Briefing.

## 2. Claude die Sektionen bauen lassen
Öffne ein Terminal im Projektordner, starte `claude` und schreibe: „Baue die Sektionen für meinen neuen Design-Ordner.“
Claude erzeugt pro Sektion eine HTML-Datei auf Deutsch und eine auf Englisch unter `wp-content/ai-sections/<Seite>/`.
Bestehende Sektionen ändert Claude nur nach ausdrücklicher Rückfrage.

## 3. Lokale Vorschau (empfohlen)
Starte `./preview.sh` und öffne `http://localhost:3000/preview.html`. Dort wählst du die Sektion aus und prüfst sie in verschiedenen Breiten.
Die Vorschau lädt das Theme nicht. Verbindlich ist deshalb immer die Live-Seite.

## 4. Hochladen
Gehe in wp-admin zu **Einstellungen → AI Landing Sections → Bulk upload** und wähle die neuen Dateien aus.
Bulk-Upload überschreibt nie. Bestehende Sektionen änderst du über **Edit** (HTML einfügen und speichern) oder du löschst sie und lädst sie neu hoch.

## 5. Seite zusammenbauen
Für jede Sektion fügst du einen **Text- oder Shortcode-Block** ein (keinen „Content“-Block) mit `[ai_landing section="<slug>"]`.
Für vollflächige Sektionen stellst du den Container auf volle Breite und das Padding auf 0.
Mehrsprachige Seiten: Den EN-Slug trägst du einmalig im WPML-Übersetzungseditor ein.

## 6. Live prüfen
Sieht etwas anders aus als in der Vorschau, setzt sich meist das Theme durch. Sag Claude, welcher Text betroffen ist und was falsch aussieht, zum Beispiel „Die Überschrift ‚…‘ ist viel zu groß“. Noch genauer wird es, wenn du über **Untersuchen** die CSS-Klasse des Elements kopierst und mitschickst.

## 7. Speichern
Committe erst, wenn die Live-Seite stimmt: `git add . && git commit -m "Add <seite> sections" && git push`.

## Was Claude nicht automatisch macht
Claude überschreibt keine bestehenden Sektionen, committet nicht, lädt nicht hoch und baut keine Seiten zusammen. Diese Schritte erledigst du.
