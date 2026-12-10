from common import fig, ui

DE = f"""
<h2>Was eine Datenliste ist</h2>
<p>Eine Datenliste ist eine Tabelle mit Stammdaten, die ein Ablauf nachschlagen kann: Artikel mit Bezeichnung und Lagerort, Mitarbeiter mit Abteilung,
Fahrzeuge mit Kennzeichen. Die erste Zeile der Datei enthält die Spaltennamen, jede weitere Zeile ist ein Eintrag. Die Liste liegt auf dem iPad und
funktioniert deshalb auch ohne Netz.</p>
<p>Datenlisten werden in <a href="ablaeufe.html">Abläufen</a> verwendet (Stufe Pro). Es gibt zwei Einsatzzwecke:</p>
<ul>
  <li>Der Baustein {ui("Nachschlagen")} sucht in einer Spalte nach einem Wert und liefert die Werte der gefundenen Zeile als <a href="variablen.html">Variablen</a>.</li>
  <li>Der Baustein {ui("Auswahl")} kann seine Antworten aus einer Spalte der Liste beziehen, statt feste Antworten zu verwenden.</li>
</ul>
<p>Eine Datenliste wird nicht in der App bearbeitet. Sie pflegen die Datei in Excel oder einem anderen Programm und laden sie neu in die App.</p>

<h2>Eine Datenliste anlegen</h2>
<p>Verwalten Sie Datenlisten im Editor eines Ablaufs: Auf der Leinwand öffnet {ui("Datenlisten")} die Verwaltung, in der Listenansicht des Editors ebenso. Im Baustein
{ui("Nachschlagen")} führt {ui("Datenlisten verwalten")} dorthin.</p>
{fig("de", "datenlisten", "Übersicht „Datenlisten“ mit einer Liste und „CSV importieren“", "Unter „Datenlisten“ (z. B. oben auf der Leinwand eines Ablaufs) stehen alle Listen mit Zeilenzahl und Spalten. „CSV importieren“ fügt eine neue hinzu.", kind="crop")}
<ol class="steps">
  <li>Speichern Sie die Tabelle als CSV-Datei. In Excel wählen Sie „CSV (Trennzeichen-getrennt)“.</li>
  <li>Tippen Sie unter {ui("Datenlisten")} auf {ui("CSV importieren")} und wählen Sie die Datei aus.</li>
  <li>Die App meldet, wie viele Zeilen und welche Spalten sie gelesen hat. Der Name der Liste ist der Dateiname ohne „.csv“, z.&nbsp;B. <code>Artikel.csv</code> wird zu „Artikel“.</li>
  <li>Tippen Sie auf eine Liste, um die ersten 200 Zeilen anzusehen. Wischen Sie nach links oder halten Sie die Zeile gedrückt, um sie zu {ui("Löschen")}.</li>
</ol>
<p>Importieren Sie eine Datei mit demselben Namen noch einmal, ersetzt sie die vorhandene Liste. Das Löschen fragt nach („Datenliste löschen?“), weil Abläufe, die diese Liste nachschlagen, danach nichts mehr finden.
Beim Zurücksetzen der App werden die Datenlisten ebenfalls gelöscht.</p>

<h2>So muss die CSV-Datei aussehen</h2>
<ul>
  <li><b>Kopfzeile:</b> Die erste Zeile enthält die Spaltennamen. Ein leerer Name wird zu „Spalte1“, „Spalte2“ usw. Doppelte Namen erhalten eine Nummer („Name“, „Name2“).</li>
  <li><b>Trennzeichen:</b> Semikolon, Komma oder Tabulator. Die App erkennt es an der Kopfzeile: Es gilt das Zeichen, das dort am häufigsten vorkommt.</li>
  <li><b>Zeichensatz:</b> UTF-8 (auch mit BOM) oder Windows-1252. Beides erzeugt Excel.</li>
  <li><b>Anführungszeichen:</b> Felder dürfen in Anführungszeichen stehen und dann Trennzeichen und Zeilenumbrüche enthalten. Ein Anführungszeichen im Feld schreiben Sie doppelt (<code>""</code>).</li>
  <li><b>Leerzeichen und leere Zeilen:</b> Leerzeichen am Rand der Werte entfernt die App. Leere Zeilen, z.&nbsp;B. am Dateiende, werden ignoriert. Fehlt in einer Zeile ein Wert, ist er leer.</li>
  <li><b>Spaltennamen als Variablen:</b> Die Spaltennamen werden zu Teilen von Variablennamen (<code>Artikel.Lagerort</code>). Vermeiden Sie deshalb geschweifte Klammern im Namen.</li>
</ul>
<p>Ist die Datei nicht lesbar, meldet die App „Die Datei ist keine lesbare CSV-Datei.“ und behält die bisherige Liste.</p>
{fig("de", "datenliste-vorschau", "Vorschau einer Datenliste als Tabelle", "Ein Tipp auf eine Liste zeigt, wie die App die CSV-Datei gelesen hat: die Kopfzeile als Spaltennamen, darunter die Zeilen.", kind="crop")}

<h2>Daten aus dem Sync-Ordner</h2>
<p>Haben Sie die <a href="flotte.html#sync">zentrale Verwaltung</a> eingerichtet (Stufe Max), übernimmt die App CSV-Dateien aus dem Sync-Ordner automatisch als Datenlisten:
entweder direkt im Ordner (<code>Artikel.csv</code>) oder im Unterordner <code>lists</code> (<code>lists/Artikel.csv</code>). So pflegt die IT eine Liste an einer Stelle,
und alle iPads erhalten die Änderung beim nächsten Abgleich. Der Abgleich läuft im Takt der Sync-Quelle ({ui("Intervall")}).</p>
<ul>
  <li>Die App lädt nur Dateien neu, die sich seit dem letzten Abgleich geändert haben.</li>
  <li>Eine Datei, die nicht als CSV lesbar ist, überspringt die App und vermerkt „Übersprungen (keine lesbare CSV-Datei)“ in den Änderungen der Sync-Quelle.
      Erfolgreiche Listen erscheinen dort als „Datenliste aktualisiert: Name (n Zeilen)“.</li>
  <li>Eine importierte Datei mit gleichem Namen und eine Datei aus dem Sync-Ordner sind dieselbe Liste. Die zuletzt geladene Fassung gilt.</li>
</ul>

<h2>Nachschlagen im Ablauf</h2>
<p>Der Baustein {ui("Nachschlagen")} hat zwei Wege: <b>Gefunden</b> und <b>Nicht gefunden</b>. Die Einstellungen:</p>
{fig("de", "ablauf-nachschlagen", "Editor des Bausteins „Nachschlagen“", "„Nachschlagen“ sucht den Wert von <code>{var:Kennzeichen}</code> in der Spalte „Kennzeichen“ der Liste „Fahrzeuge“. Die Spalten der gefundenen Zeile stehen danach als <code>{var:Fahrzeug.Modell}</code> usw. bereit.", kind="crop")}
{fig("de", "ablauf-nachschlagen-canvas", "Baustein „Nachschlagen“ mit den Wegen „Gefunden“ und „Nicht gefunden“", "Auf der Leinwand hat „Nachschlagen“ zwei Wege, „Gefunden“ und „Nicht gefunden“. In beide können Sie weitere Bausteine setzen.", kind="crop")}
<table>
  <tr><th>Einstellung</th><th>Bedeutung</th></tr>
  <tr><td>{ui("Quelle")}</td><td>{ui("Datenliste (CSV)")} oder {ui("SharePoint-Liste (online)")} (siehe unten).</td></tr>
  <tr><td>{ui("Datenliste")}</td><td>die Liste, in der gesucht wird. Fehlt sie auf dem iPad, steht sie mit dem Zusatz „fehlt“ in der Auswahl.</td></tr>
  <tr><td>{ui("Suchen in Spalte")}</td><td>die Spalte, die den Schlüssel enthält, z.&nbsp;B. die Artikelnummer.</td></tr>
  <tr><td>{ui("Gesuchter Wert")}</td><td>der Wert, nach dem gesucht wird, meist ein Platzhalter wie <code>{{var:Artikelnummer}}</code>, den ein früherer Baustein gesetzt hat.</td></tr>
  <tr><td>{ui("Ergebnis")}</td><td>{ui("Erste passende Zeile")}: Die Werte einer Zeile werden zu Variablen.
      {ui("Alle passenden Zeilen (Tabelle)")}: Alle Treffer werden eine Tabelle in einer Variable.</td></tr>
  <tr><td>{ui("Präfix der Variablen")} bzw. {ui("Name der Tabelle")}</td><td>Standard ist der Name der Liste.</td></tr>
</table>
<ul>
  <li><b>Genauer Vergleich:</b> Die App sucht den Wert genau, ohne Beachtung der Groß-/Kleinschreibung und ohne Leerzeichen am Rand. „abc-1“ findet „ABC-1“. Ein Teil des Wertes genügt nicht.
      Ein leerer Suchwert findet nie etwas.</li>
  <li><b>Mehrere Treffer:</b> Bei {ui("Erste passende Zeile")} gilt die erste passende Zeile der Datei.</li>
  <li><b>Gefunden:</b> Jede Spalte der Zeile wird zu einer Variable <code>Präfix.Spalte</code>, z.&nbsp;B. <code>{{var:Artikel.Bezeichnung}}</code> und <code>{{var:Artikel.Lagerort}}</code>.
      Sie nutzen sie in Texten, Bedingungen, Dateinamen und Vorlagen (siehe <a href="variablen.html">Variablen</a>).</li>
  <li><b>Nicht gefunden:</b> Die App folgt dem Weg „Nicht gefunden“ und löscht die Variablen eines früheren Treffers. Das gilt auch, wenn die Liste auf dem iPad fehlt oder nicht lesbar ist.
      Bauen Sie dort z.&nbsp;B. einen Info-Hinweis und {ui("Zurück zu")} ein, damit die Person die Nummer erneut eingeben kann.</li>
  <li><b>Tabelle:</b> Das Ergebnis „Alle passenden Zeilen“ lässt sich in Bausteinen verwenden, die Tabellen lesen: {ui("Wiederholen")} (für jedes Element), {ui("Berechnen")} (Summe, Anzahl &hellip;),
      {ui("Positionen")}, {ui("Bericht erzeugen")} und als CSV-Anhang beim {ui("Senden")}.</li>
  <li><b>Prüfung im Editor:</b> Fehlt die Liste oder die Spalte oder der gesuchte Wert, zeigt die Karte „Keine Datenliste gewählt.“ bzw. „Spalte oder gesuchter Wert fehlt.“</li>
</ul>

<h2>Antworten aus einer Datenliste</h2>
<p>Im Baustein {ui("Auswahl")} ersetzt der Abschnitt {ui("Antworten aus Datenliste")} die festen Antworten durch die Werte einer Spalte:</p>
<ol class="steps">
  <li>Wählen Sie unter {ui("Datenliste")} die Liste und unter {ui("Spalte der Antworten")} die Spalte mit den Antworten.</li>
  <li>Optional filtern: {ui("Filtern nach Spalte")} und ein {ui("Filterwert")}, meist ein Platzhalter wie <code>{{var:Abteilung}}</code>. Es erscheinen nur Zeilen, deren Spalte genau diesen Wert hat
      (Groß-/Kleinschreibung egal). So zeigt z.&nbsp;B. die zweite Frage nur die Mitarbeiter der gewählten Abteilung.</li>
</ol>
<ul>
  <li>Die Antworten erscheinen in der Reihenfolge der Datei. Leere Werte und Doppelte lässt die App weg.</li>
  <li>Eine Auswahl aus einer Liste hat keine eigenen Wege je Antwort. Die Einstellung wird beim Wählen einer Liste ausgeschaltet.</li>
  <li>Ist die Liste nicht vorhanden oder nicht lesbar, zeigt die Auswahl ihre festen Antworten.</li>
  <li>Ändert sich die Liste (z.&nbsp;B. über den Sync-Ordner), ändern sich die Knöpfe beim nächsten Vorgang auf allen iPads mit.</li>
</ul>

<h2>SharePoint-Listen online (Stufe Max)</h2>
<p>Wählen Sie bei {ui("Quelle")} die {ui("SharePoint-Liste (online)")}, liest der Baustein {ui("Nachschlagen")} die Liste beim Erreichen frisch aus SharePoint, statt eine lokale CSV zu benutzen.
Damit sehen alle iPads denselben aktuellen Stand, z.&nbsp;B. ob ein Fahrzeug gesperrt ist oder wer ein Gerät ausgeliehen hat. Dafür brauchen Sie die Stufe Max und eine
<a href="verbindungen.html#sharepoint">SharePoint-Verbindung</a>.</p>
<ol class="steps">
  <li>Wählen Sie {ui("Quelle")} › {ui("SharePoint-Liste (online)")} und die {ui("SharePoint-Verbindung")}.</li>
  <li>Tippen Sie auf {ui("Listen laden")} und wählen Sie die {ui("Liste")}. Die App lädt danach die Spalten der Liste.</li>
  <li>Wählen Sie die Spalte, in der gesucht wird ({ui("Suchen in Spalte")}), und den {ui("Gesuchter Wert")}. Die übrigen Einstellungen sind wie bei der CSV.</li>
</ol>
<ul>
  <li>Die Spalten tragen ihre internen SharePoint-Namen. Die Spalte „Title“ steht an erster Stelle. Systemspalten wie „id“, „Created“ oder „Modified“ lässt die App weg.</li>
  <li>Bei {ui("Erste passende Zeile")} holt die App höchstens eine Zeile, bei {ui("Alle passenden Zeilen (Tabelle)")} höchstens 500.</li>
  <li><b>Ohne Verbindung:</b> Ist SharePoint nicht erreichbar, zeigt der Kiosk „Liste nicht erreichbar“ mit der Fehlermeldung. Die Person kann es erneut versuchen oder mit {ui("Ohne Liste weiter")}
      fortfahren. Das zählt wie „Nicht gefunden“.</li>
  <li>Die Verbindung muss die Liste lesen dürfen. Hat die App-Registrierung nur Zugriff auf andere Websites (<code>Sites.Selected</code>), geben Sie die Website der Liste frei.</li>
</ul>

<h2>Grenzen und Fehler</h2>
<table>
  <tr><th>Beobachtung</th><th>Ursache und Lösung</th></tr>
  <tr><td>„Die Datei ist keine lesbare CSV-Datei.“</td><td>Die Datei ist leer, hat keine Kopfzeile oder ist keine reine Textdatei. Speichern Sie sie in Excel als „CSV (Trennzeichen-getrennt)“.</td></tr>
  <tr><td>Alle Werte stehen in einer Spalte</td><td>Das Trennzeichen kommt in der Kopfzeile nicht vor. Prüfen Sie, ob die Kopfzeile mehrere Spalten hat und ob sie wie die übrigen Zeilen getrennt ist.</td></tr>
  <tr><td>Umlaute sind falsch</td><td>Speichern Sie die Datei als UTF-8 oder Windows-1252. Andere Zeichensätze erkennt die App nicht.</td></tr>
  <tr><td>Es wird nichts gefunden</td><td>Prüfen Sie, ob der Suchwert genau der Zelle entspricht (nicht nur ein Teil davon) und ob die richtige Spalte gewählt ist. Prüfen Sie in der Vorschau, ob die Liste auf diesem iPad vorhanden ist.</td></tr>
  <tr><td>Die Liste fehlt auf einem iPad</td><td>Importieren Sie sie dort oder legen Sie sie in den Sync-Ordner (<a href="flotte.html#sync">Mehrere iPads</a>). Die Zuordnung läuft über den Namen der Liste.</td></tr>
  <tr><td>Nach einer Änderung sieht ein iPad noch den alten Stand</td><td>Der Abgleich läuft im eingestellten Takt. Alte Vorgänge nutzen die Liste, die zum Zeitpunkt des Nachschlagens auf dem iPad lag.</td></tr>
  <tr><td>Viele Zeilen</td><td>Die App setzt keine feste Grenze für die Zeilenzahl, die Vorschau zeigt aber nur die ersten 200 Zeilen. Beschränken Sie eine Liste auf die Spalten, die Sie wirklich brauchen.</td></tr>
</table>
"""

