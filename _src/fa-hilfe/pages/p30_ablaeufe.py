from common import fig, ui

DE = f"""
<h2>Was ein Ablauf ist</h2>
<p>Ein Ablauf führt durch mehrere Bildschirme nacheinander: Fragen, Eingaben, Hinweise, Fotos, Scans und Unterschriften. Je nach
Antwort geht es auf einem eigenen Weg weiter, etwa „Neue Schäden?“ Ja → Fotos aufnehmen, Nein → weiter. Danach laufen die Wege
wieder zusammen. Am Ende entstehen Dokumente, die an Ihre Ziele gehen.</p>
<p>Abläufe gehören zur Stufe Pro (in der Startphase hat jeder Max, siehe <a href="lizenz.html">Lizenz</a>).</p>
{fig("de", "ablauf-kiosk", "Ablauf im Kiosk: Auswahl Neue Schäden", "Ein Bildschirm im Kiosk: eine Auswahl, deren Antwort den weiteren Weg bestimmt.")}

<h2>Einen Ablauf anlegen</h2>
<ol class="steps">
  <li>{ui("Workflows")} › <kbd>+</kbd> › {ui("Ablauf (mit Bedingungen)")} legt einen leeren, inaktiven Ablauf an und öffnet den Editor.</li>
  <li>Oder {ui("Ablauf aus Vorlage …")}: fertige Vorlagen wie {ui("Besucheranmeldung (mehrsprachig)")}, {ui("Unterweisung mit Quiz")}
      oder {ui("Schadens- und Unfallmeldung")}. Tragen Sie danach an den Bausteinen {ui("Senden")} Ihre Ziele ein und passen Sie die Texte an.</li>
  <li>Mit {ui("Baustein hinzufügen")} ergänzen Sie Bausteine aus den Gruppen {ui("Bildschirme")}, {ui("Logik")} und {ui("Dokumente und Senden")}.</li>
  <li>{ui("Testlauf")} ausprobieren (siehe unten) und den Ablauf aktivieren.</li>
</ol>
{fig("de", "ablauf-editor", "Ablauf-Editor im Kompaktmodus", "Der Ablauf-Editor (Ansicht kompakt): von oben nach unten so, wie der Kiosk die Bildschirme zeigt.")}

<h2>Die wichtigsten Bausteine</h2>
<table>
  <tr><th>Baustein</th><th>Wofür</th></tr>
  <tr><td>{ui("Auswahl")}</td><td>Frage mit Antworten, auch Mehrfachauswahl. Mit {ui("Eigener Weg je Antwort")} verzweigt der Ablauf.</td></tr>
  <tr><td>{ui("Eingabe")}</td><td>Text, Zahl, Datum oder Auswahl, auf Wunsch mit Format-Maske</td></tr>
  <tr><td>Info</td><td>Hinweis, Warnung oder Notfall, auf Wunsch mit Bestätigung oder Übergabe an eine andere Person</td></tr>
  <tr><td>{ui("Wenn/Sonst")}</td><td>Fälle nach Bedingungen auf erfasste Werte, z.&nbsp;B. „ist gleich“, „enthält“, „größer als“</td></tr>
  <tr><td>{ui("Wiederholen")}</td><td>„Weitere hinzufügen?“, für jedes Element oder n-mal; die Ergebnisse werden zur Tabelle</td></tr>
  <tr><td>{ui("Berechnen")}</td><td>Rechnen, Summen, Datum plus Tage, Werktage, Alter, Text zusammensetzen</td></tr>
  <tr><td>{ui("Fotos")}, {ui("Dokument scannen")}, {ui("Code scannen")}</td><td>Kamera: Fotos, Papierdokumente mit Prüfung, Barcodes/QR-Codes</td></tr>
  <tr><td>{ui("Unterschrift")}</td><td>Unterschriftsseite mit Erklärung, Rolle und Uhrzeit</td></tr>
  <tr><td>{ui("PDF-Formular")}, {ui("Vorlage befüllen")}</td><td>ein PDF im Kiosk ausfüllen lassen oder ein PDF im Hintergrund mit den erfassten Werten füllen</td></tr>
  <tr><td>{ui("Haltepunkt")}</td><td>Vorgang speichern; eine andere Person setzt ihn später fort</td></tr>
  <tr><td>{ui("Senden")}</td><td>Dokumente an Ihre Ziele schicken, Tabellen auch als CSV</td></tr>
  <tr><td>{ui("Ende")}</td><td>Abschluss mit Text, oder Abbruch ohne zu senden</td></tr>
</table>
<p>Wege können bis zu drei Ebenen tief ineinander liegen. Über das Menü {ui("Ansicht")} klappen Sie Wege ein und aus, stellen sie
nebeneinander oder untereinander und schalten auf {ui("Kompakt")}.</p>

<h2>PDF-Vorlagen mit erfassten Werten füllen</h2>
<p>Der Baustein {ui("Vorlage befüllen")} füllt ein ausfüllbares PDF ohne eigenen Bildschirm. Heißen Variablen und PDF-Felder gleich,
geht das automatisch; andere Felder ordnen Sie mit <code>{{var:Name}}</code> zu. Unterschriften aus einem Unterschrift-Baustein
können als Bild in ein Feld, Tabellenzeilen füllen nummerierte Felder wie <code>Menge_2</code>.</p>

<h2 id="testlauf">Testlauf</h2>
<p>{ui("Testlauf")} (Play-Symbol oben rechts) spielt den Ablauf durch wie im Kiosk, sendet aber nichts und speichert keinen Vorgang.
Am Ende zeigt die App, was {ui("Würde gesendet")} werden, mit Ziel und Dateiname, die {ui("Entstandene Dokumente")} als Vorschau und
die {ui("Erfasste Werte")}. Danach markiert der Editor die durchlaufenen Bausteine.</p>
{fig("de", "ablauf-testlauf", "Ergebnis eines Testlaufs", "Nach dem Testlauf: was gesendet würde, welche Dokumente entstanden sind und welche Werte erfasst wurden.")}

<h2>Mehrsprachige Abläufe</h2>
<p>Mit einem Sprachauswahl-Baustein wählen Besucher ihre Sprache. Für jede Sprache hinterlegen Sie die Texte über das Globus-Symbol am
jeweiligen Text. Arabisch, Hebräisch, Persisch und Urdu werden von rechts nach links dargestellt.</p>

<h2>Gut zu wissen</h2>
<ul>
  <li>Ein laufender Vorgang behält die Fassung des Ablaufs, mit der er begonnen hat. Änderungen im Editor betreffen nur neue Vorgänge.</li>
  <li>Ohne {ui("Senden")}-Baustein mit Ziel lässt sich ein Ablauf nicht aktivieren.</li>
  <li>Einen Vorgang an einem Haltepunkt auf einem <em>anderen</em> iPad fortzusetzen, braucht eine eingerichtete Synchronisation und die Stufe Max.</li>
</ul>
"""

