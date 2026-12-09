from common import fig, ui

DE = f"""
<h2>Wofür die Anwesenheits-Station da ist</h2>
<p>Die Station ersetzt die Besucherliste auf Papier am Empfang. Besucher, Fremdfirmen oder Lieferanten tragen sich beim
{ui("Ankommen")} ein und melden sich beim {ui("Gehen")} mit Unterschrift wieder ab. Die Station zeigt jederzeit, wie viele Personen
anwesend sind. Beim Gehen entsteht ein PDF-Beleg, und auf Wunsch landet jede Buchung in einer SharePoint-Liste.</p>
<p>Die Anwesenheit gehört zur Stufe Pro. Jede Buchung wird zuerst auf dem iPad gespeichert und dann über die Warteschlange zugestellt,
auch wenn das Netz zwischendurch weg ist.</p>
{fig("de", "anwesenheit-station", "Anwesenheits-Station mit Logo und den Knöpfen Ankommen und Gehen", "Die Station im Kiosk: Logo, Begrüßung, Zahl der Anwesenden und zwei große Knöpfe.")}

<h2>Station einrichten</h2>
<ol class="steps">
  <li>{ui("Workflows")} › <kbd>+</kbd> › {ui("Anwesenheitsliste")}. Die neue Liste ist sofort aktiv und der Editor öffnet sich.</li>
  <li>Vergeben Sie einen Namen und ein Symbol. Unter {ui("Kiosk-Darstellung")} können Sie einen Titel (z.&nbsp;B. „Willkommen bei …“)
      und Ihr Logo hinterlegen.</li>
  <li>Unter {ui("Zusatzfelder")} fragen Sie weitere Angaben ab, z.&nbsp;B. Firma oder Kennzeichen. Vorname, Nachname, Ankunfts- und
      Geh-Zeit sowie die Unterschrift sind immer dabei.</li>
  <li>Unter {ui("Beleg-Ziele")} wählen Sie, wohin die PDF-Belege gehen (z.&nbsp;B. SharePoint, Netzlaufwerk oder E-Mail).
      Dafür muss vorher eine <a href="verbindungen.html">Verbindung</a> angelegt sein.</li>
  <li>Optional: {ui("Datenschutzhinweis")}, SharePoint-Liste, {ui("Auto-Abschluss")} und {ui("Dunkelmodus")} einstellen, dann
      {ui("Speichern")}.</li>
</ol>
{fig("de", "anwesenheit-canvas", "Editor der Anwesenheitsliste", "Der Editor: Name, Symbol, Inaktivität, Kiosk-Darstellung mit Logo und weiter unten Zusatzfelder, Ziele und Auto-Abschluss.")}

<h2>So läuft es im Kiosk</h2>
<h3>Ankommen</h3>
<p>Die Person gibt Vor- und Nachnamen und die Zusatzfelder ein. Die Ankunftszeit ist vorbelegt und darf nicht in der Zukunft liegen.
Ist ein Datenschutzhinweis eingestellt, erscheint er vor jedem Eintrag. Beim Ankommen wird nicht unterschrieben.</p>
<h3>Gehen</h3>
<p>Unter {ui("Wer geht?")} wählt die Person ihren Eintrag (mit Suche), prüft die Geh-Zeit, unterschreibt und tippt auf
{ui("Abschließen")}. Danach wird der Beleg erzeugt und zugestellt.</p>
{fig("de", "anwesenheit-abmelden", "Abmelden: Liste der anwesenden Personen", "Beim Gehen wählt die Person ihren Eintrag aus der Liste der Anwesenden.")}

<h2>Der PDF-Beleg</h2>
<p>Der Beleg trägt den Namen der Anwesenheitsliste als Titel, Vor- und Nachname, Ankunft, Abgang, die ausgefüllten Zusatzfelder und
die Unterschrift. Belege sind immer hell, auch wenn die Station im Dunkelmodus läuft.</p>

<h2 id="sharepoint-liste">Buchungen in eine SharePoint-Liste schreiben</h2>
<p>Mit {ui("In SharePoint-Liste übertragen")} legt jedes Ankommen eine Zeile an; beim Gehen trägt die App die Geh-Zeit in dieselbe
Zeile nach. Die Liste legen Sie selbst in SharePoint an, die App erstellt keine Listen.</p>
<ol class="steps">
  <li>In Ihrer SharePoint-Website: <span class="ui">+ Neu</span> › <span class="ui">Liste</span> › <span class="ui">Leere Liste</span>, z.&nbsp;B. „Anwesenheit“.</li>
  <li>Die Spalte „Titel“ nimmt den Nachnamen auf. Legen Sie eine Textspalte „Vorname“ an.</li>
  <li>Legen Sie zwei Spalten vom Typ „Datum und Uhrzeit“ an, „Ankunft“ und „Gehen“, jeweils mit <span class="ui">Uhrzeit einbeziehen</span>.
      Sonst geht die Uhrzeit verloren.</li>
  <li>Optional weitere Spalten für Ihre Zusatzfelder (Text, Zahl oder Datum).</li>
  <li>In der App: {ui("Listen-Zuordnung bearbeiten")} › Verbindung wählen › {ui("Listen laden")} › Liste wählen und Spalten zuordnen.</li>
</ol>
<p>Voraussetzung ist eine SharePoint-Verbindung mit eigener App-Registrierung, siehe
<a href="verbindungen.html#sharepoint">Verbindungen</a>.</p>

<h2>Vergessene Abmeldungen</h2>
<p>{ui("Vergessene Check-outs automatisch abschließen")} ist eingeschaltet, standardmäßig um 23:59 Uhr. Offene Buchungen bekommen dann
diese Uhrzeit als Geh-Zeit, und der Beleg trägt den Vermerk „Automatisch abgeschlossen — keine Unterschrift“. Die App prüft das beim
Start und jede Minute, solange sie läuft. War das iPad zur eingestellten Zeit aus, wird beim nächsten Start nachgeholt.</p>
<p>Unter {ui("Buchungen ansehen")} können Sie offene Buchungen auch von Hand abschließen oder löschen. Bereits übertragene Daten
(z.&nbsp;B. die SharePoint-Zeile) bleiben dabei erhalten.</p>

<h2>Dunkelmodus der Station</h2>
<p>Unter {ui("Dunkelmodus")} wählen Sie {ui("Automatisch")} (folgt der Einstellung des iPads), {ui("Ein")} oder {ui("Aus")}. Das gilt
nur für den Anwesenheits-Bildschirm; der übrige Kiosk folgt immer dem iPad.</p>

<h2>Gut zu wissen</h2>
<ul>
  <li>Wird eine Anwesenheitsliste deaktiviert, solange noch Personen eingetragen sind, bleibt die Kachel mit
      {ui("Nur Abmelden möglich")} stehen.</li>
  <li>Beim Verteilen auf andere iPads (Export oder Synchronisation) wird nur die Einrichtung übertragen, nicht die Buchungen.</li>
</ul>
"""

