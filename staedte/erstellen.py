#!/usr/bin/env python3
"""Erzeugt aus der Startseite je Stadt eine eigene Seite (webdesign-<stadt>.html) und die sitemap.xml.

Aufruf im Projektordner:  python staedte/erstellen.py   (Mac: python3)

Die Startseite enthält austauschbare Stellen: <!--s:NAME-->Text<!--/s-->.
Alles außerhalb dieser Stellen ist auf allen Seiten gleich. Texte je Stadt stehen unten in STAEDTE.
Die erzeugten Seiten nicht von Hand ändern, sie werden beim nächsten Aufruf überschrieben.
"""
import html
import json
import re
from pathlib import Path

ORDNER = Path(__file__).resolve().parent.parent
START = ORDNER / "Meuster Landing Page.dc.html"
BASIS = "https://meuser.biz/"

STAEDTE = {
    "Krefeld": {
        "datei": "webdesign-krefeld.html",
        "beschreibung": "Webdesign für Krefeld: individuelle KI-Websites und Web-Apps vom Ansprechpartner aus der Nachbarstadt Tönisvorst. Fester Preis, kostenloses Erstgespräch.",
        "pill": "Ihre Webagentur aus der Nachbarstadt",
        "hero": "Ob Handel in der Innenstadt, Praxis in Bockum oder Betrieb in Uerdingen: Wir gestalten individuelle KI-Websites und Web-Apps für Krefelder Unternehmen. Persönlich betreut, vom ersten Gespräch bis zum Livegang.",
        "vorteil": "In einer Großstadt wie Krefeld haben Ihre Kunden die Wahl. Umso wichtiger ist eine Website, die auf einen Blick zeigt, was Sie von anderen Anbietern unterscheidet, und den Weg zu Ihnen einfach macht.",
        "ort1": "Krefeld ist als Samt- und Seidenstadt bekannt und heute ein vielseitiger Wirtschaftsstandort mit Industrie, Handel, Handwerk und Dienstleistung. Entsprechend unterschiedlich sind die Anforderungen an eine Website, und genau darauf gehen wir ein.",
        "ort2": "Unser Standort Tönisvorst grenzt direkt an Krefeld. Sie haben also einen Ansprechpartner aus der Nachbarschaft und klären alles Wichtige unkompliziert per Telefon, Video oder E-Mail.",
        "faq": [
            ("Haben Sie ein Büro in Krefeld?", "Nein, wir sitzen in Tönisvorst, der direkten Nachbarstadt im Westen von Krefeld. Für die Zusammenarbeit macht das keinen Unterschied: Sie haben einen festen Ansprechpartner und erreichen ihn auf kurzem Weg."),
            ("Wie hebt sich meine Website in Krefeld vom Wettbewerb ab?", "Mit einer klaren Aussage statt austauschbarer Texte. Wir arbeiten im Erstgespräch heraus, was Ihr Angebot besonders macht, und richten Aufbau, Bilder und Texte danach aus."),
        ],
    },
    "Kempen": {
        "datei": "webdesign-kempen.html",
        "beschreibung": "Webdesign für Kempen: individuelle KI-Websites für Geschäfte, Gastronomie, Praxen und Handwerk. Webagentur aus dem benachbarten Tönisvorst. Jetzt beraten lassen.",
        "pill": "Ihre Webagentur aus dem Kreis Viersen",
        "hero": "Vom Geschäft in der Altstadt bis zum Handwerksbetrieb: Wir gestalten individuelle KI-Websites und Web-Apps für Unternehmen und Vereine in Kempen. Persönlich betreut, vom ersten Gespräch bis zum Livegang.",
        "vorteil": "Wer in Kempen einkaufen, essen gehen oder einen Termin buchen möchte, schaut vorher oft aufs Smartphone. Ihre Website sollte dann sofort zeigen, was Sie anbieten, wann Sie geöffnet haben und wie man Sie erreicht.",
        "ort1": "Kempen lebt von seiner historischen Altstadt mit inhabergeführten Geschäften, Cafés und Restaurants. Dieses Persönliche soll auch online spürbar sein: mit eigenen Bildern, klaren Texten und einem Design, das zu Ihrem Haus passt.",
        "ort2": "Tönisvorst und Kempen sind Nachbarstädte im Kreis Viersen. Wir kennen die Region und sind für Sie auf kurzem Weg erreichbar, ob per Telefon, Video oder E-Mail.",
        "faq": [
            ("Lohnt sich eine Website für ein kleines Geschäft in Kempen?", "Ja, wenn sie die richtigen Fragen beantwortet: Was gibt es bei Ihnen, wann haben Sie geöffnet, wo kann man parken und wie erreicht man Sie? Dafür reicht häufig schon ein gut gemachter Onepager."),
            ("Können Gäste über meine Website reservieren oder Termine buchen?", "Ja. Wir binden auf Wunsch ein Reservierungs- oder Buchungssystem ein oder entwickeln eine Lösung, die zu Ihren Abläufen passt."),
        ],
    },
    "Willich": {
        "datei": "webdesign-willich.html",
        "beschreibung": "Webdesign für Willich, Anrath, Schiefbahn und Neersen: individuelle KI-Websites und Web-Apps für Mittelstand und Handwerk. Kostenloses Erstgespräch.",
        "pill": "Für Willich, Anrath, Schiefbahn und Neersen",
        "hero": "Wir gestalten individuelle KI-Websites und Web-Apps für Mittelstand, Handwerk, Praxen und Vereine in allen vier Willicher Stadtteilen. Persönlich betreut, vom ersten Gespräch bis zum Livegang.",
        "vorteil": "Geschäftskunden und Bewerber informieren sich online, bevor sie Kontakt aufnehmen. Ihre Website sollte Leistungen, Ansprechpartner und offene Stellen so zeigen, dass aus Interesse ein Gespräch wird.",
        "ort1": "Mit seinen großen Gewerbegebieten ist Willich Standort vieler mittelständischer Unternehmen, dazu kommen Handwerk und Handel in den Ortskernen. Wir gestalten Websites für beide Seiten: den Firmenauftritt mit vielen Leistungen ebenso wie die übersichtliche Seite für den Betrieb vor Ort.",
        "ort2": "Willich und Tönisvorst grenzen aneinander und gehören beide zum Kreis Viersen. Ihr Ansprechpartner sitzt also ganz in der Nähe und ist per Telefon, Video und E-Mail direkt für Sie da.",
        "faq": [
            ("Können Sie auch mehrsprachige Firmen-Websites umsetzen?", "Ja. Wir legen den Aufbau so an, dass sich weitere Sprachen sauber einbinden lassen. Welche Sprachen Sie benötigen, klären wir im Erstgespräch."),
            ("Kann die Website uns bei der Suche nach Mitarbeitern helfen?", "Ja. Eine gut gemachte Karriereseite zeigt Ihr Team, Ihre offenen Stellen und einen einfachen Weg zur Bewerbung, der auch am Smartphone funktioniert."),
        ],
    },
    "Viersen": {
        "datei": "webdesign-viersen.html",
        "beschreibung": "Webdesign für Viersen, Dülken, Süchteln und Boisheim: individuelle KI-Websites und Web-Apps aus der Nachbarstadt Tönisvorst. Kostenloses Erstgespräch.",
        "pill": "Für Viersen, Dülken, Süchteln und Boisheim",
        "hero": "Wir gestalten individuelle KI-Websites und Web-Apps für Unternehmen, Praxen, Handwerksbetriebe und Vereine in Viersen und seinen Stadtteilen. Persönlich betreut, vom ersten Gespräch bis zum Livegang.",
        "vorteil": "Viele Betriebe in Viersen leben von Empfehlungen. Wer empfohlen wird, wird anschließend gesucht: Eine überzeugende Website bestätigt den guten Eindruck und macht die Kontaktaufnahme leicht.",
        "ort1": "Viersen ist Kreisstadt und besteht aus Stadtteilen mit eigenem Charakter, von der Innenstadt über Dülken und Süchteln bis Boisheim. Wir achten darauf, dass Ihre Website klar zeigt, wo Sie zu finden sind und für welches Gebiet Sie arbeiten.",
        "ort2": "Tönisvorst liegt im Kreis Viersen und grenzt direkt an Ihre Stadt. Sie bekommen einen festen Ansprechpartner aus der Region, den Sie per Telefon, Video und E-Mail direkt erreichen.",
        "faq": [
            ("Gestalten Sie auch Websites für Vereine in Viersen?", "Ja. Für Vereine setzen wir Seiten um, auf denen Termine, Ansprechpartner und Neuigkeiten schnell zu finden sind. Auf Wunsch können mehrere Personen die Inhalte pflegen."),
            ("Wie werde ich in Viersen und den Stadtteilen besser gefunden?", "Mit einer technisch sauberen Website, klaren Angaben zu Leistungen und Einzugsgebiet und einem gepflegten Google-Unternehmensprofil. Die SEO-Grundlagen sind bei unseren Websites enthalten, eine bestimmte Platzierung kann aber niemand seriös garantieren."),
        ],
    },
    "Meerbusch": {
        "datei": "webdesign-meerbusch.html",
        "beschreibung": "Webdesign für Meerbusch, Büderich, Osterath und Lank-Latum: hochwertige, individuelle KI-Websites für Kanzleien, Praxen und Dienstleister.",
        "pill": "Für Büderich, Osterath und Lank-Latum",
        "hero": "Wir gestalten hochwertige, individuelle KI-Websites für Kanzleien, Praxen, Dienstleister und Geschäfte in Meerbusch. Persönlich betreut, vom ersten Gespräch bis zum Livegang.",
        "vorteil": "Wer Beratung, Behandlung oder eine hochwertige Dienstleistung sucht, achtet auf Details. Ein ruhiges Design, gute Bilder und verständliche Texte schaffen Vertrauen, noch bevor Sie das erste Mal miteinander sprechen.",
        "ort1": "Meerbusch liegt am Rhein zwischen Krefeld und Düsseldorf. Ihre Kunden vergleichen deshalb nicht nur vor Ort, sondern auch mit Anbietern in beiden Großstädten. Eine Website mit klarem Profil hilft Ihnen, in diesem Umfeld zu überzeugen.",
        "ort2": "Von unserem Standort Tönisvorst, auf der anderen Seite von Krefeld, betreuen wir Sie persönlich und ohne lange Abstimmungswege: per Telefon, Video und E-Mail, immer mit demselben Ansprechpartner.",
        "faq": [
            ("Setzen Sie auch Websites für Kanzleien und Praxen um?", "Ja. Gerade hier kommt es auf einen seriösen Auftritt, gut verständliche Leistungen und einfache Kontaktwege an. Berufsrechtliche Vorgaben zu Ihren Inhalten stimmen Sie bitte mit Ihrer Kammer ab, wir setzen sie dann entsprechend um."),
            ("Können Sie unser bestehendes Erscheinungsbild übernehmen?", "Ja. Logo, Farben und Schriften übernehmen wir gern und entwickeln daraus ein stimmiges Design für Ihre Website."),
        ],
    },
    "Mönchengladbach": {
        "datei": "webdesign-moenchengladbach.html",
        "beschreibung": "Webdesign für Mönchengladbach und Rheydt: individuelle KI-Websites und Web-Apps für Unternehmen, Handwerk und Start-ups. Kostenloses Erstgespräch.",
        "pill": "Für Gladbach, Rheydt und Umgebung",
        "hero": "Wir gestalten individuelle KI-Websites und entwickeln Web-Apps für Unternehmen, Handwerksbetriebe und Gründer in Mönchengladbach. Persönlich betreut, vom ersten Gespräch bis zum Livegang.",
        "vorteil": "Mönchengladbach ist die größte Stadt am linken Niederrhein, und in fast jeder Branche gibt es mehrere Anbieter. Eine klare, schnelle Website hilft Interessenten, sich für Sie zu entscheiden.",
        "ort1": "Die Textilindustrie hat Mönchengladbach geprägt, heute kommen Logistik, Handel, Dienstleistung und junge Unternehmen dazu. Für etablierte Betriebe modernisieren wir bestehende Auftritte, für Gründer entwickeln wir einen Start, der später mitwachsen kann.",
        "ort2": "Von Tönisvorst aus betreuen wir Kunden am gesamten Niederrhein. Sie haben einen festen Ansprechpartner und erreichen ihn direkt per Telefon, Video oder E-Mail.",
        "faq": [
            ("Ich gründe gerade in Mönchengladbach. Womit fange ich an?", "Meist mit einem Onepager: eine übersichtliche Seite mit Angebot, Person und Kontakt. Wenn Ihr Unternehmen wächst, bauen wir die Website Schritt für Schritt aus."),
            ("Entwickeln Sie auch Web-Apps für interne Abläufe?", "Ja, zum Beispiel für Buchungen, Kundenportale oder die Verwaltung von Aufträgen. Wir sehen uns Ihre Abläufe an und entwickeln die Anwendung schrittweise mit Vorschau."),
        ],
    },
    "Düsseldorf": {
        "datei": "webdesign-duesseldorf.html",
        "beschreibung": "Webdesign für Düsseldorf: individuelle KI-Websites und Web-Apps vom kleinen, spezialisierten Team am Niederrhein. Fester Ansprechpartner, fester Preis.",
        "pill": "Persönlich betreut vom Niederrhein aus",
        "hero": "Wir gestalten individuelle KI-Websites und Web-Apps für Unternehmen, Kanzleien, Praxen und Dienstleister in Düsseldorf. Als kleines Team mit festem Ansprechpartner, vom ersten Gespräch bis zum Livegang.",
        "vorteil": "In der Landeshauptstadt ist der Wettbewerb groß und der erste Eindruck schnell gemacht. Ihre Website muss in wenigen Sekunden zeigen, für wen Sie arbeiten, was Sie leisten und warum man Ihnen vertrauen kann.",
        "ort1": "Düsseldorf steht für Handel, Messe, Mode und Beratung und hat eine entsprechend große Agenturlandschaft. Wir sind bewusst klein: Sie sprechen von Anfang bis Ende mit derselben Person und erhalten ein klar umrissenes Angebot zum festen Preis.",
        "ort2": "Unser Standort ist Tönisvorst am Niederrhein. Für Kunden aus Düsseldorf arbeiten wir per Telefon, Video und E-Mail, mit kurzen Abstimmungen und einer Vorschau, die Sie jederzeit online ansehen können.",
        "faq": [
            ("Warum eine Webagentur aus Tönisvorst statt aus Düsseldorf?", "Weil es auf die Zusammenarbeit ankommt. Bei uns haben Sie einen festen Ansprechpartner, kurze Wege und einen verbindlichen Festpreis. Die Abstimmung läuft bequem per Telefon, Video und E-Mail."),
            ("Können Sie eine Landingpage für eine Messe oder Kampagne umsetzen?", "Ja. Eine Landingpage konzentriert sich auf ein Angebot und ein Ziel, zum Beispiel eine Terminvereinbarung oder Anmeldung. Nennen Sie uns im Erstgespräch Ihren Termin, dann planen wir entsprechend."),
        ],
    },
}

