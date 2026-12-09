from common import fig, ui

DE = f"""
<h2>Was der Scan kann</h2>
<p>Ein Scan-Schritt fotografiert Papierdokumente wie Lieferscheine, Rechnungen oder Ausweiskopien mit der Kamera des iPads. Die App
erkennt die Ränder, richtet die Seite gerade aus, liest den Text und prüft, ob es das richtige Dokument ist. Werte wie eine
Lieferscheinnummer landen automatisch in Variablen, die Sie im Dateinamen oder in Vorlagen verwenden.</p>
<p>Texterkennung und Prüfung laufen vollständig auf dem iPad (Apple Vision). Kein Bild und kein Text geht dafür an einen fremden Dienst.
Scan-Schritte gehören zur Stufe Pro.</p>

<h2>Einen Scan-Schritt anlegen</h2>
<ol class="steps">
  <li>Öffnen Sie den Workflow und tippen Sie auf das <kbd>+</kbd> auf der Verbindungslinie, dann {ui("Scan-Schritt")}.</li>
  <li>Tippen Sie auf den neuen Schritt. Geben Sie {ui("Schrittname")} und {ui("Anleitung")} ein, z.&nbsp;B. „Legen Sie den Lieferschein flach auf den Tisch“.</li>
  <li>Legen Sie fest, ob der Schritt {ui("Erforderlich")} ist und wie viele Seiten erlaubt sind (Mindest- und Höchstanzahl).</li>
  <li>{ui("Seiten automatisch drehen")} ist eingeschaltet: Quer oder kopfüber gescannte Seiten werden vor der Texterkennung gerade gestellt.</li>
</ol>
{fig("de", "scan-canvas", "Workflow Wareneingang mit zwei Scan-Schritten", "Ein Workflow mit zwei Scan-Schritten: Lieferschein (mit Texterkennung) und optionale Schadensmeldung.", kind="crop")}

<h2>Referenzscan und OCR-Zonen</h2>
<p>Damit die App weiß, wo was steht, scannen Sie einmal ein Beispiel des Dokuments und zeichnen darauf Zonen.</p>
<ol class="steps">
  <li>Im Scan-Schritt unter {ui("OCR-Zonen")} auf {ui("Referenzscan aufnehmen")} tippen und ein Beispiel scannen.</li>
  <li>{ui("OCR-Zonen bearbeiten")} öffnet den Zonen-Editor. Wählen Sie oben den Zeichenmodus:
      <ul>
        <li>{ui("Wert-Zone")}: liest den Text in diesem Bereich in eine Variable, z.&nbsp;B. <code>Lieferscheinnummer</code>.</li>
        <li>{ui("Prüf-Zone")}: verlangt, dass in diesem Bereich ein bestimmter Text steht, z.&nbsp;B. „LIEFERSCHEIN“.</li>
      </ul></li>
  <li>Ziehen Sie mit dem Finger ein Rechteck über die Stelle. Im Inspektor rechts vergeben Sie den {ui("Variablenname")},
      optional eine {ui("Formatmaske")} und ob der Wert Pflicht ist.</li>
  <li>Mit {ui("OCR testen")} sehen Sie sofort, was die App auf dem Beispiel erkennt.</li>
</ol>
{fig("de", "scan-zonen", "Zonen-Editor mit Wert-Zone und Prüf-Zone auf einem Lieferschein", "Zonen-Editor: grün die Prüf-Zone „LIEFERSCHEIN“, orange die Wert-Zone für die Lieferscheinnummer.")}
<div class="box"><b>Zonen nur auf Seite 1.</b> Zonen und Prüfbereiche gelten für die erste Seite des Referenzscans. Stehen wichtige
Angaben auf späteren Seiten, nehmen Sie einen zweiten Scan-Schritt oder eine Prüfung ohne festen Bereich.</div>

<h2>Formatmasken</h2>
<p>Eine Maske beschreibt, wie ein Wert aussehen muss. So erkennt die App Lesefehler und korrigiert typische Verwechslungen
(etwa O statt 0) selbst.</p>
<table>
  <tr><th>Zeichen</th><th>Bedeutung</th></tr>
  <tr><td><code>#</code></td><td>eine Ziffer</td></tr>
  <tr><td><code>A</code></td><td>ein Großbuchstabe</td></tr>
  <tr><td><code>a</code></td><td>ein beliebiger Buchstabe</td></tr>
  <tr><td><code>?</code></td><td>ein beliebiges Zeichen außer Leerzeichen</td></tr>
  <tr><td><code>*</code></td><td>beliebig viele Zeichen (auch keine)</td></tr>
  <tr><td><code>\\</code></td><td>macht das folgende Sonderzeichen zu einem normalen Zeichen</td></tr>
</table>
<p>Beispiele: <code>####</code> für eine vierstellige Nummer, <code>PO-####</code> für Bestellnummern, <code>INV-####/##</code> für
Rechnungsnummern. Alle anderen Zeichen müssen genau so im Dokument stehen (Groß-/Kleinschreibung egal).</p>

<h2>Falsche Dokumente abweisen</h2>
<p>Unter {ui("Dokumenten-Verifikation")} legen Sie fest, woran die App das richtige Dokument erkennt. Jede Prüfung hat eine
Beschreibung (wird bei Fehlschlag angezeigt) und einen Text oder eine Maske, die im Dokument stehen muss. Mit einer Prüf-Zone muss
der Text in diesem Bereich stehen, sonst irgendwo im Dokument.</p>
<p>Der Scan wird nur angenommen, wenn <b>alle</b> Prüfungen zutreffen. Sonst meldet der Kiosk {ui("Das sieht nicht wie das erwartete Dokument aus")}, nennt die fehlenden Merkmale und bietet {ui("Erneut scannen")} an. Die Seiten eines abgewiesenen Scans werden nicht gespeichert.</p>
{fig("de", "scan-abweisung", "Kiosk-Meldung: Das sieht nicht wie das erwartete Dokument aus", "Ein falsches Dokument wird abgewiesen, bevor es irgendwo abgelegt wird.")}
<p>In Abläufen können Sie zusätzlich eine Höchstzahl an Versuchen festlegen. Danach geht der Vorgang ohne das Dokument weiter.</p>

<h2 id="testen">Mit einem Beispieldokument testen</h2>
<p>Im Scan-Schritt unter {ui("Test")} wählen Sie {ui("Mit Beispieldokument testen …")} und eine PDF-, JPEG- oder PNG-Datei.
Die App führt die echte Verarbeitung aus (Drehen, Prüfen, Zonen lesen) und zeigt, ob das Dokument angenommen oder abgelehnt würde,
welche Werte sie erkannt hat und wie der Dateiname aussähe. Es wird dabei nichts hochgeladen.</p>

<h2>So sieht es im Kiosk aus</h2>
<ol class="steps">
  <li>Die Person tippt auf {ui("Scannen")} und sieht Ihre Anleitung, dann {ui("Scannen starten")}.</li>
  <li>Die Kamera erkennt das Dokument automatisch; mehrere Seiten werden nacheinander aufgenommen.</li>
  <li>Nach {ui("Dokument wird gelesen…")} erscheinen die erkannten Werte zum Bestätigen oder Korrigieren. Unsichere Werte muss die
      Person ausdrücklich bestätigen.</li>
  <li>{ui("Weiter")} übernimmt den Scan, {ui("Scan verwerfen")} setzt den Schritt zurück.</li>
</ol>

<h2>Gut zu wissen</h2>
<ul>
  <li>Ein neuer Scan ersetzt alle Seiten des Schritts. Einzelne Seiten lassen sich nicht nachträglich umsortieren.</li>
  <li>Handschrift und sehr kleine oder ungewöhnliche Schriften erkennt die Texterkennung nicht zuverlässig. Legen Sie Zonen deshalb
      auf gedruckte Angaben.</li>
  <li>Auf einem Mac oder im Simulator gibt es keine Dokumentenkamera. Dort importieren Sie stattdessen ein PDF oder Bild; es wird
      genauso verarbeitet.</li>
</ul>
"""

