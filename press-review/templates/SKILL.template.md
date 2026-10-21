---
name: {{company_slug}}-pressespiegel
description: "Erstellt einen Pressespiegel für {{Company}}. Nutze diesen Skill immer, wenn nach einem Pressespiegel, Medienmonitor, Clipping-Report, Medienresonanz oder Presseübersicht zu {{Company}} gefragt wird – auch bei 'Pressespiegel' oder 'Was gibt es Neues in der Presse?'. Auch bei Fragen nach Erwähnungen von {{person_names}} in Medien."
---

<!-- Template, structure of version 2 (September 2026). Fill it from config.template.md. -->

# {{Company}} Pressespiegel Skill

## Über {{Company}}
{{company_description}}

## Überwachte Personen
{{persons_with_roles}}

## Überwachte Kunden & Partner
{{clients_partners}}

## Relevante Branchenthemen
{{industry_topics}}

---

## Google Alerts RSS-Feeds (Hauptquelle)

| Alert | Feed-URL |
|---|---|
| {{Company}} | {{feed_company}} |
{{feed_rows_persons}}

**Abrufen:** Jeden Feed per `WebFetch` laden und alle Einträge extrahieren: Titel, Link, Datum und Textausschnitt.
**Link entpacken:** Google Alerts leitet über `google.com/url?...&url=<echte URL>` weiter. Verwende für Dedup und Report immer die dekodierte echte URL.
**Kein Ersatz für das Outlet-Crawling.** Manche Fachmedien erfasst Google Alerts verspätet oder gar nicht.
**Bewusst nicht abgedeckt:** {{not_covered, e.g. Reddit}}

## Dedup-Log
Die Datei `pressespiegel-log.json` liegt im Skill-Ordner und hat das Format `{"seen": {"<url>": "<ISO-Datum erste Meldung>"}}`.

So läuft jeder Durchgang ab:
0. **Backfill aus Slack:** Lies die letzten ~30 Tage aus `#{{slack_channel}}` (`{{slack_channel_id}}`). Trage alle Artikel-URLs, die dort stehen, aber noch nicht im Log, mit dem Datum der Slack-Nachricht nach. Grund: Der Cloud-Ersatzlauf kann das Log nicht schreiben.
1. URLs, die schon im Log stehen, sind keine neuen Treffer.
2. Trag nach dem Report die neuen URLs mit dem heutigen Datum ein.
3. Entferne beim Schreiben alle Einträge, die älter als 60 Tage sind.

## Eigenkanal- und Fehltreffer-Kriterien
**Eigenkanal (`is_own_content`):** Domain `{{company_domain}}` und die Unternehmensseite `{{company_linkedin}}`. Dazu kommen Beiträge in Werbesprache aus Markensicht und Stellenanzeigen. Ein Beitrag Dritter **über** {{Company}} ist kein Eigenkanal. Im Zweifel gilt er als Fremdinhalt.

**Namensvettern:**
{{name_ambiguity_rules, e.g. "<Nachname> ist auch ein Ortsname – nur mit eindeutigem Firmen-/Branchenbezug aufnehmen"}}

**Sidebar- oder Widget-Fehltreffer:** Steht der Begriff nur in einer Autorenbox, einer Bildunterschrift oder einem Block „Weitere Artikel“, dann öffne den verlinkten Zielartikel und prüfe dessen echtes Datum. Nimm ihn nur auf, wenn der Zielartikel selbst neu ist.

---

## Direktes Outlet-Crawling
Bei Paywall-Outlets liefert `web_fetch` nur Headline und Teaser. Für das Monitoring reicht das.

{{outlet_tables_by_group}}  <!-- | Outlet | Crawl-URL | per group, mark Tier 1 -->

- **Tagesmonitor:** Crawle nur die Tier-1-Outlets: {{tier1_list}}
- **Wochenbericht:** Crawle alle Outlets.
- **Gesperrte Outlets** (403 oder Firewall): Entferne sie aus der Liste und decke sie per `site:<domain> {{Company}} after:GESTERN` ab.
- **Crawling-Protokoll am Ende jedes Reports:** Anzahl der Suchen, gecrawlte Outlets, Outlets ohne Treffer, Outlets mit Fehler.

---

## Ablauf: Täglicher Pressespiegel
1. Rufe alle Google-Alerts-Feeds ab und entpacke die URLs.
2. Ergänze das mit der Web-Suche `{{Company}} {{legal_form}}` und dem Tier-1-Crawling.
3. Mach den Dedup: erst den Slack-Backfill, dann den Abgleich mit dem Log.
4. Prüfe die Relevanz:
   - Namensvetter-, Widget- und Eigenkanal-Prüfung
   - Tonalität in 4 Stufen:
     - 🔴 kritisch: Vorwürfe, Rechtliches, Warnungen
     - 🟠 negativ: Unzufriedenheit
     - ⚪ neutral: Nennung, Vergleich
     - ✅ positiv: Empfehlung, Lob
5. Schreib den Report:
```
# 📰 {{Company}} Tagesmonitor – [DATUM]
## Neue Veröffentlichungen
### [Nr]. [Titel]
- **Medium:** … | **Datum:** … | **URL:** …
- **Erwähnte Person(en):** …
- **Tonalität:** 🔴/🟠/⚪/✅ | **Eigenkanal:** ja/nein
- **Zusammenfassung:** 2–3 Sätze, paraphrasiert
- **Reichweite:** monatliche Besuche des Mediums (Quelle)
## Bewertung
…
```
6. Aktualisiere das Log.
7. Poste den Slack-Digest in `#{{slack_channel}}`:
```
📰 *{{Company}} Tagesmonitor – [DATUM]*
[n] neue Erwähnung(en)
- [🔴/🟠/⚪/✅] *[Medium]* – [1 Satz] [ggf. [Eigenkanal]]
  <[URL]|→ Zum Beitrag>
```
Kritische und negative Treffer stehen zuerst. Bei 0 Treffern gilt: Ein manueller Aufruf postet nichts, der automatisierte Lauf postet immer (siehe Run-Prompt).

## Ablauf: Wöchentlicher Sammelbericht
- **Block A – {{Company}} & Team:** Werte die Feeds der letzten 7 Tage aus, unabhängig vom Dedup-Log. Dazu kommt die Web-Suche. Es gelten **dieselben Relevanz- und Widget-Prüfungen** wie beim Tagesmonitor.
- **Block B – Branche:** {{industry_queries}}. Wähle die Top 10 nach Reichweite, Relevanz und Neuigkeitswert.
- **Block C – Kunden & Partner:** {{client_queries}}. Nur Unternehmensnachrichten, keine Aktienanalysen.
- **Report:** Reichweitentabelle je Block, Gesamtreichweite, Fazit und Empfehlungen.

## Reichweite
Die Reichweite ist der Durchschnitt der monatlichen Besuche des Mediums, zum Beispiel aus Similarweb über die letzten 3 Monate, oder die Druckauflage. Ein Artikel in einer Rubrik einer sehr großen Domain zählt mit 1 % der Domain-Besuche. Ist kein Wert verfügbar, schreib „k. A.“ und schätze nicht. Die Reichweite im Report ist vorläufig. Verbindlich ist der Wert im Pressespiegel-Sheet.

## Qualitätsregeln
Keine erfundenen Artikel, jeder Artikel mit URL, keine Duplikate, Transparenz bei Fehlern, paraphrasieren statt zitieren. Für den Tagesmonitor ist das Dedup-Log bindend.
