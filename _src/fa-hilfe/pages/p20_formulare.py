from common import fig, ui

DE = f"""
<h2>Welche PDFs funktionieren</h2>
<ul>
  <li><strong>Ausfüllbare PDFs (AcroForm)</strong>, etwa aus Adobe Acrobat oder LibreOffice. Testen Sie aufwendig gestaltete Formulare früh einmal im Kiosk.</li>
  <li>Ein PDF <strong>ohne Formularfelder</strong> lässt sich importieren, kann dann aber nur unterschrieben, nicht ausgefüllt werden.
      Wie Sie Felder ergänzen, steht unter <a href="pdf-ausfuellbar.html">PDF ausfüllbar machen</a>.</li>
  <li>Abgelehnt werden passwortgeschützte PDFs und PDFs ohne Seiten.</li>
  <li>PDFs, die mit der Vorschau-App auf dem Mac gespeichert wurden, verlieren dabei oft ihre Formularfelder. Nehmen Sie das Original.</li>
</ul>
<p>Erkannt werden Textfelder, Kontrollkästchen, Optionsfelder und Auswahllisten. Heißt ein Feld z.&nbsp;B. „Unterschrift“ oder
„Signature“, schlägt die App es automatisch als Unterschriftsfeld vor.</p>

<h2>Ein Formular anlegen</h2>
<p>Am schnellsten geht es mit dem <a href="erste-schritte.html#der-einrichtungsassistent">Einrichtungsassistenten</a>. Ohne Assistent:</p>
<ol class="steps">
  <li>{ui("Workflows")} › <kbd>+</kbd> › {ui("PDF-Formular importieren")} und das PDF wählen. Es entsteht ein Workflow mit einem Schritt,
      benannt nach der Datei, zunächst inaktiv.</li>
  <li>Die Leinwand führt Sie mit {ui("Schritt 1 von 2: Wohin soll das fertige PDF?")}: {ui("Lokalen Ordner verwenden")} oder
      {ui("Andere Verbindung …")}.</li>
  <li>{ui("Schritt 2 von 2: Aktivieren")} › {ui("Jetzt aktivieren")}. Ohne Ziel lässt sich ein Workflow nicht aktivieren.</li>
</ol>
{fig("de", "formulare-canvas", "Leinwand eines Formular-Workflows", "Die Leinwand: links der Laufstart, in der Mitte die Schritte, darunter die Ziele, rechts das Hochladen.", kind="crop")}

<h2>Die Leinwand</h2>
<p>Ein Workflow ist eine Kette aus Schritten. Jeder Schritt ist ein PDF-Formular oder ein Scan. Unter jedem Schritt hängen seine Ziele.</p>
<ul>
  <li><strong>Laufstart</strong>: Eingaben, die vor dem Ausfüllen abgefragt werden (siehe unten).</li>
  <li><strong>Schritt einfügen</strong>: das <kbd>+</kbd> auf der Verbindungslinie, dann {ui("Scan-Schritt")} oder {ui("PDF-Formular-Schritt")}.
      Über das <kbd>⋯</kbd>-Menü eines Schritts verschieben oder entfernen Sie ihn.</li>
  <li><strong>Ziele</strong>: {ui("+ Ziel")} unter einem Schritt. Ein Schritt kann an mehrere Ziele gehen, z.&nbsp;B. SharePoint und E-Mail.</li>
  <li><strong>Exporte</strong>: {ui("Export hinzufügen")} ergänzt ein {ui("Kombi-PDF")} (alle Schritte in einer Datei) oder einen
      Eintrag in eine {ui("SharePoint-Liste")}.</li>
  <li><strong>Workflow-Einstellungen</strong>: das Regler-Symbol oben rechts. Dort stehen Name, Kiosk-Überschrift, Hinweistexte und der Datenschutzhinweis.</li>
</ul>
<p>Hat ein Workflow mehrere Schritte, zeigt der Kiosk eine Checkliste mit {ui("Ausfüllen")} bzw. {ui("Scannen")} je Schritt und am Ende
{ui("Abschließen")}. Schritte lassen sich als optional markieren.</p>

<h2>Felder, Pflichtfelder und Feldtypen</h2>
<p>Tippen Sie auf der Leinwand auf einen PDF-Schritt. Im Schritt-Editor legen Sie fest:</p>
<ul>
  <li>{ui("Pflichtfelder")}: ein Schalter je Feld. Fehlt eines, zeigt der Kiosk z.&nbsp;B. {ui("1 Pflichtfeld fehlt noch")} und springt beim Tippen dorthin.</li>
  <li>{ui("Feldtypen")}: Textfelder können Datum (mit Kalender), Zahl oder Auswahlliste sein. Der Kiosk zeigt dann die passende Eingabe statt der Tastatur.</li>
  <li>{ui("Foto-Anhänge")}: Besucher fügen bis zu 10 Fotos hinzu; sie werden als zusätzliche Seiten an das PDF gehängt.</li>
  <li>{ui("PDF ersetzen …")}: neue Fassung des Formulars hochladen. Pflichtfelder, Feldtypen und Unterschriften bleiben erhalten, solange die Feldnamen gleich bleiben.</li>
</ul>

<h2>Unterschriften</h2>
<ul>
  <li>{ui("Unterschrift erforderlich")} einschalten und unter {ui("Unterschriftsfeld")} mit {ui("Im Formular antippen …")} das Feld wählen,
      in dem die Unterschrift erscheinen soll. Am besten legen Sie dafür im PDF ein (schreibgeschütztes) Textfeld als Platzhalter an.</li>
  <li><strong>Mehrere Unterschriften</strong> (z.&nbsp;B. Übergeber und Übernehmer): {ui("Bereiche im PDF antippen …")}. Jeder Bereich bekommt
      eine Rolle und kann Pflicht oder freiwillig sein. Bereiche verschieben Sie per Ziehen, die Größe ändern Sie an der Ecke unten rechts.</li>
  <li>Unterschrieben wird mit Finger oder Apple Pencil. Die Unterschrift wird fest ins PDF eingebettet.</li>
</ul>
{fig("de", "formulare-kiosk", "Ausgefülltes Formular im Kiosk mit Unterschriften", "Im Kiosk: Felder ausfüllen, im Dokument unterschreiben, senden.")}

<h2>Eingaben beim Start und Dateinamen</h2>
<p>Tippen Sie auf {ui("Laufstart")}, um {ui("Eingaben bei Laufstart")} festzulegen, z.&nbsp;B. ein Kennzeichen oder eine Auftragsnummer.
Diese Felder werden vor dem Formular abgefragt ({ui("Bevor Sie beginnen")}). Eine {ui("Format-Maske")} prüft die Eingabe, etwa auf ein
Nummernformat. Die Werte stehen danach als Variable <code>{{var:Name}}</code> zur Verfügung.</p>
<p>Je Ziel legen Sie {ui("Unterordner")} und {ui("Dateiname")} fest. Voreingestellt ist
<code>{{workflowName}}_{{stepName}}_{{yyyy-MM-dd_HHmmss}}.pdf</code>. Verwenden Sie immer ein Zeit-Token oder eine Variable, sonst ersetzt jedes
neue Dokument das vorherige; die App warnt in diesem Fall. Variablen eignen sich gut für Ordner, z.&nbsp;B.
<code>Fahrzeuge/{{var:Kennzeichen}}</code>.</p>

<h2>Datenschutzhinweis</h2>
<p>Unter {ui("Workflow-Einstellungen")} › {ui("Datenschutzhinweis")} schalten Sie {ui("Datenschutzhinweis anzeigen")} ein.
{ui("Vorlage einfügen")} liefert einen Text nach Art.&nbsp;13 DSGVO mit Platzhaltern für Verantwortlichen, Zweck, Rechtsgrundlage,
Empfänger, Speicherdauer und Rechte. Passen Sie ihn an Ihr Unternehmen an; die Vorlage ist keine Rechtsberatung.</p>
<p>Der Hinweis erscheint zu Beginn jedes neuen Vorgangs mit {ui("Weiter")} und {ui("Abbrechen")}, ohne Einwilligungs-Häkchen.
In der Anwesenheitsliste erscheint er bei jedem Ankommen.</p>
{fig("de", "formulare-datenschutz", "Datenschutzhinweis im Kiosk", "Der Datenschutzhinweis vor dem Start eines Vorgangs.")}

<h2>Testen</h2>
<p>Für reine Formular-Workflows gibt es keinen eigenen Testlauf. Aktivieren Sie den Workflow, füllen Sie ihn einmal im Kiosk aus und
prüfen Sie das Ergebnis im Ziel, beim lokalen Ordner in der Dateien-App. Scan-Schritte und Abläufe haben eigene Testfunktionen
(siehe <a href="scannen.html#testen">Scannen</a> und <a href="ablaeufe.html#testlauf">Abläufe</a>).</p>

<h2>Entwürfe</h2>
<p>Bei Workflows mit genau einem Formular-Schritt können Sie {ui("Entwürfe erlauben")}. Dann gibt es im Kiosk
{ui("Als Entwurf speichern")}. Das ist für persönlich genutzte iPads gedacht; an Besucher-Kiosks lassen Sie es aus.</p>
"""