EN = f"""
<h2>What scanning does</h2>
<p>A scan step captures paper documents such as delivery notes, invoices or ID copies with the iPad camera. The app detects the edges,
straightens the page, reads the text and checks whether it is the right document. Values such as a delivery note number go straight
into variables that you can use in file names or templates.</p>
<p>Text recognition and checks run entirely on the iPad (Apple Vision). No image or text is sent to an outside service for this.
Scan steps are part of the Pro tier.</p>

<h2>Add a scan step</h2>
<ol class="steps">
  <li>Open the workflow, tap the <kbd>+</kbd> on the connecting line, then {ui("Scan step")}.</li>
  <li>Tap the new step. Enter the step name and the instructions, e.g. “Place the delivery note flat on the table”.</li>
  <li>Decide whether the step is {ui("Required")} and how many pages are allowed (minimum and maximum).</li>
  <li>{ui("Auto-rotate pages")} is on: pages scanned sideways or upside down are straightened before text recognition.</li>
</ol>
{fig("en", "scan-canvas", "Goods receipt workflow with two scan steps", "A workflow with two scan steps: delivery note (with text recognition) and an optional damage report.", kind="crop")}

<h2>Reference scan and OCR zones</h2>
<p>So the app knows where to look, you scan one example of the document and draw zones on it.</p>
<ol class="steps">
  <li>In the scan step, under {ui("OCR zones")}, tap {ui("Capture reference scan")} and scan an example.</li>
  <li>{ui("Edit OCR zones")} opens the zone editor. Choose the drawing mode at the top:
      <ul>
        <li>{ui("Value zone")}: reads the text in this area into a variable, e.g. <code>DeliveryNoteNumber</code>.</li>
        <li>{ui("Check zone")}: requires a certain text in this area, e.g. “DELIVERY NOTE”.</li>
      </ul></li>
  <li>Drag a rectangle over the spot with your finger. In the inspector on the right, set the variable name, an optional
      format mask and whether the value is required.</li>
  <li>{ui("Test OCR")} shows right away what the app recognizes on the example.</li>
</ol>
{fig("en", "scan-zonen", "Zone editor with a value zone and a check zone on a delivery note", "Zone editor: the check zone in green, the value zone for the delivery note number in orange.")}
<div class="box"><b>Zones on page 1 only.</b> Zones and check areas apply to the first page of the reference scan. If important details
are on later pages, use a second scan step or a check without a fixed area.</div>

<h2>Format masks</h2>
<p>A mask describes what a value must look like. This lets the app detect reading errors and fix typical mix-ups (such as O instead
of 0) on its own.</p>
<table>
  <tr><th>Character</th><th>Meaning</th></tr>
  <tr><td><code>#</code></td><td>one digit</td></tr>
  <tr><td><code>A</code></td><td>one uppercase letter</td></tr>
  <tr><td><code>a</code></td><td>any letter</td></tr>
  <tr><td><code>?</code></td><td>any character except a space</td></tr>
  <tr><td><code>*</code></td><td>any number of characters (including none)</td></tr>
  <tr><td><code>\\</code></td><td>turns the next special character into a normal one</td></tr>
</table>
<p>Examples: <code>####</code> for a four-digit number, <code>PO-####</code> for order numbers, <code>INV-####/##</code> for invoice
numbers. All other characters must appear in the document exactly as written (case does not matter).</p>

<h2>Reject wrong documents</h2>
<p>Under {ui("Document verification")} you define how the app recognizes the right document. Each check has a description (shown when
it fails) and a text or mask that must appear in the document. With a check zone the text must be inside that area, otherwise anywhere
in the document.</p>
<p>The scan is accepted only if <b>every</b> check matches. Otherwise the kiosk says {ui("This does not look like the expected document")}, lists what is missing and offers {ui("Scan again")}. The pages of a rejected scan are not saved.</p>
{fig("en", "scan-abweisung", "Kiosk message: This does not look like the expected document", "A wrong document is rejected before it is stored anywhere.")}
<p>In flows you can also set a maximum number of attempts. After that the process continues without the document.</p>

<h2 id="testing">Test with a sample document</h2>
<p>In the scan step, under {ui("Test")}, choose {ui("Test with a sample document…")} and a PDF, JPEG or PNG file. The app runs the
real processing (rotate, check, read zones) and shows whether the document would be accepted or rejected, which values it recognized
and what the file name would look like. Nothing is uploaded.</p>

<h2>What it looks like in the kiosk</h2>
<ol class="steps">
  <li>The person taps {ui("Scan")}, sees your instructions, then {ui("Start scanning")}.</li>
  <li>The camera detects the document automatically; several pages are captured one after another.</li>
  <li>After {ui("Reading document…")} the recognized values appear for confirmation or correction. Uncertain values must be
      confirmed explicitly.</li>
  <li>{ui("Next")} accepts the scan, {ui("Discard scan")} resets the step.</li>
</ol>

<h2>Good to know</h2>
<ul>
  <li>A new scan replaces all pages of the step. Individual pages cannot be reordered afterwards.</li>
  <li>Handwriting and very small or unusual fonts are not reliably recognized. Place zones on printed details.</li>
  <li>A Mac or the Simulator has no document camera. There you import a PDF or image instead; it is processed the same way.</li>
</ul>
"""

PAGE = {
    "order": 40,
    "slug": {"de": "scannen.html", "en": "scanning.html"},
    "de": {"nav": "Scannen und Texterkennung", "title": "Dokumente scannen und Werte auslesen",
           "desc": "Papierdokumente mit dem iPad scannen, Werte per Texterkennung in Variablen übernehmen und falsche Dokumente automatisch abweisen.",
           "body": DE},
    "en": {"nav": "Scanning and OCR", "title": "Scan documents and read values",
           "desc": "Scan paper documents with the iPad, read values into variables with text recognition and reject wrong documents automatically.",
           "body": EN},
}
