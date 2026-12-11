from common import ui

DE = f"""
<h2>Woran Sie ein PDF ohne Felder erkennen</h2>
<p>FormsAutomator füllt die Formularfelder aus, die im PDF stecken (AcroForm). Fehlen sie, meldet die App beim Import
{ui("Keine Felder erkannt")} bzw. {ui("Das PDF enthält keine ausfüllbaren Formularfelder")}. Ein solches PDF lässt sich im Kiosk
nur unterschreiben, nicht ausfüllen.</p>
<p>Typische Ursachen:</p>
<ul>
  <li>Das Formular ist eingescannt oder als Bild gespeichert.</li>
  <li>Das PDF wurde aus Word erzeugt („Speichern unter“ bzw. „Exportieren“ als PDF). Dabei entstehen keine ausfüllbaren Felder.</li>
  <li>Das PDF wurde mit der Vorschau-App auf dem Mac gespeichert. Dabei gehen vorhandene Felder oft verloren.</li>
</ul>
<p>Fragen Sie zuerst beim Herausgeber nach: Viele Formulare gibt es auch als ausfüllbares PDF.</p>

<h2>Weg 1: LibreOffice (kostenlos, ohne Upload)</h2>
<p>Geeignet, wenn Sie das Formular als Word-Datei haben oder neu aufbauen. LibreOffice ist kostenlos und läuft auf Windows, Mac und Linux.
Die Datei verlässt Ihren Rechner nicht.</p>
<ol class="steps">
  <li>Die Word-Datei in LibreOffice Writer öffnen (oder das Formular dort neu anlegen).</li>
  <li>Unter {ui("Ansicht")} › {ui("Symbolleisten")} die Leiste {ui("Formular-Steuerelemente")} einblenden und darin
      {ui("Entwurfsmodus ein/aus")} einschalten.</li>
  <li>An jeder Eingabestelle ein Steuerelement aufziehen: {ui("Textfeld")}, {ui("Markierfeld")} (Kontrollkästchen),
      {ui("Optionsfeld")} oder {ui("Listenfeld")}.</li>
  <li>Rechtsklick auf das Steuerelement › {ui("Steuerelement-Eigenschaften…")}: Auf der Registerkarte {ui("Allgemein")} geben Sie
      dem Feld einen <strong>Namen</strong> (siehe Tipps unten). Optionsfelder, die zusammengehören, bekommen denselben Namen.</li>
  <li>{ui("Datei")} › {ui("Exportieren als")} › {ui("Als PDF exportieren…")}, auf der Registerkarte {ui("Allgemein")} die Option
      {ui("PDF-Formular erzeugen")} anhaken und exportieren. Ohne diese Option enthält das PDF keine Felder.</li>
</ol>
<p>Planen Sie die Felder groß genug für die längste Eingabe. Ein fertiges PDF lässt sich in LibreOffice nur
eingeschränkt bearbeiten (Schriften und Layout können sich verschieben). Für vorhandene PDFs ist Weg 2 oder 3 besser.</p>

<h2>Weg 2: PDF24 (kostenlos, unter Windows auch ohne Upload)</h2>
<p>PDF24 setzt Felder auf ein vorhandenes PDF und speichert gleich die Einstellungen, die FormsAutomator übernimmt
(siehe Tipps unten). Kostenlos, ohne Anmeldung.</p>
<ol class="steps">
  <li>Werkzeug {ui("PDF ausfüllbar machen")} öffnen: online auf tools.pdf24.org oder unter Windows in der Toolbox des PDF24 Creator
      (arbeitet ohne Internet).</li>
  <li>Felder setzen: {ui("Textfeld")}, {ui("Kontrollkästchen")}, {ui("Optionsfeld")}, {ui("Dropdown")} und für die Unterschrift {ui("Signatur")}.</li>
  <li>Je Feld einen sprechenden {ui("Name")} vergeben, bei Bedarf {ui("Erforderlich")} oder {ui("Schreibgeschützt")} anhaken.</li>
  <li>Datumsfelder: unter {ui("Format")} {ui("Datum")} wählen, auf Wunsch {ui("Beim Öffnen mit dem heutigen Datum füllen")}.
      {ui("Format")} gibt es nur in der Online-Version.</li>
  <li>Speichern und das PDF in FormsAutomator importieren.</li>
</ol>
<p>Online löscht PDF24 die Dateien laut Anbieter spätestens eine Stunde nach der letzten Verwendung, die Server stehen in Deutschland.
Laden Sie auch dort nur die leere Vorlage hoch.</p>

<h2>Weg 3: Vorhandenes PDF online mit Feldern versehen</h2>
<p>Wenn Sie nur das PDF haben, setzen Sie die Felder mit einem Online-Editor direkt darauf, zum Beispiel:</p>
<ul>
  <li><strong>PDFgear</strong> (pdfgear.com): kostenlos, ohne Anmeldung und ohne Wasserzeichen. Textfelder, Kontrollkästchen,
      Optionsfelder und Auswahllisten setzen Sie von Hand.</li>
  <li><strong>Sejda</strong> (sejda.com): erkennt Felder auf Wunsch automatisch ({ui("Detect fields")}). Kostenlos mit Tageslimit;
      laut Anbieter werden Dateien nach zwei Stunden gelöscht.</li>
</ul>
<div class="box warn"><p>Online-Werkzeuge laden die Datei auf fremde Server. Laden Sie nur die <strong>leere Vorlage</strong> hoch,
nie ausgefüllte Formulare mit personenbezogenen Daten.</p></div>

<h2>Weg 4: Adobe Acrobat Pro</h2>
<p>Haben Sie Acrobat Pro (oder nutzen Sie die Testversion), erkennt {ui("Formular vorbereiten")} die Eingabestellen eines PDFs automatisch
und legt die Felder an. Danach prüfen Sie Namen und Größen und speichern. Bei vielen oder langen Formularen ist das der schnellste Weg.</p>
<p>Der kostenlose Acrobat Reader legt keine Felder an: {ui("Ausfüllen und unterschreiben")} schreibt Text auf das Blatt, es entstehen keine
Formularfelder.</p>

<h2>Tipps für Felder, die FormsAutomator gut nutzt</h2>
<ul>
  <li><strong>Feldtypen:</strong> Erkannt werden Textfelder, Kontrollkästchen, Optionsfelder und Auswahllisten.</li>
  <li><strong>Sprechende, eindeutige Namen</strong> wie <code>Nachname</code> oder <code>Kennzeichen</code> statt <code>Text1</code>.
      Die Namen sehen Sie in der App bei Pflichtfeldern und Feldtypen, und Sie können sie in Dateinamen, Ordnern und
      SharePoint-Spalten verwenden, z.&nbsp;B. <code>{{field:Kennzeichen}}</code>.</li>
  <li><strong>Unterschrift:</strong> Am besten ein Unterschriftsfeld ({ui("Signatur")} in PDF24, in Acrobat das Feld für digitale Unterschriften).
      Die App erkennt es, setzt die Unterschrift genau dorthin und blendet das Feld selbst im Kiosk und im fertigen PDF aus. Alternativ ein Textfeld
      namens <code>Unterschrift</code> oder <code>Signature</code>. Felder, die nach Datum oder Name klingen („Datum der Unterschrift“), schlägt die
      App bewusst nicht vor. Die Fläche zum Unterschreiben hat dieselbe Form wie das Feld (bis zum Format 4&nbsp;:&nbsp;1). Ein flaches, breites Feld
      ergibt also eine längliche Unterschrift, die das Feld gut ausfüllt.</li>
  <li><strong>Datum, Zahl, Auswahl:</strong> Ein normales Textfeld reicht. Den Typ (Datum mit Kalender, Zahl, Auswahlliste) stellen Sie
      in FormsAutomator unter {ui("Feldtypen")} ein. Haben Sie im PDF-Werkzeug ein Datums- oder Zahlformat am Feld eingestellt, übernimmt die App es beim Import (ab 1.1.3), und Sie müssen nichts einstellen.</li>
  <li><strong>Einstellungen im PDF (ab 1.1.3):</strong> FormsAutomator liest beim Import, was Sie am Feld einstellen: <em>Pflichtfeld</em>, <em>Schreibgeschützt</em>, ein <em>Datumsformat</em> oder
    Zahlformat und bei PDF24 <em>Mit heutigem Datum füllen</em>. Eine Auswahlliste bringt ihre Optionen mit. Eine Übersicht, was die App daraus macht, steht auf
    <a href="formulare.html#aus-dem-pdf-uebernommen">PDF-Formulare ausfüllen und unterschreiben</a>.</li>
  <li><strong>Kurzinfo:</strong> Tragen Sie bei Pflichtfeldern eine Kurzinfo (Tooltip) ein, etwa „Vorname des Besuchers“. Der Kiosk nennt sie, wenn ein Pflichtfeld fehlt. Ohne Kurzinfo bereitet die App den Feldnamen auf.</li>
  <li><strong>Neue Fassung:</strong> Behalten Sie die Feldnamen bei. Dann übernimmt {ui("PDF ersetzen …")} Pflichtfelder, Feldtypen und
      Unterschrift.</li>
</ul>

<h2>Prüfen</h2>
<p>Importieren Sie das neue PDF in FormsAutomator. Der Einrichtungsassistent zeigt {ui("… Felder erkannt")}; im Schritt-Editor stehen unter
{ui("Felder im PDF")} alle Felder mit Typ und Seite. Füllen Sie das Formular danach einmal im Kiosk aus und sehen Sie sich das Ergebnis an.</p>

<h2>Wir machen das für Sie</h2>
<p>Sie möchten sich nicht selbst darum kümmern? Schicken Sie uns Ihr leeres Formular als PDF oder Word-Datei. Wir legen die Felder an,
benennen sie sinnvoll, richten das Unterschriftsfeld ein und schicken Ihnen das ausfüllbare PDF zurück. Preis auf Anfrage:
<a href="mailto:nils@supplymarket.de">nils@supplymarket.de</a>.</p>
"""