EN = f"""
<h2>What a data list is</h2>
<p>A data list is a table of master data that a flow can look up: articles with description and storage location, employees with department,
vehicles with license plate. The first row of the file contains the column names, every further row is an entry. The list is stored on the iPad and
therefore works without a network.</p>
<p>Data lists are used in <a href="flows.html">flows</a> (Pro tier). There are two uses:</p>
<ul>
  <li>The block {ui("Look up")} searches a column for a value and returns the values of the row found as <a href="variables.html">variables</a>.</li>
  <li>The block {ui("Selection")} can take its answers from a column of the list instead of fixed answers.</li>
</ul>
<p>A data list is not edited in the app. You maintain the file in Excel or another program and load it into the app again.</p>

<h2>Create a data list</h2>
<p>Manage data lists in the editor of a flow: on the canvas, {ui("Data lists")} opens the management screen, and so does the list view of the editor. In the block
{ui("Look up")}, {ui("Manage data lists")} leads there.</p>
{fig("en", "datenlisten", "“Data lists” overview with one list and “Import CSV”", "Under “Data lists” (e.g. at the top of a flow’s canvas) you see every list with its row count and columns. “Import CSV” adds a new one.", kind="crop")}
<ol class="steps">
  <li>Save the table as a CSV file. In Excel, choose "CSV (comma delimited)".</li>
  <li>Under {ui("Data lists")}, tap {ui("Import CSV")} and choose the file.</li>
  <li>The app reports how many rows and which columns it read. The name of the list is the file name without ".csv", e.g. <code>Articles.csv</code> becomes "Articles".</li>
  <li>Tap a list to view the first 200 rows. Swipe left or press and hold the row to {ui("Delete")} it.</li>
</ol>
<p>If you import a file with the same name again, it replaces the existing list. Deleting asks first ("Delete data list?"), because flows that look up this list then find nothing.
Resetting the app also deletes the data lists.</p>

<h2>What the CSV file must look like</h2>
<ul>
  <li><b>Header row:</b> The first row contains the column names. An empty name becomes "Spalte1", "Spalte2" etc. Duplicate names get a number ("Name", "Name2").</li>
  <li><b>Separator:</b> semicolon, comma or tab. The app detects it from the header row: the character that occurs most often there applies.</li>
  <li><b>Character set:</b> UTF-8 (also with BOM) or Windows-1252. Excel produces both.</li>
  <li><b>Quotes:</b> Fields may be enclosed in quotes and may then contain separators and line breaks. Write a quote inside a field twice (<code>""</code>).</li>
  <li><b>Spaces and empty rows:</b> The app removes spaces at the edges of values. Empty rows, e.g. at the end of the file, are ignored. If a value is missing in a row, it is empty.</li>
  <li><b>Column names as variables:</b> Column names become parts of variable names (<code>Articles.Location</code>). So avoid curly braces in names.</li>
</ul>
<p>If the file cannot be read, the app reports "The file is not a readable CSV file." and keeps the previous list.</p>
{fig("en", "datenliste-vorschau", "Preview of a data list as a table", "Tapping a list shows how the app read the CSV file: the header row as column names, the rows below.", kind="crop")}

<h2>Data from the sync folder</h2>
<p>If you have set up <a href="fleet.html#sync">central management</a> (Max tier), the app automatically takes CSV files from the sync folder as data lists:
either directly in the folder (<code>Articles.csv</code>) or in the subfolder <code>lists</code> (<code>lists/Articles.csv</code>). IT thus maintains a list in one place,
and all iPads get the change at the next sync. The sync runs at the interval of the sync source ({ui("Interval")}).</p>
<ul>
  <li>The app only reloads files that have changed since the last sync.</li>
  <li>A file that cannot be read as CSV is skipped, and the app notes "Skipped (not a readable CSV file)" in the changes of the sync source.
      Successful lists appear there as "Data list updated: Name (n rows)".</li>
  <li>An imported file with the same name and a file from the sync folder are the same list. The version loaded last applies.</li>
</ul>

<h2>Looking up in a flow</h2>
<p>The block {ui("Look up")} has two paths: <b>Found</b> and <b>Not found</b>. The settings:</p>
{fig("en", "ablauf-nachschlagen", "Editor of the “Look up” building block", "“Look up” searches for the value of <code>{var:LicensePlate}</code> in the “LicensePlate” column of the “Vehicles” list. The columns of the matching row are then available as <code>{var:Vehicle.Model}</code> and so on.", kind="crop")}
{fig("en", "ablauf-nachschlagen-canvas", "“Look up” building block with the paths “Found” and “Not found”", "On the canvas, “Look up” has two paths, “Found” and “Not found”. You can add further building blocks to both.", kind="crop")}
<table>
  <tr><th>Setting</th><th>Meaning</th></tr>
  <tr><td>{ui("Source")}</td><td>{ui("Data list (CSV)")} or {ui("SharePoint list (online)")} (see below).</td></tr>
  <tr><td>{ui("Data list")}</td><td>the list that is searched. If it is missing on the iPad, it appears in the choice with the addition "missing".</td></tr>
  <tr><td>{ui("Search in column")}</td><td>the column that contains the key, e.g. the article number.</td></tr>
  <tr><td>{ui("Value to look up")}</td><td>the value to search for, usually a placeholder such as <code>{{var:ArticleNumber}}</code> that an earlier block has set.</td></tr>
  <tr><td>{ui("Result")}</td><td>{ui("First matching row")}: the values of one row become variables.
      {ui("All matching rows (table)")}: all matches become a table in one variable.</td></tr>
  <tr><td>{ui("Variable prefix")} or {ui("Table name")}</td><td>The default is the name of the list.</td></tr>
</table>
<ul>
  <li><b>Exact comparison:</b> The app searches for the value exactly, ignoring case and spaces at the edges. "abc-1" finds "ABC-1". A part of the value is not enough.
      An empty search value never finds anything.</li>
  <li><b>Several matches:</b> With {ui("First matching row")}, the first matching row of the file applies.</li>
  <li><b>Found:</b> Each column of the row becomes a variable <code>Prefix.Column</code>, e.g. <code>{{var:Article.Description}}</code> and <code>{{var:Article.Location}}</code>.
      You use them in texts, conditions, file names and templates (see <a href="variables.html">Variables</a>).</li>
  <li><b>Not found:</b> The app follows the path "Not found" and clears the variables of an earlier match. This also applies if the list is missing or unreadable on the iPad.
      There, build e.g. an info notice and {ui("Back to")}, so that the person can enter the number again.</li>
  <li><b>Table:</b> The result "All matching rows" can be used in blocks that read tables: {ui("Repeat")} (for each item), {ui("Calculate")} (sum, count &hellip;),
      {ui("Positions")}, {ui("Create report")} and as a CSV attachment with {ui("Send")}.</li>
  <li><b>Check in the editor:</b> If the list, the column or the value to look up is missing, the card shows "No data list selected." or "Column or value to look up is missing."</li>
</ul>

<h2>Answers from a data list</h2>
<p>In the block {ui("Selection")}, the section {ui("Answers from data list")} replaces the fixed answers with the values of a column:</p>
<ol class="steps">
  <li>Under {ui("Data list")}, choose the list, and under {ui("Column of the answers")} the column with the answers.</li>
  <li>Optionally filter: {ui("Filter by column")} and a {ui("Filter value")}, usually a placeholder such as <code>{{var:Department}}</code>. Only rows whose column has exactly this value appear
      (case does not matter). For example, the second question then shows only the employees of the chosen department.</li>
</ol>
<ul>
  <li>The answers appear in the order of the file. The app leaves out empty values and duplicates.</li>
  <li>A selection from a list has no own paths per answer. The setting is switched off when you choose a list.</li>
  <li>If the list does not exist or is not readable, the selection shows its fixed answers.</li>
  <li>If the list changes (e.g. via the sync folder), the buttons change on all iPads with the next process.</li>
</ul>

<h2>Online SharePoint lists (Max tier)</h2>
<p>If you choose the {ui("SharePoint list (online)")} under {ui("Source")}, the block {ui("Look up")} reads the list fresh from SharePoint when it is reached, instead of using a local CSV.
All iPads then see the same current state, e.g. whether a vehicle is blocked or who has borrowed a device. You need the Max tier and a
<a href="connections.html#sharepoint">SharePoint connection</a>.</p>
<ol class="steps">
  <li>Choose {ui("Source")} › {ui("SharePoint list (online)")} and the {ui("SharePoint connection")}.</li>
  <li>Tap {ui("Load lists")} and choose the {ui("List")}. The app then loads the columns of the list.</li>
  <li>Choose the column to search ({ui("Search in column")}) and the {ui("Value to look up")}. The other settings are as for the CSV.</li>
</ol>
<ul>
  <li>The columns carry their internal SharePoint names. The column "Title" comes first. The app leaves out system columns such as "id", "Created" or "Modified".</li>
  <li>With {ui("First matching row")}, the app fetches at most one row, with {ui("All matching rows (table)")} at most 500.</li>
  <li><b>Without a connection:</b> If SharePoint is not reachable, the kiosk shows "List not reachable" with the error message. The person can try again or continue with {ui("Continue without list")}.
      That counts as "Not found".</li>
  <li>The connection must be allowed to read the list. If the app registration only has access to other sites (<code>Sites.Selected</code>), grant access to the site of the list.</li>
</ul>

<h2>Limits and errors</h2>
<table>
  <tr><th>Observation</th><th>Cause and solution</th></tr>
  <tr><td>"The file is not a readable CSV file."</td><td>The file is empty, has no header row or is not a plain text file. Save it in Excel as "CSV (comma delimited)".</td></tr>
  <tr><td>All values are in one column</td><td>The separator does not occur in the header row. Check that the header row has several columns and is separated like the other rows.</td></tr>
  <tr><td>Umlauts are wrong</td><td>Save the file as UTF-8 or Windows-1252. The app does not recognize other character sets.</td></tr>
  <tr><td>Nothing is found</td><td>Check that the search value matches the cell exactly (not just a part of it) and that the right column is chosen. In the preview, check that the list exists on this iPad.</td></tr>
  <tr><td>The list is missing on an iPad</td><td>Import it there or put it in the sync folder (<a href="fleet.html#sync">Multiple iPads</a>). Matching is done by the name of the list.</td></tr>
  <tr><td>After a change, an iPad still sees the old state</td><td>The sync runs at the set interval. Old processes use the list that was on the iPad at the time of the lookup.</td></tr>
  <tr><td>Many rows</td><td>The app sets no fixed limit on the number of rows, but the preview shows only the first 200 rows. Limit a list to the columns you really need.</td></tr>
</table>
"""

PAGE = {
    "order": 36,
    "slug": {"de": "datenlisten.html", "en": "data-lists.html"},
    "de": {"nav": "Datenlisten", "title": "Datenlisten",
           "desc": "Stammdaten als CSV importieren oder über den Sync-Ordner verteilen, im Ablauf nachschlagen, Antworten aus einer Liste beziehen und SharePoint-Listen online lesen.",
           "body": DE},
    "en": {"nav": "Data lists", "title": "Data lists",
           "desc": "Import master data as CSV or distribute it via the sync folder, look it up in a flow, take answers from a list and read SharePoint lists online.",
           "body": EN},
}