EN = f"""
<h2>Which PDFs work</h2>
<ul>
  <li><strong>Fillable PDFs (AcroForm)</strong>, for example from Adobe Acrobat or LibreOffice. Test elaborately designed forms in the kiosk early on.</li>
  <li>A PDF <strong>without form fields</strong> can be imported, but it can only be signed, not filled in.
      See <a href="fillable-pdf.html">Make a PDF fillable</a> for how to add fields.</li>
  <li>Password-protected PDFs and PDFs without pages are rejected.</li>
  <li>PDFs saved with the Preview app on a Mac often lose their form fields. Use the original.</li>
</ul>
<p>Text fields, checkboxes, radio buttons and choice lists are recognized. If a field is named e.g. “Signature” or “Unterschrift”,
the app suggests it as the signature field automatically.</p>

<h2>Create a form</h2>
<p>The fastest way is the <a href="getting-started.html#the-setup-guide">setup guide</a>. Without the guide:</p>
<ol class="steps">
  <li>{ui("Workflows")} › <kbd>+</kbd> › {ui("Import PDF form")} and choose the PDF. This creates a workflow with one step,
      named after the file, initially inactive.</li>
  <li>The canvas guides you with {ui("Step 1 of 2: Where should the finished PDF go?")}: {ui("Use local folder")} or
      {ui("Other connection …")}.</li>
  <li>{ui("Step 2 of 2: Activate")} › {ui("Activate now")}. A workflow cannot be activated without a destination.</li>
</ol>
{fig("en", "formulare-canvas", "Canvas of a form workflow", "The canvas: run start on the left, steps in the middle with their destinations below, upload on the right.", kind="crop")}

<h2>The canvas</h2>
<p>A workflow is a chain of steps. Each step is a PDF form or a scan. Each step's destinations hang below it.</p>
<ul>
  <li><strong>Run start</strong>: inputs asked for before filling in (see below).</li>
  <li><strong>Insert step</strong>: the <kbd>+</kbd> on the connecting line, then {ui("Scan step")} or {ui("PDF form step")}.
      Use a step's <kbd>⋯</kbd> menu to move or remove it.</li>
  <li><strong>Destinations</strong>: {ui("+ Destination")} below a step. A step can go to several destinations, e.g. SharePoint and email.</li>
  <li><strong>Exports</strong>: {ui("Add export")} adds a {ui("Combined PDF")} (all steps in one file) or an entry in a
      {ui("SharePoint list")}.</li>
  <li><strong>Workflow settings</strong>: the slider icon at the top right. Name, kiosk headline, guidance texts and the privacy notice live there.</li>
</ul>
<p>If a workflow has several steps, the kiosk shows a checklist with {ui("Fill in")} or {ui("Scan")} per step and
{ui("Complete")} at the end. Steps can be marked optional.</p>

<h2>Fields, required fields and field types</h2>
<p>Tap a PDF step on the canvas. In the step editor you set:</p>
<ul>
  <li>{ui("Required fields")}: one switch per field. If one is missing, the kiosk shows e.g. {ui("1 required field is still missing")} and jumps there when tapped.</li>
  <li>{ui("Field types")}: text fields can be a date (with calendar), a number or a choice list. The kiosk then shows the matching input instead of the keyboard.</li>
  <li>{ui("Photo attachments")}: visitors add up to 10 photos; they are appended to the PDF as extra pages.</li>
  <li>{ui("Replace PDF…")}: upload a new version of the form. Required fields, field types and signatures are kept as long as the field names stay the same.</li>
</ul>

<h2>Signatures</h2>
<ul>
  <li>Turn on {ui("Signature required")} and under {ui("Signature field")} use {ui("Tap in the form …")} to choose the field where the
      signature should appear. Ideally, create a (read-only) text field in the PDF as a placeholder.</li>
  <li><strong>Several signatures</strong> (e.g. transferor and recipient): {ui("Tap areas in the PDF …")}. Each area gets a role and
      can be required or optional. Drag areas to move them; resize them at the bottom right corner.</li>
  <li>People sign with a finger or Apple Pencil. The signature is embedded permanently in the PDF.</li>
</ul>
{fig("en", "formulare-kiosk", "Filled-in form in the kiosk with signatures", "In the kiosk: fill in fields, sign in the document, send.")}

<h2>Inputs at start and file names</h2>
<p>Tap {ui("Run start")} to define {ui("Inputs at run start")}, e.g. a licence plate or an order number. These fields are asked
before the form ({ui("Before you start")}). A {ui("Format mask")} validates the entry, for example against a number format.
The values are then available as the variable <code>{{var:Name}}</code>.</p>
<p>Per destination you set {ui("Subfolder")} and {ui("File name")}. The default is
<code>{{workflowName}}_{{stepName}}_{{yyyy-MM-dd_HHmmss}}.pdf</code>. Always use a time token or a variable, otherwise each new document
replaces the previous one; the app warns you in that case. Variables work well for folders, e.g.
<code>Vehicles/{{var:LicensePlate}}</code>.</p>

<h2>Privacy notice</h2>
<p>Under {ui("Workflow settings")} › {ui("Privacy notice")} turn on {ui("Show privacy notice")}.
{ui("Insert template")} provides a text in line with Art.&nbsp;13 GDPR with placeholders for controller, purpose, legal basis,
recipients, storage period and rights. Adapt it to your company; the template is not legal advice.</p>
<p>The notice appears at the start of every new process with {ui("Next")} and {ui("Cancel")}, without a consent checkbox.
In an attendance list it appears at every check-in.</p>
{fig("en", "formulare-datenschutz", "Privacy notice in the kiosk", "The privacy notice before a process starts.")}

<h2>Testing</h2>
<p>Plain form workflows have no separate test run. Activate the workflow, fill it in once in the kiosk and check the result at the
destination; for the local folder, in the Files app. Scan steps and flows have their own test functions
(see <a href="scanning.html#testing">Scanning</a> and <a href="flows.html#test-run">Flows</a>).</p>

<h2>Drafts</h2>
<p>For workflows with exactly one form step you can turn on {ui("Allow drafts")}. The kiosk then offers
{ui("Save as draft")}. This is meant for personally used iPads; leave it off on visitor kiosks.</p>
"""

PAGE = {
    "order": 20,
    "slug": {"de": "formulare.html", "en": "forms.html"},
    "de": {"nav": "Formulare", "title": "PDF-Formulare ausfüllen und unterschreiben",
           "desc": "Welche PDFs funktionieren, wie Sie ein Formular anlegen, Pflichtfelder, Feldtypen, Unterschriften, Dateinamen und den Datenschutzhinweis einrichten.",
           "body": DE},
    "en": {"nav": "Forms", "title": "Fill in and sign PDF forms",
           "desc": "Which PDFs work, how to create a form, required fields, field types, signatures, file names and the privacy notice.",
           "body": EN},
}