EN = f"""
<h2>How to tell a PDF has no fields</h2>
<p>FormsAutomator fills in the form fields contained in the PDF (AcroForm). If there are none, the app reports
{ui("No fields detected")} or {ui("the PDF does not contain fillable form fields")} on import. Such a PDF can only be signed in the kiosk,
not filled in.</p>
<p>Typical causes:</p>
<ul>
  <li>The form was scanned or saved as an image.</li>
  <li>The PDF was created from Word (“Save As” or “Export” as PDF). This does not create fillable fields.</li>
  <li>The PDF was saved with the Preview app on a Mac, which often removes existing fields.</li>
</ul>
<p>Ask the publisher first: many forms are also available as fillable PDFs.</p>

<h2>Option 1: LibreOffice (free, no upload)</h2>
<p>Good if you have the form as a Word file or are building it from scratch. LibreOffice is free and runs on Windows, Mac and Linux.
The file never leaves your computer.</p>
<ol class="steps">
  <li>Open the Word file in LibreOffice Writer (or create the form there).</li>
  <li>Under {ui("View")} › {ui("Toolbars")}, show the {ui("Form Controls")} toolbar and turn on {ui("Design Mode On/Off")} in it.</li>
  <li>Draw a control at each input position: {ui("Text Box")}, {ui("Check Box")}, {ui("Option Button")} or {ui("List Box")}.</li>
  <li>Right-click the control › {ui("Control Properties…")}: on the {ui("General")} tab, give the field a <strong>name</strong>
      (see the tips below). Option buttons that belong together get the same name.</li>
  <li>{ui("File")} › {ui("Export As")} › {ui("Export as PDF…")}, tick {ui("Create PDF form")} on the {ui("General")} tab and export.
      Without this option the PDF contains no fields.</li>
</ol>
<p>Make each field large enough for the longest entry. LibreOffice can only edit an existing PDF to a limited
extent (fonts and layout may shift). For existing PDFs, option 2 or 3 works better.</p>

<h2>Option 2: PDF24 (free, on Windows also without upload)</h2>
<p>PDF24 places fields on an existing PDF and stores the settings that FormsAutomator adopts (see the tips below).
Free, no sign-up.</p>
<ol class="steps">
  <li>Open PDF24’s tool for making a PDF fillable: online at tools.pdf24.org or on Windows in the toolbox of PDF24 Creator
      (works without internet).</li>
  <li>Place text fields, check boxes, radio buttons, dropdowns and, for the signature, a signature field.</li>
  <li>Give each field a meaningful name; mark it as required or read-only where needed.</li>
  <li>Date fields: choose the date format and, if you like, have the field filled with today’s date when opened.
      The format setting is only available in the online version.</li>
  <li>Save and import the PDF into FormsAutomator.</li>
</ol>
<p>According to PDF24, online files are deleted at the latest one hour after last use, and the servers are in Germany.
Here too, only upload the blank template.</p>

<h2>Option 3: Add fields to an existing PDF online</h2>
<p>If you only have the PDF, place the fields directly on it with an online editor, for example:</p>
<ul>
  <li><strong>PDFgear</strong> (pdfgear.com): free, no sign-up and no watermark. You place text fields, check boxes,
      radio buttons and choice lists by hand.</li>
  <li><strong>Sejda</strong> (sejda.com): can detect fields automatically ({ui("Detect fields")}). Free with a daily limit;
      according to the provider, files are deleted after two hours.</li>
</ul>
<div class="box warn"><p>Online tools upload the file to third-party servers. Only upload the <strong>blank template</strong>,
never filled-in forms with personal data.</p></div>

<h2>Option 4: Adobe Acrobat Pro</h2>
<p>If you have Acrobat Pro (or use the trial), {ui("Prepare Form")} detects the input areas of a PDF automatically and creates the
fields. Then check names and sizes and save. For many or long forms this is the fastest way.</p>
<p>The free Acrobat Reader does not create fields: {ui("Fill & Sign")} writes text onto the page, it does not create form fields.</p>

<h2>Tips for fields that FormsAutomator uses well</h2>
<ul>
  <li><strong>Field types:</strong> text fields, check boxes, radio buttons and choice lists are recognized.</li>
  <li><strong>Meaningful, unique names</strong> such as <code>LastName</code> or <code>LicensePlate</code> instead of <code>Text1</code>.
      You see the names in the app for required fields and field types, and you can use them in file names, folders and
      SharePoint columns, e.g. <code>{{field:LicensePlate}}</code>.</li>
  <li><strong>Signature:</strong> ideally a signature field (in PDF24 or the digital signature field in Acrobat). The app recognizes it,
      places the signature exactly there and hides the field itself in the kiosk and in the finished PDF. Alternatively, a text field named
      <code>Signature</code> or <code>Unterschrift</code>. Fields that sound like a date or a name (“Signature date”) are deliberately not
      suggested. The signing area takes the shape of the field (up to 4&nbsp;:&nbsp;1), so a wide, flat field gives an elongated signature
      that fills it well.</li>
  <li><strong>Date, number, choice:</strong> a plain text field is enough. Set the type (date with calendar, number, choice list)
      in FormsAutomator under {ui("Field types")}. If you set a date or number format on the field in the PDF tool, the app takes it over on import (from 1.1.3) and you do not need to set anything.</li>
  <li><strong>Settings in the PDF (from 1.1.3):</strong> on import, FormsAutomator reads what you set on the field: <em>Required</em>, <em>Read-only</em>, a <em>date format</em> or
    number format and, in PDF24, <em>Fill with today’s date</em>. A choice list brings its options along. An overview of what the app does with them is on
    <a href="forms.html#adopted-from-pdf">Fill in and sign PDF forms</a>.</li>
  <li><strong>Tooltip:</strong> enter a tooltip for required fields, for example “Visitor’s first name”. The kiosk names it when a required field is missing. Without a tooltip, the app tidies up the field name.</li>
  <li><strong>New version:</strong> keep the field names. Then {ui("Replace PDF…")} keeps required fields, field types and signature.</li>
</ul>

<h2>Check</h2>
<p>Import the new PDF into FormsAutomator. The setup guide shows {ui("… fields detected")}; in the step editor,
{ui("Fields in the PDF")} lists every field with its type and page. Then fill in the form once in the kiosk and look at the result.</p>

<h2>We can do it for you</h2>
<p>Rather not do it yourself? Send us your blank form as a PDF or Word file. We create the fields, name them sensibly, set up the
signature field and send you the fillable PDF. Price on request:
<a href="mailto:nils@supplymarket.de">nils@supplymarket.de</a>.</p>
"""

PAGE = {
    "order": 25,
    "slug": {"de": "pdf-ausfuellbar.html", "en": "fillable-pdf.html"},
    "de": {"nav": "PDF ausfüllbar machen", "title": "PDF ausfüllbar machen",
           "lead": '<p class="lead">Hat Ihr PDF keine Formularfelder, kann FormsAutomator es nur unterschreiben lassen. So machen Sie daraus '
                   "ein ausfüllbares Formular: mit kostenlosen Werkzeugen oder mit unserer Hilfe.</p>",
           "desc": "Aus einem PDF ohne Formularfelder ein ausfüllbares Formular machen: LibreOffice, Online-Editoren, Adobe Acrobat, Tipps für Feldnamen und Einrichtungsservice.",
           "body": DE},
    "en": {"nav": "Make a PDF fillable", "title": "Make a PDF fillable",
           "lead": '<p class="lead">If your PDF has no form fields, FormsAutomator can only have it signed. Here is how to turn it into a '
                   "fillable form: with free tools or with our help.</p>",
           "desc": "Turn a PDF without form fields into a fillable form: LibreOffice, online editors, Adobe Acrobat, tips for field names and a setup service.",
           "body": EN},
}
