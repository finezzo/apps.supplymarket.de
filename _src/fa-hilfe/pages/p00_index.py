CARDS = {
    "de": [
        ("erste-schritte.html", "Erste Schritte", "Welche Einrichtung passt, Admin-PIN, Einrichtungsassistent, Kiosk starten und verlassen."),
        ("formulare.html", "PDF-Formulare", "Ausfüllbare PDFs, Felder, Unterschriften, Dateinamen, Datenschutzhinweis."),
        ("pdf-ausfuellbar.html", "PDF ausfüllbar machen", "PDF ohne Felder? Kostenlose Werkzeuge, Tipps für Feldnamen, Einrichtungsservice."),
        ("ablaeufe.html", "Abläufe", "Mehrere Bildschirme mit Fragen, Wegen nach Antwort, Fotos und Testlauf."),
        ("beispiele.html", "Beispiel-Abläufe", "Sechs Abläufe von A bis Z zum Nachbauen, mit Einstellungen, Ablauf am iPad und Ergebnis."),
        ("variablen.html", "Variablen und Platzhalter", "Werte aus Eingaben, Scans und Bausteinen in Dateinamen, E-Mails, Bedingungen und Vorlagen verwenden."),
        ("datenlisten.html", "Datenlisten", "Stammdaten als CSV oder SharePoint-Liste, Nachschlagen und Antworten aus einer Liste."),
        ("scannen.html", "Scannen und Texterkennung", "Papierdokumente scannen, Werte auslesen, falsche Dokumente abweisen."),
        ("anwesenheit.html", "Anwesenheit", "Besucher am Empfang an- und abmelden, mit Beleg und SharePoint-Liste."),
        ("verbindungen.html", "Verbindungen", "SharePoint, Netzlaufwerk, FTP/SFTP, E-Mail, Webhook und Warteschlange."),
        ("flotte.html", "Mehrere iPads", "Gemeinsamer Ordner, QR-Einrichtung, Geräte-Status, Mac als Verwaltung."),
        ("mdm-intune.html", "MDM und Intune", "Verteilung über Apple Business Manager oder App Store, App-Konfiguration, Einzel-App-Modus."),
        ("einstellungen.html", "Einstellungen", "Timeout, Bildschirmschoner, Sprache, Sicherung, PIN, Zurücksetzen."),
        ("lizenz.html", "Lizenz", "Startphase, Stufen und Firmenlizenz für iPads ohne Apple-ID."),
        ("faq.html", "Häufige Fragen", "Kosten, Datenschutz, offline, PIN vergessen, Paperless-ngx und mehr."),
    ],
    "en": [
        ("getting-started.html", "Getting started", "Which setup fits, admin PIN, setup guide, start and leave the kiosk."),
        ("forms.html", "PDF forms", "Fillable PDFs, fields, signatures, file names, privacy notice."),
        ("fillable-pdf.html", "Make a PDF fillable", "PDF without fields? Free tools, tips for field names, setup service."),
        ("flows.html", "Flows", "Several screens with questions, paths by answer, photos and a test run."),
        ("examples.html", "Example flows", "Six flows from start to finish to rebuild, with settings, what happens on the iPad and the result."),
        ("variables.html", "Variables and placeholders", "Use values from inputs, scans and blocks in file names, emails, conditions and templates."),
        ("data-lists.html", "Data lists", "Master data as CSV or SharePoint list, looking up and answers from a list."),
        ("scanning.html", "Scanning and OCR", "Scan paper documents, read values, reject wrong documents."),
        ("attendance.html", "Attendance", "Check visitors in and out at reception, with receipt and SharePoint list."),
        ("connections.html", "Connections", "SharePoint, network share, FTP/SFTP, email, webhook and the queue."),
        ("fleet.html", "Multiple iPads", "Shared folder, QR setup, device status, Mac as management station."),
        ("mdm-intune.html", "MDM and Intune", "Distribution via Apple Business Manager or the App Store, app configuration, single app mode."),
        ("settings.html", "Settings", "Timeout, screensaver, language, backup, PIN, reset."),
        ("license.html", "License", "Launch phase, tiers and company license for iPads without an Apple ID."),
        ("faq.html", "FAQ", "Cost, privacy, offline, forgotten PIN, Paperless-ngx and more."),
    ],
}


def cards(lang):
    return '<div class="cards">' + "".join(
        f'<a class="card" href="{h}"><b>{t}</b><span>{d}</span></a>' for h, t, d in CARDS[lang]) + "</div>"


DE = f"""
<h2>Schnellstart</h2>
<ol class="steps">
  <li>App aus dem App Store laden, öffnen und die Admin-PIN festlegen.</li>
  <li>Mit dem Einrichtungsassistenten ein ausfüllbares PDF (oder das Demo-Formular) als Kachel anlegen.</li>
  <li>{'<span class="ui">Kiosk-Modus starten</span>'} und ausprobieren. Zurück geht es mit fünf Tippern oben rechts und der PIN.</li>
  <li>Unter <a href="verbindungen.html">Verbindungen</a> das echte Ziel einrichten, z.&nbsp;B. SharePoint oder ein Netzlaufwerk.</li>
</ol>

<h2>Alle Themen</h2>
{cards("de")}

<h2>Für die IT</h2>
<p>Sie verteilen FormsAutomator auf viele iPads? Lesen Sie <a href="flotte.html">Mehrere iPads</a> und
<a href="mdm-intune.html">Bereitstellung über MDM / VPP (Intune)</a>. Für SharePoint braucht jede Firma eine eigene
<a href="verbindungen.html#sharepoint">App-Registrierung in Entra</a>.</p>
"""

EN = f"""
<h2>Quick start</h2>
<ol class="steps">
  <li>Download the app from the App Store, open it and set the admin PIN.</li>
  <li>Use the setup guide to turn a fillable PDF (or the demo form) into a tile.</li>
  <li>{'<span class="ui">Start kiosk mode</span>'} and try it. To get back, tap the top right five times and enter the PIN.</li>
  <li>Under <a href="connections.html">Connections</a>, set up the real destination, e.g. SharePoint or a network share.</li>
</ol>

<h2>All topics</h2>
{cards("en")}

<h2>For IT</h2>
<p>Rolling out FormsAutomator to many iPads? Read <a href="fleet.html">Multiple iPads</a> and
<a href="mdm-intune.html">Deployment via MDM / VPP (Intune)</a>. For SharePoint, each company needs its own
<a href="connections.html#sharepoint">app registration in Entra</a>.</p>
"""

PAGE = {
    "order": 0,
    "slug": {"de": "", "en": ""},
    "de": {"nav": "Übersicht", "title": "FormsAutomator Hilfe",
           "lead": '<p class="lead">Anleitungen für FormsAutomator auf dem iPad: Formulare einrichten, Dokumente an Ihre Ziele '
                   "senden und viele iPads zentral verwalten, auch per Intune.</p>",
           "desc": "Hilfe und Dokumentation zu FormsAutomator: Erste Schritte, PDF-Formulare, Abläufe, Scannen, Anwesenheit, Verbindungen, mehrere iPads, MDM mit Intune und häufige Fragen.",
           "body": DE},
    "en": {"nav": "Overview", "title": "FormsAutomator Help",
           "lead": '<p class="lead">Guides for FormsAutomator on the iPad: set up forms, send documents to your destinations and '
                   "manage many iPads centrally, including via Intune.</p>",
           "desc": "Help and documentation for FormsAutomator: getting started, PDF forms, flows, scanning, attendance, connections, multiple iPads, MDM with Intune and FAQ.",
           "body": EN},
}