EN = f"""
<h2>What the attendance station is for</h2>
<p>The station replaces the paper visitor list at reception. Visitors, contractors or suppliers sign in when they
{ui("Check in")} and sign out with a signature when they {ui("Check out")}. The station always shows how many people are present.
Checking out creates a PDF receipt, and each entry can optionally go into a SharePoint list.</p>
<p>Attendance is part of the Pro tier. Every entry is first saved on the iPad and then delivered through the queue, even if the network
drops in between.</p>
{fig("en", "anwesenheit-station", "Attendance station with logo and the Check in and Check out buttons", "The station in the kiosk: logo, welcome text, number of people present and two large buttons.")}

<h2>Set up a station</h2>
<ol class="steps">
  <li>{ui("Workflows")} › <kbd>+</kbd> › {ui("Attendance list")}. The new list is active right away and the editor opens.</li>
  <li>Give it a name and an icon. Under {ui("Kiosk appearance")} you can add a title (e.g. “Welcome to …”) and your logo.</li>
  <li>Under {ui("Extra fields")} you ask for more details, e.g. company or license plate. First name, last name, arrival and departure
      time and the signature are always included.</li>
  <li>Under {ui("Receipt destinations")} you choose where the PDF receipts go (e.g. SharePoint, a network share or email). A
      <a href="connections.html">connection</a> must exist first.</li>
  <li>Optional: set the {ui("Privacy notice")}, SharePoint list, {ui("Auto-close")} and {ui("Dark mode")}, then {ui("Save")}.</li>
</ol>
{fig("en", "anwesenheit-canvas", "Attendance list editor", "The editor: name, icon, inactivity, kiosk appearance with logo, and further down extra fields, destinations and auto-close.")}

<h2>How it works in the kiosk</h2>
<h3>Check in</h3>
<p>The person enters first and last name and the extra fields. The arrival time is prefilled and must not be in the future. If a
privacy notice is set, it appears before every entry. There is no signature at check-in.</p>
<h3>Check out</h3>
<p>Under {ui("Who is leaving?")} the person picks their entry (with search), checks the departure time, signs and taps
{ui("Complete")}. The receipt is then created and delivered.</p>
{fig("en", "anwesenheit-abmelden", "Check out: list of people present", "When checking out, the person picks their entry from the list of people present.")}

<h2>The PDF receipt</h2>
<p>The receipt carries the attendance list's name as its title, first and last name, arrival, departure, the filled-in extra fields
and the signature. Receipts are always light, even when the station runs in dark mode.</p>

<h2 id="sharepoint-list">Write entries to a SharePoint list</h2>
<p>With {ui("Write to SharePoint list")}, each check-in creates a row; at check-out the app adds the departure time to the same row.
You create the list yourself in SharePoint; the app does not create lists.</p>
<ol class="steps">
  <li>On your SharePoint site: <span class="ui">+ New</span> › <span class="ui">List</span> › <span class="ui">Blank list</span>, e.g. “Attendance”.</li>
  <li>The “Title” column takes the last name. Add a text column “First name”.</li>
  <li>Add two “Date and time” columns, “Arrival” and “Departure”, each with <span class="ui">Include time</span> turned on.
      Otherwise the time is lost.</li>
  <li>Optionally add more columns for your extra fields (text, number or date).</li>
  <li>In the app: {ui("Edit list mapping")} › choose the connection › {ui("Load lists")} › pick the list and map the columns.</li>
</ol>
<p>This requires a SharePoint connection with its own app registration, see
<a href="connections.html#sharepoint">Connections</a>.</p>

<h2>Forgotten check-outs</h2>
<p>{ui("Close forgotten check-outs automatically")} is on, by default at 23:59. Open entries then get this time as departure time, and
the receipt is marked “Closed automatically — no signature”. The app checks at launch and every minute while it runs. If the iPad was
off at the set time, the closing happens at the next launch.</p>
<p>Under {ui("View entries")} you can also close or delete open entries by hand. Data that was already transmitted (e.g. the SharePoint
row) is kept.</p>

<h2>Station dark mode</h2>
<p>Under {ui("Dark mode")} choose {ui("Automatic")} (follows the iPad setting), {ui("On")} or {ui("Off")}. This applies only to the
attendance screen; the rest of the kiosk always follows the iPad.</p>

<h2>Good to know</h2>
<ul>
  <li>If you deactivate an attendance list while people are still checked in, the tile stays with {ui("Sign-out only")}.</li>
  <li>When distributing to other iPads (export or synchronization), only the setup is transferred, not the entries.</li>
</ul>
"""

PAGE = {
    "order": 50,
    "slug": {"de": "anwesenheit.html", "en": "attendance.html"},
    "de": {"nav": "Anwesenheit", "title": "Anwesenheits-Station am Empfang",
           "desc": "Besucher und Fremdfirmen am iPad an- und abmelden, mit Unterschrift, PDF-Beleg, SharePoint-Liste und automatischem Abschluss.",
           "body": DE},
    "en": {"nav": "Attendance", "title": "Attendance station at reception",
           "desc": "Check visitors and contractors in and out on the iPad, with signature, PDF receipt, SharePoint list and automatic closing.",
           "body": EN},
}
