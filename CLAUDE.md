# meuser.biz – Homepage

Website von meuser.biz (Homepages & Web-Apps). Antworten, Texte und Commit-Nachrichten auf Deutsch.

**Dieses Repository ist öffentlich.** Keine Zugangsdaten, API-Keys oder internen Notizen einchecken.

## Arbeiten an zwei Rechnern (MacBook und Windows-PC)

GitHub (`main`) ist der gemeinsame Stand.

1. **Vor jeder neuen Aufgabe**, bevor Dateien geändert werden: `git status`, dann `git pull --ff-only`.
2. Schlägt der Pull fehl oder liegen lokale Änderungen vor: nichts verwerfen oder überschreiben, sondern den Stand erklären und nachfragen.
3. **Nach der Arbeit** committen und pushen, sonst fehlt der Stand auf dem anderen Rechner. Vor jedem Push auf `main` nachfragen, denn er geht vermutlich automatisch live (siehe Deployment).
4. Am Ende sagen, ob noch etwas nicht committet oder nicht gepusht ist.

## Aufbau

- `Meuster Landing Page.dc.html` – Startseite: Inhalt, Styles und Logik in einer Datei. Vorlage in `<x-dc>` mit `{{ … }}` und `<sc-if>`, Logik im Skript `data-dc-script` (`class Component extends DCLogic`).
- `support.js` – generierte Laufzeit für die Startseite, nicht von Hand ändern. React liegt in `assets/vendor/`.
- `beispiele.html` – Übersicht der Beispiele; `beispiele/*.html` – 10 fiktive Beispiel-Homepages; `beispiele/bausteine/` – Baustein-Seiten je Kategorie (`_vorlage.html` ist die Vorlage und wird nicht ausgeliefert).
- `webdesign-<stadt>.html` – Stadtseiten, erzeugt aus der Startseite mit `python staedte/erstellen.py` (Mac: `python3`). Nicht von Hand ändern. Stadttexte stehen in `staedte/erstellen.py`, austauschbare Stellen der Startseite sind mit `<!--s:name-->…<!--/s-->` markiert. **Nach jeder Änderung an der Startseite das Skript ausführen**, es schreibt auch `sitemap.xml`.
- `impressum.html`, `datenschutz.html` – Styles in `assets/legal.css`.
- `postal-proxy/` – eigener kleiner Node-Dienst für das Kontaktformular, siehe `postal-proxy/README.md`.
- `github.md` – veralteter Sync-Vermerk, nicht als Quelle verwenden.

## Regeln

- Schriften, Bilder und Skripte lokal einbinden, nicht von Google, Unsplash oder CDNs laden (Datenschutz).
- Links auf die Startseite zeigen auf `/`, nicht auf den Dateinamen.
- Desktop, Mobil und „Bewegung reduzieren“ (`prefers-reduced-motion`) berücksichtigen. Die Startseite wechselt unter 1280 px auf das mobile Menü.
- meuser.biz bietet ausdrücklich **KI-Websites** an: KI spart Arbeitszeit und senkt den Preis, Konzept, Gestaltung und Prüfung bleiben persönlich. Texte sachlich halten, Mitbewerber nicht abwerten.
- Stadtseiten: je Stadt eigene Texte statt nur ausgetauschter Namen (Google wertet Kopien ab). Der Standort ist Tönisvorst, keine Büros in anderen Städten behaupten.
- Keine erfundenen Kundenstimmen oder Referenzen.
- Fehlende Angaben nicht erfinden, sondern erfragen. Platzhalter sind mit `class="todo"` markiert.

## Lokale Vorschau

`python -m http.server 8080` (Mac: `python3`) im Projektordner, dann
`http://localhost:8080/Meuster%20Landing%20Page.dc.html` öffnen. Links auf `/` zeigen lokal nur die Dateiliste.

## Deployment

`Dockerfile` baut ein nginx-Image; die `*.dc.html` im Hauptordner wird dabei zu `index.html`. Deshalb darf dort nur **eine** `*.dc.html` liegen. Interne Dateien gehören in `.dockerignore`. Ein Push auf `main` wird nach bisheriger Beobachtung automatisch auf https://meuser.biz veröffentlicht.

## Offene Punkte (Stand 30.12.2026)

- Pflichtangaben in `impressum.html` und `datenschutz.html` ergänzen (Platzhalter sind live).
- Startseite: „Musterstraße 1“ und Telefonnummer „+49 160 123 4567“ sehen nach Beispieldaten aus und sind live. Echte Angaben erfragen, danach auch im JSON-LD (`ProfessionalService` im `<head>`) ergänzen.
- Paketpreise und MwSt.-Hinweis auf der Startseite ergänzen (Platzhalter sind live).
- Kontaktformular: `CONTACT_ENDPOINT` ist leer, das Formular öffnet nur das E-Mail-Programm. Dafür den Postal-Proxy einrichten.