EN = f"""
<h2>What a flow is</h2>
<p>A flow guides people through several screens in sequence: questions, inputs, notices, photos, scans and signatures. Depending on the
answer it continues on its own path, e.g. “Any new damage?” Yes → take photos, No → continue. The paths then merge again. At the end
documents are created and sent to your destinations.</p>
<p>Flows are part of the Pro tier (during the launch phase everyone has Max, see <a href="license.html">License</a>).</p>
{fig("en", "ablauf-kiosk", "Flow in the kiosk: Any new damage selection", "A screen in the kiosk: a selection whose answer decides the next path.")}

<h2>Create a flow</h2>
<ol class="steps">
  <li>{ui("Workflows")} › <kbd>+</kbd> › {ui("Flow (with conditions)")} creates an empty, inactive flow and opens the editor.</li>
  <li>Or {ui("Flow from template …")}: ready-made templates such as {ui("Visitor registration (multilingual)")},
      {ui("Safety instruction with quiz")} or {ui("Damage and accident report")}. Afterwards, add your destinations to the
      {ui("Send")} blocks and adapt the texts.</li>
  <li>With {ui("Add building block")} you add blocks from the groups {ui("Screens")}, {ui("Logic")} and {ui("Documents and sending")}.</li>
  <li>Try a {ui("Test run")} (see below) and activate the flow.</li>
</ol>
{fig("en", "ablauf-editor", "Flow editor in compact mode", "The flow editor (compact view): top to bottom, the way the kiosk shows the screens.")}

<h2>The most important building blocks</h2>
<table>
  <tr><th>Block</th><th>Used for</th></tr>
  <tr><td>{ui("Selection")}</td><td>question with answers, also multiple choice. With {ui("Separate path per answer")} the flow branches.</td></tr>
  <tr><td>{ui("Input")}</td><td>text, number, date or choice, optionally with a format mask</td></tr>
  <tr><td>Info</td><td>notice, warning or emergency, optionally with confirmation or hand-over to another person</td></tr>
  <tr><td>{ui("If/Else")}</td><td>cases based on conditions on captured values, e.g. “equals”, “contains”, “greater than”</td></tr>
  <tr><td>{ui("Repeat")}</td><td>“Add more?”, for each item or n times; the results become a table</td></tr>
  <tr><td>{ui("Calculate")}</td><td>arithmetic, sums, date plus days, working days, age, compose text</td></tr>
  <tr><td>{ui("Photos")}, {ui("Scan document")}, {ui("Scan code")}</td><td>camera: photos, paper documents with checks, barcodes/QR codes</td></tr>
  <tr><td>{ui("Signature")}</td><td>signature page with statement, role and time</td></tr>
  <tr><td>{ui("PDF form")}, {ui("Fill template")}</td><td>have a PDF filled in at the kiosk, or fill a PDF in the background with the captured values</td></tr>
  <tr><td>{ui("Pause point")}</td><td>save the process; another person continues it later</td></tr>
  <tr><td>{ui("Send")}</td><td>send documents to your destinations, tables also as CSV</td></tr>
  <tr><td>{ui("End")}</td><td>finish with a text, or cancel without sending</td></tr>
</table>
<p>Paths can be nested up to three levels deep. Use the {ui("View")} menu to collapse and expand paths, show them side by side or
stacked, and switch to {ui("Compact")}.</p>

<h2>Fill PDF templates with captured values</h2>
<p>The {ui("Fill template")} block fills a fillable PDF without a screen of its own. If variables and PDF fields have the same names,
this happens automatically; map other fields with <code>{{var:Name}}</code>. Signatures from a signature block can go into a field as an
image, and table rows fill numbered fields such as <code>Quantity_2</code>.</p>

<h2 id="test-run">Test run</h2>
<p>{ui("Test run")} (play icon at the top right) plays the flow as in the kiosk, but sends nothing and saves no process.
At the end the app shows what {ui("Would be sent")}, with destination and file name, the {ui("Documents created")} as a preview and the
{ui("Captured values")}. Afterwards the editor marks the blocks that were passed.</p>
{fig("en", "ablauf-testlauf", "Result of a test run", "After the test run: what would be sent, which documents were created and which values were captured.")}

<h2>Multilingual flows</h2>
<p>With a language selection block, visitors choose their language. For each language, you enter the texts via the globe icon on each
text. Arabic, Hebrew, Persian and Urdu are displayed right to left.</p>

<h2>Good to know</h2>
<ul>
  <li>A running process keeps the version of the flow it started with. Changes in the editor only affect new processes.</li>
  <li>A flow cannot be activated without a {ui("Send")} block with a destination.</li>
  <li>Continuing a process from a pause point on a <em>different</em> iPad requires synchronization and the Max tier.</li>
</ul>
"""

PAGE = {
    "order": 30,
    "slug": {"de": "ablaeufe.html", "en": "flows.html"},
    "de": {"nav": "Abläufe", "title": "Abläufe mit mehreren Bildschirmen",
           "desc": "Abläufe mit Fragen, Wegen nach Antwort, Fotos, Scans und Unterschriften im grafischen Editor bauen, mit Vorlagen starten und per Testlauf prüfen.",
           "body": DE},
    "en": {"nav": "Flows", "title": "Flows with multiple screens",
           "desc": "Build flows with questions, paths by answer, photos, scans and signatures in the visual editor, start from templates and check them with a test run.",
           "body": EN},
}
