from common import fig, ui

DE = f"""
<h2>Was Sie brauchen</h2>
<ul>
  <li>Ein iPad mit iPadOS 17 oder neuer.</li>
  <li>FormsAutomator aus dem App Store.</li>
  <li>Für den Anfang reicht ein ausfüllbares PDF-Formular. Ohne eigenes PDF können Sie mit dem eingebauten Demo-Formular starten.</li>
</ul>

<h2>Ersteinrichtung: Admin-PIN festlegen</h2>
<p>Beim ersten Start zeigt die App {ui("Willkommen bei FormsAutomator")}. Unten legen Sie die Admin-PIN fest. Sie schützt den
Verwaltungsbereich mit Formularen, Verbindungen und Warteschlange.</p>
<ol class="steps">
  <li>PIN zweimal eingeben ({ui("PIN")} und {ui("PIN wiederholen")}). Die PIN besteht nur aus Ziffern, mindestens 4.</li>
  <li>{ui("Einrichtung abschließen")} tippen.</li>
  <li>Den Hinweis {ui("PIN gut merken!")} mit {ui("PIN gemerkt – Einrichtung abschließen")} bestätigen. Danach öffnet sich der Verwaltungsbereich.</li>
</ol>
<div class="box warn"><p><strong>Die PIN lässt sich nicht wiederherstellen.</strong> Ist sie vergessen, hilft nur, die App zu löschen und
neu zu installieren. Dabei gehen alle Formulare, Verbindungen und noch nicht zugestellten Dokumente auf diesem iPad verloren.
Auf Geräten, die Ihre IT per MDM verwaltet, kann die PIN zentral vorgegeben werden (siehe <a href="mdm-intune.html">MDM mit Intune</a>).</p></div>
<p>Gibt es schon ein eingerichtetes iPad? Dann tippen Sie vor der PIN auf {ui("Von anderem iPad übernehmen")} und scannen dessen QR-Code.
Die Verbindungen samt Passwörtern kommen dann mit, die Formulare folgen über die Synchronisation
(siehe <a href="flotte.html">Mehrere iPads</a>).</p>
{fig("de", "einrichtung-start", "Ersteinrichtung mit Admin-PIN", "Ersteinrichtung: unten die Admin-PIN, darüber die Übernahme von einem anderen iPad.")}

<h2>Der Einrichtungsassistent</h2>
<p>Ist noch kein Formular angelegt, startet der Assistent {ui("Schritt 1 von 3")} von selbst, einmalig. Später starten Sie ihn unter
{ui("Einstellungen")} › {ui("Hilfe")} › {ui("Einrichtungsassistent starten")}, mit {ui("Schritt für Schritt einrichten")} in der
leeren Workflow-Liste oder über <kbd>+</kbd> › {ui("Assistent: PDF-Formular einrichten …")}.</p>
<ol class="steps">
  <li><strong>PDF-Formular auswählen.</strong> {ui("PDF auswählen")} öffnet die Dateiauswahl. Zum Ausprobieren genügt
      {ui("Stattdessen Demo-Formular verwenden")}. Hat das PDF keine Formularfelder, kann es nur unterschrieben werden
      (siehe <a href="pdf-ausfuellbar.html">PDF ausfüllbar machen</a>).</li>
  <li><strong>Wohin soll das fertige PDF?</strong> Vergeben Sie unter {ui("Name der Kachel")} den Namen, der im Kiosk erscheint.
      Für den Anfang ist {ui("Ordner auf diesem iPad")} am einfachsten: Die fertigen PDFs liegen dann in der Dateien-App unter
      {ui("Auf meinem iPad › FormsAutomator › Delivered")}. Mit {ui("E-Mail, Server oder Cloud")} geht es nach dem Assistenten
      zu den <a href="verbindungen.html">Verbindungen</a>.</li>
  <li><strong>Fast geschafft.</strong> {ui("Kachel im Kiosk anzeigen")} schaltet das Formular aktiv. Danach wählen Sie
      {ui("Kiosk-Modus starten und ausprobieren")}, {ui("Fertig, im Admin-Bereich bleiben")} oder {ui("Im Editor feinabstimmen")}.</li>
</ol>
{fig("de", "assistent-1", "Einrichtungsassistent, Schritt 1", "Schritt 1: eigenes PDF wählen oder das Demo-Formular nehmen.", kind="sheet")}
{fig("de", "assistent-3", "Einrichtungsassistent, Schritt 3", "Schritt 3: Kachel einschalten und den Kiosk ausprobieren. Mit dem Demo-Formular entfällt Schritt 2.", kind="sheet")}
<p>Der Assistent richtet PDF-Formulare ein. Scan-Workflows, Anwesenheitslisten und Abläufe mit Bedingungen legen Sie in der
Workflow-Liste über <kbd>+</kbd> oben rechts an (siehe <a href="formulare.html">Formulare</a>, <a href="ablaeufe.html">Abläufe</a>,
<a href="scannen.html">Scannen</a>, <a href="anwesenheit.html">Anwesenheit</a>).</p>

<h2>Kiosk-Modus starten und verlassen</h2>
<p>Im Kiosk sehen Besucher und Mitarbeitende nur die aktiven Formulare als Kacheln. Den Kiosk starten Sie unten in der Seitenleiste
mit {ui("Kiosk-Modus starten")}.</p>
{fig("de", "kiosk-start", "Kiosk-Startbildschirm mit Kacheln", "Der Kiosk zeigt jedes aktive Formular als Kachel.")}
<div class="box"><p><strong>Zurück in den Verwaltungsbereich:</strong> Tippen Sie 5-mal schnell hintereinander (innerhalb von 3 Sekunden)
oben rechts in die Ecke des Bildschirms und geben Sie die Admin-PIN ein. Das funktioniert auf allen Kiosk-Bildschirmen, auch in einem
geöffneten Formular.</p></div>
<ul>
  <li>Nach 5 falschen PINs sperrt die Eingabe für 1 Minute. Weitere Fehlversuche verlängern die Sperre schrittweise bis auf 60 Minuten.</li>
  <li>Ein unbenutzter Verwaltungsbereich schließt sich nach 10 Minuten von selbst (nie früher als die Kiosk-Rückkehrzeit).</li>
  <li>Ist kein Formular aktiv, zeigt der Kiosk {ui("Keine Angebote verfügbar")} und, solange die Einrichtungshilfen an sind,
      den Hinweis auf die 5 Tipps oben rechts.</li>
</ul>

<h2>Das iPad im Kiosk festhalten</h2>
<p>FormsAutomator blendet im Kiosk die Statusleiste aus, kann aber selbst nicht verhindern, dass jemand die App verlässt. Dafür gibt es
zwei Wege von Apple:</p>
<table>
  <tr><th></th><th>Geführter Zugriff</th><th>Einzel-App-Modus per MDM</th></tr>
  <tr><td>Einrichtung</td><td>am iPad selbst: Einstellungen › Bedienungshilfen › Geführter Zugriff</td>
      <td>zentral über Ihr MDM, z.&nbsp;B. Intune (betreutes iPad nötig)</td></tr>
  <tr><td>Start</td><td>in FormsAutomator 3-mal die Seitentaste drücken (bei iPads mit Home-Taste diese)</td><td>automatisch</td></tr>
  <tr><td>Nach Neustart</td><td>muss neu gestartet werden</td><td>bleibt aktiv</td></tr>
  <tr><td>Geeignet für</td><td>einzelne iPads</td><td>Flotten, dauerhafte Kiosk-Geräte</td></tr>
</table>
<p>Wählen Sie für den Geführten Zugriff einen anderen Code als die Admin-PIN. Wie der Einzel-App-Modus in Intune eingestellt wird,
steht unter <a href="mdm-intune.html#einzel-app-modus">MDM mit Intune</a>.</p>

<h2>Der Verwaltungsbereich im Überblick</h2>
<table>
  <tr><th>Bereich</th><th>Wofür</th></tr>
  <tr><td>{ui("Workflows")}</td><td>Formulare, Scans, Abläufe und Anwesenheitslisten anlegen und aktivieren</td></tr>
  <tr><td>{ui("Verbindungen")}</td><td>Ziele für die fertigen PDFs: SharePoint, Netzlaufwerk, FTP/SFTP, E-Mail, Webhook, lokaler Ordner</td></tr>
  <tr><td>{ui("Synchronisation")}</td><td>mehrere iPads über einen gemeinsamen Verwaltungsordner versorgen</td></tr>
  <tr><td>{ui("Geräte-Status")}</td><td>Übersicht aller iPads (erscheint, sobald eine Synchronisation eingerichtet ist)</td></tr>
  <tr><td>{ui("Warteschlange")}</td><td>was noch zugestellt wird und was schon angekommen ist</td></tr>
  <tr><td>{ui("Einstellungen")}</td><td>Kiosk, Bildschirmschoner, Sprache, Schriftgröße, PIN, Export und Zurücksetzen</td></tr>
  <tr><td>{ui("Hilfe &amp; Support")}</td><td>Feedback, Fehler melden, Idee vorschlagen</td></tr>
  <tr><td>{ui("Lizenz: …")}</td><td>aktuelle Stufe und Firmenlizenz</td></tr>
</table>
"""