ICON = ('<span class="faq-icon"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="#0F172A" '
        'stroke-width="2.4" stroke-linecap="round"><path d="M12 5v14M5 12h14"></path></svg></span>')


def setze(seite, name, inhalt):
    neu, anzahl = re.subn(rf"(<!--s:{name}-->).*?(<!--/s-->)", lambda m: m[1] + inhalt + m[2], seite, flags=re.S)
    if anzahl != 1:
        raise SystemExit(f"Stelle „{name}“ kommt {anzahl}-mal in der Startseite vor, erwartet wird genau einmal.")
    return neu


def ersetze(seite, muster, inhalt, erwartet=1):
    neu, anzahl = re.subn(muster, lambda m: m[1] + inhalt + m[2], seite)
    if anzahl != erwartet:
        raise SystemExit(f"Muster {muster!r}: {anzahl} Treffer, erwartet {erwartet}.")
    return neu


def links(aktiv, rahmen):
    ziele = [("Tönisvorst", "/")] + [(n, d["datei"]) for n, d in STAEDTE.items()]
    if rahmen == "liste":
        punkte = "".join(f"<li><b>Webdesign {n}</b></li>" if n == aktiv else f'<li><a href="{z}">Webdesign {n}</a></li>' for n, z in ziele)
        return f'<div class="staedte"><h3>Webdesign in Ihrer Nähe</h3><ul>{punkte}</ul></div>'
    return '<div class="fuss-staedte">' + "".join(f"<span>{n}</span>" if n == aktiv else f'<a href="{z}">{n}</a>' for n, z in ziele) + "</div>"