EN = f"""
<h2>What you need</h2>
<ul>
  <li>An iPad with iPadOS 17 or later.</li>
  <li>FormsAutomator from the App Store.</li>
  <li>A fillable PDF form to begin with. Without your own PDF you can start with the built-in demo form.</li>
</ul>

<h2>First-run setup: set the admin PIN</h2>
<p>On first launch the app shows {ui("Welcome to FormsAutomator")}. At the bottom you set the admin PIN. It protects the
admin area with forms, connections and the queue.</p>
<ol class="steps">
  <li>Enter the PIN twice ({ui("PIN")} and {ui("Repeat PIN")}). The PIN consists of digits only, at least 4.</li>
  <li>Tap {ui("Finish setup")}.</li>
  <li>Confirm the {ui("Remember your PIN!")} notice with {ui("PIN memorized – finish setup")}. The admin area opens.</li>
</ol>
<div class="box warn"><p><strong>The PIN cannot be recovered.</strong> If it is forgotten, the only way out is to delete and reinstall
the app. All forms, connections and undelivered documents on this iPad are lost. On devices your IT manages via MDM, the PIN can be set
centrally (see <a href="mdm-intune.html">MDM with Intune</a>).</p></div>
<p>Is there already a configured iPad? Then tap {ui("Adopt from another iPad")} before setting the PIN and scan its QR code.
Connections including passwords are transferred; the forms follow via synchronization (see <a href="fleet.html">Multiple iPads</a>).</p>
{fig("en", "einrichtung-start", "First-run setup with admin PIN", "First-run setup: the admin PIN at the bottom, adopting from another iPad above it.")}

<h2>The setup guide</h2>
<p>If no form exists yet, the guide {ui("Step 1 of 3")} starts by itself, once. Later you start it under
{ui("Settings")} › {ui("Help")} › {ui("Start setup guide")}, with {ui("Set up step by step")} in the empty workflow list, or via
<kbd>+</kbd> › {ui("Assistant: Set up a PDF form …")}.</p>
<ol class="steps">
  <li><strong>Choose a PDF form.</strong> {ui("Choose PDF")} opens the file picker. To try things out,
      {ui("Use the demo form instead")} is enough. A PDF without form fields can only be signed
      (see <a href="fillable-pdf.html">Make a PDF fillable</a>).</li>
  <li><strong>Where should the finished PDF go?</strong> Under {ui("Tile name")} enter the name shown in the kiosk.
      {ui("Folder on this iPad")} is the easiest start: finished PDFs then appear in the Files app under
      {ui("On My iPad › FormsAutomator › Delivered")}. With {ui("Email, server or cloud")} you continue to
      <a href="connections.html">Connections</a> after the guide.</li>
  <li><strong>Almost done.</strong> {ui("Show tile in the kiosk")} activates the form. Then choose
      {ui("Start kiosk mode and try it out")}, {ui("Done, stay in the admin area")} or {ui("Fine-tune in the editor")}.</li>
</ol>
{fig("en", "assistent-1", "Setup guide, step 1", "Step 1: choose your own PDF or use the demo form.", kind="sheet")}
{fig("en", "assistent-3", "Setup guide, step 3", "Step 3: turn on the tile and try the kiosk. With the demo form, step 2 is skipped.", kind="sheet")}
<p>The guide sets up PDF forms. Scan workflows, attendance lists and flows with conditions are created in the workflow list via
<kbd>+</kbd> at the top right (see <a href="forms.html">Forms</a>, <a href="flows.html">Flows</a>,
<a href="scanning.html">Scanning</a>, <a href="attendance.html">Attendance</a>).</p>

<h2>Start and leave kiosk mode</h2>
<p>In the kiosk, visitors and staff only see the active forms as tiles. Start the kiosk at the bottom of the sidebar with
{ui("Start kiosk mode")}.</p>
{fig("en", "kiosk-start", "Kiosk start screen with tiles", "The kiosk shows each active form as a tile.")}
<div class="box"><p><strong>Back to the admin area:</strong> tap the top right corner of the screen 5 times in quick succession
(within 3 seconds) and enter the admin PIN. This works on every kiosk screen, including an open form.</p></div>
<ul>
  <li>After 5 wrong PINs, input is locked for 1 minute. Further failed attempts extend the lock step by step up to 60 minutes.</li>
  <li>An unused admin area closes by itself after 10 minutes (never sooner than the kiosk reset time).</li>
  <li>If no form is active, the kiosk shows {ui("No offers available")} and, while setup hints are on, the hint about the
      5 taps at the top right.</li>
</ul>

<h2>Keep the iPad in the kiosk</h2>
<p>FormsAutomator hides the status bar in the kiosk, but it cannot stop anyone from leaving the app by itself. Apple offers two ways
for that:</p>
<table>
  <tr><th></th><th>Guided Access</th><th>Single App Mode via MDM</th></tr>
  <tr><td>Setup</td><td>on the iPad itself: Settings › Accessibility › Guided Access</td>
      <td>centrally in your MDM, e.g. Intune (supervised iPad required)</td></tr>
  <tr><td>Start</td><td>triple-click the side button in FormsAutomator (the Home button on iPads that have one)</td><td>automatic</td></tr>
  <tr><td>After a restart</td><td>must be started again</td><td>stays active</td></tr>
  <tr><td>Suited for</td><td>single iPads</td><td>fleets, permanent kiosk devices</td></tr>
</table>
<p>Choose a Guided Access passcode that differs from the admin PIN. How to set Single App Mode in Intune is described under
<a href="mdm-intune.html#single-app-mode">MDM with Intune</a>.</p>

<h2>The admin area at a glance</h2>
<table>
  <tr><th>Section</th><th>Used for</th></tr>
  <tr><td>{ui("Workflows")}</td><td>create and activate forms, scans, flows and attendance lists</td></tr>
  <tr><td>{ui("Connections")}</td><td>destinations for finished PDFs: SharePoint, network share, FTP/SFTP, email, webhook, local folder</td></tr>
  <tr><td>{ui("Synchronization")}</td><td>supply several iPads from a shared management folder</td></tr>
  <tr><td>{ui("Device status")}</td><td>overview of all iPads (appears once synchronization is set up)</td></tr>
  <tr><td>{ui("Queue")}</td><td>what is still being delivered and what has arrived</td></tr>
  <tr><td>{ui("Settings")}</td><td>kiosk, screensaver, language, font size, PIN, export and reset</td></tr>
  <tr><td>{ui("Help &amp; support")}</td><td>feedback, report a bug, suggest an idea</td></tr>
  <tr><td>{ui("License: …")}</td><td>current tier and company license</td></tr>
</table>
"""

PAGE = {
    "order": 10,
    "slug": {"de": "erste-schritte.html", "en": "getting-started.html"},
    "de": {"nav": "Erste Schritte", "title": "Erste Schritte mit FormsAutomator",
           "desc": "Admin-PIN festlegen, erstes Formular mit dem Einrichtungsassistenten anlegen, Kiosk-Modus starten und verlassen, iPad mit Geführtem Zugriff sichern.",
           "lead": '<p class="lead">In wenigen Minuten vom frisch installierten iPad zum ersten Formular im Kiosk.</p>',
           "body": DE},
    "en": {"nav": "Getting started", "title": "Getting started with FormsAutomator",
           "desc": "Set the admin PIN, create your first form with the setup guide, start and leave kiosk mode, lock the iPad with Guided Access.",
           "lead": '<p class="lead">From a freshly installed iPad to your first form in the kiosk in a few minutes.</p>',
           "body": EN},
}