def stadtseite(vorlage, name, d):
    s = vorlage
    adresse = BASIS + d["datei"]
    titel = f"Webdesign {name} – KI-Websites &amp; Web-Apps | meuser.biz"
    text = html.escape(d["beschreibung"])
    s = ersetze(s, r"(<title>).*?(</title>)", titel)
    s = ersetze(s, r'(<meta property="og:title" content=").*?(">)', titel)
    s = ersetze(s, r'(<meta name="description" content=").*?(">)', text)
    s = ersetze(s, r'(<meta property="og:description" content=").*?(">)', text)
    s = ersetze(s, r'(<link rel="canonical" href=").*?(">)', adresse)
    s = ersetze(s, r'(<meta property="og:url" content=").*?(">)', adresse)
    leistung = json.dumps({
        "@context": "https://schema.org", "@type": "Service", "name": f"Webdesign {name}", "serviceType": "Webdesign",
        "description": d["beschreibung"], "url": adresse, "provider": {"@id": BASIS + "#firma"},
        "areaServed": {"@type": "City", "name": name}}, ensure_ascii=False, indent=2)
    s = s.replace("</head>", f'<script type="application/ld+json">\n{leistung}\n</script>\n</head>', 1)
    s = s.replace("<!DOCTYPE html>", "<!DOCTYPE html>\n<!-- Erzeugt von staedte/erstellen.py, nicht von Hand ändern -->", 1)

    for stelle in ("pill", "hero", "vorteil", "ort1", "ort2"):
        s = setze(s, stelle, d[stelle])
    s = setze(s, "h1", f"Webdesign {name}.")
    s = setze(s, "leist", f"Für Unternehmen aus {name} und der ganzen Region.")
    s = setze(s, "ort_h2", f"Webdesign für {name}")
    s = setze(s, "cta", f"Wir beraten Unternehmen aus {name} persönlich, kostenlos und unverbindlich.")
    s = setze(s, "kontakt", f"Erzählen Sie uns kurz von Ihrem Vorhaben in {name}")
    s = setze(s, "foot", f"KI-Websites und Web-Apps für {name}. Unser Standort ist Tönisvorst bei Krefeld.")
    s = setze(s, "faq", "".join(f'          <details class="faq-item">\n            <summary>{f}{ICON}</summary>\n            <p>{a}</p>\n          </details>\n' for f, a in d["faq"]))
    # Stadt auf der Karte hervorheben
    s, n = re.subn(rf'(<text x="[^>]*)>{name}</text>', rf'\1 fill="#fff" font-weight="800" text-decoration="underline">{name}</text>', s)
    if n != 1:
        raise SystemExit(f"{name} fehlt auf der Karte.")
    return s


def main():
    start = START.read_text(encoding="utf-8")
    start = setze(start, "staedte", links("Tönisvorst", "liste"))
    start = setze(start, "fuss", links("Tönisvorst", "fuss"))
    START.write_bytes(start.encode("utf-8"))
    for name, d in STAEDTE.items():
        s = stadtseite(start, name, d)
        s = setze(s, "staedte", links(name, "liste"))
        s = setze(s, "fuss", links(name, "fuss"))
        (ORDNER / d["datei"]).write_bytes(s.encode("utf-8"))
        print("erstellt:", d["datei"])
    seiten = [("", "1.0")] + [(d["datei"], "0.9") for d in STAEDTE.values()] + [("beispiele.html", "0.8")]
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sitemap += "".join(f"  <url><loc>{BASIS}{p}</loc><priority>{w}</priority></url>\n" for p, w in seiten) + "</urlset>\n"
    (ORDNER / "sitemap.xml").write_bytes(sitemap.encode("utf-8"))


if __name__ == "__main__":
    main()
