from common import fig, ui

DE = f"""
<h2>Welche PDFs funktionieren</h2>
<ul>
  <li><strong>Ausfüllbare PDFs (AcroForm)</strong>, etwa aus Adobe Acrobat oder LibreOffice. Testen Sie aufwendig gestaltete Formulare früh einmal im Kiosk.</li>
  <li>Ein PDF <strong>ohne Formularfelder</strong> lässt sich importieren, kann dann aber nur unterschrieben, nicht ausgefüllt werden.
      Wie Sie Felder ergänzen, steht unter <a href="pdf-ausfuellbar.html">PDF ausfüllbar machen</a>.</li>
  <li>Abgelehnt werden passwortgeschützte PDFs und PDFs ohne Seiten (siehe <a href="#meldungen-beim-import">Meldungen beim Import</a>).</li>
  <li>PDFs, die mit der Vorschau-App auf dem Mac gespeichert wurden, verlieren dabei oft ihre Formularfelder. Nehmen Sie das Original.</li>
</ul>
<p>Erkannt werden Textfelder, Kontrollkästchen, Optionsfelder und Auswahllisten. Heißt ein Feld z.&nbsp;B. „Unterschrift“ oder
„Signature“, schlägt die App es automatisch als Unterschriftsfeld vor.</p>

<h2>Meldungen beim Import</h2>
<p>Beim Import prüft die App die Datei. Ist sie unbrauchbar, erscheint {ui("Import fehlgeschlagen")} mit einer dieser Meldungen:</p>
<table>
  <tr><th>Meldung</th><th>Ursache und Abhilfe</th></tr>
  <tr><td>{ui("Das PDF ist passwortgeschützt. Bitte eine Version ohne Passwortschutz importieren.")}</td>
      <td>Das PDF verlangt ein Passwort zum Öffnen. Speichern Sie eine Fassung ohne dieses Passwort. Ein PDF, das nur gegen Kopieren oder Drucken
          geschützt ist, lässt sich dagegen importieren und ausfüllen.</td></tr>
  <tr><td>{ui("Das PDF enthält keine Seiten.")}</td><td>Die Datei ist leer. Exportieren Sie das PDF neu.</td></tr>
  <tr><td>{ui("Die Datei ist kein lesbares PDF.")}</td><td>Die Datei ist kein PDF oder beschädigt.</td></tr>
</table>
<p>Dieselbe Prüfung gilt beim Ersetzen der Vorlage mit {ui("PDF ersetzen …")}.</p>

<h2>PDF ohne Formularfelder</h2>
<p>Ein PDF ohne Formularfelder (kein AcroForm) lässt sich importieren. Die App meldet dann:
{ui("Hinweis: Das PDF enthält keine ausfüllbaren Formularfelder (AcroForm). Es kann nur unterschrieben, aber nicht ausgefüllt werden.")}
Beim Import auf der Leinwand führt {ui("Anleitung öffnen")} zu <a href="pdf-ausfuellbar.html">PDF ausfüllbar machen</a>.</p>
<ul>
  <li><strong>Zum Ausfüllen</strong> braucht das PDF Formularfelder. Ergänzen Sie sie in einem PDF-Editor und ersetzen Sie die Vorlage mit
      {ui("PDF ersetzen …")}. Soll das Dokument nur unterschrieben werden, genügt das PDF wie es ist.</li>
  <li><strong>Unterschrift:</strong> Der Import schaltet {ui("Unterschrift erforderlich")} nur ein, wenn er im PDF ein Unterschriftsfeld erkennt
      (Name wie „Unterschrift“ oder „Signature“). Sonst bleibt der Schalter aus. Schalten Sie ihn dann im Schritt-Editor selbst ein.</li>
  <li><strong>Position:</strong> Ist kein Unterschriftsfeld gewählt, setzt die App die Unterschrift unten rechts auf die letzte Seite.
      Der Bereich ist 210 × 80 Punkt groß (etwa 7,4 × 2,8 cm). Der Schritt-Editor warnt dann mit
      {ui("Kein Unterschriftsfeld gewählt …")}. Für eine genaue Stelle legen Sie im PDF ein schreibgeschütztes Textfeld als Platzhalter an
      und wählen es als {ui("Unterschriftsfeld")}.</li>
</ul>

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

<h2>Die Workflow-Liste</h2>
<p>{ui("Workflows")} im Verwaltungsbereich zeigt alle Workflows. Jede Zeile hat ein Symbol, den Namen und darunter, was der Workflow enthält:
{ui("n Schritte")}, bei einer Anwesenheitsliste {ui("Anwesenheit")}, bei einem Ablauf {ui("Ablauf · n Bausteine")}. Stammt ein Schritt aus einer
neueren App-Version, steht dahinter {ui("(+n benötigt neuere Version)")}. Rechts sitzt der Schalter {ui("Aktiv")}: Nur aktive Workflows erscheinen
im Kiosk. Ein Tipp auf die Zeile öffnet die Leinwand.</p>
{fig("de", "workflow-neu", "Workflow-Liste mit geöffnetem Menü „Hinzufügen“", "Über „+“ legen Sie neue Workflows an: per Assistent, als Formular-Workflow, als Ablauf (auch aus einer Vorlage), per PDF-Import oder als Anwesenheitsliste. Der Schalter in jeder Zeile aktiviert den Workflow.", kind="crop")}
<p>Das <kbd>+</kbd> oben rechts ({ui("Hinzufügen")}) bietet:</p>
<table>
  <tr><th>Eintrag</th><th>Was er tut</th></tr>
  <tr><td>{ui("Assistent: PDF-Formular einrichten …")}</td><td>startet den <a href="erste-schritte.html#der-einrichtungsassistent">Einrichtungsassistenten</a></td></tr>
  <tr><td>{ui("Workflow")}</td><td>legt einen leeren Workflow „Neuer Workflow“ an, ohne Schritte und zunächst inaktiv. Ihn füllen Sie auf der Leinwand mit
      Scan- und PDF-Formular-Schritten, etwa für <a href="scannen.html">Scannen</a> oder mehrschrittige Vorgänge. Gehört zur Stufe Pro.</td></tr>
  <tr><td>{ui("Ablauf (mit Bedingungen)")}</td><td>leerer Ablauf, inaktiv, Pro (siehe <a href="ablaeufe.html">Abläufe</a>)</td></tr>
  <tr><td>{ui("Ablauf aus Vorlage …")}</td><td>Ablauf aus einer der Vorlagen, Pro</td></tr>
  <tr><td>{ui("PDF-Formular importieren")}</td><td>legt aus einem PDF einen Workflow mit einem Schritt an, benannt nach der Datei, inaktiv. Auch in Free möglich.</td></tr>
  <tr><td>{ui("Anwesenheitsliste")}</td><td>legt eine Anwesenheits-Station an, Pro (siehe <a href="anwesenheit.html">Anwesenheit</a>)</td></tr>
  <tr><td>{ui("Demo-Formular laden")}</td><td>legt das mitgelieferte Demo-Formular als Workflow mit lokalem Ordner als Ziel und Pflicht-Unterschrift an.
      Es gibt ein deutsches und ein englisches; das Formular wird nicht doppelt angelegt. In Free startet es inaktiv, wenn schon ein anderer Workflow aktiv ist.</td></tr>
</table>
<p><strong>Aktionen je Zeile:</strong> Wischen Sie eine Zeile nach links oder halten Sie sie gedrückt (Kontextmenü).</p>
<ul>
  <li>{ui("Löschen")} fragt zuerst nach. Der Workflow samt PDF-Vorlagen und Referenzscans wird endgültig entfernt. Die App nennt die offenen Läufe und Entwürfe,
      die mit verworfen werden. Bereits eingereihte Zustellungen bleiben erhalten.</li>
  <li>{ui("Duplizieren")} legt eine Kopie mit dem Zusatz „(Kopie)“ an, inaktiv. PDF-Vorlagen und Referenzscans werden mitkopiert, nicht geteilt.</li>
  <li>{ui("Als Ablauf")} (Pro, nicht bei Abläufen und Anwesenheitslisten) legt eine Kopie als Ablauf an („(Ablauf)“, inaktiv). Das Original bleibt unverändert.
      Hinweise zur Umwandlung zeigt die App an.</li>
</ul>
<p><strong>Bearbeiten und Reihenfolge:</strong> Der Knopf {ui("Bearbeiten")} oben links zeigt rote Löschsymbole und, ab zwei Workflows, Griffe zum Verschieben.
Ziehen Sie die Workflows in die gewünschte Reihenfolge: <strong>So erscheinen die Kacheln im Kiosk.</strong> Zentral verwaltete Workflows (aus einer
Sync-Quelle) können ihre Position beim nächsten Sync wieder verlieren, wenn die Quelle eine andere Reihenfolge vorgibt.</p>

<h2>Die Leinwand</h2>
<p>Ein Workflow ist eine Kette aus Schritten. Jeder Schritt ist ein PDF-Formular oder ein Scan. Unter jedem Schritt hängen seine Ziele.</p>
<ul>
  <li><strong>Laufstart</strong>: Eingaben, die vor dem Ausfüllen abgefragt werden (siehe unten).</li>
  <li><strong>Schritt einfügen</strong>: das <kbd>+</kbd> auf der Verbindungslinie, dann {ui("Scan-Schritt")} oder {ui("PDF-Formular-Schritt")}.
      Das <kbd>⋯</kbd>-Menü oben rechts am Schritt (oder langes Drücken) bietet {ui("Nach links verschieben")}, {ui("Nach rechts verschieben")} und {ui("Schritt löschen")}.</li>
  <li><strong>Ziele</strong>: {ui("+ Ziel")} unter einem Schritt. Ein Schritt kann an mehrere Ziele gehen, z.&nbsp;B. SharePoint und E-Mail.
      Ein Ziel antippen öffnet seine Einstellungen; ganz unten steht {ui("Ziel entfernen")}. Schneller geht es mit langem Drücken auf das Ziel.</li>
  <li><strong>Exporte</strong>: {ui("Export hinzufügen")} ergänzt ein {ui("Kombi-PDF")} (alle Schritte in einer Datei) oder einen
      Eintrag in eine {ui("SharePoint-Liste")}.</li>
  <li><strong>Workflow-Einstellungen</strong>: das Regler-Symbol oben rechts. Dort stehen Name, Kiosk-Überschrift, Hinweistexte und der Datenschutzhinweis.</li>
</ul>
<p>Hat ein Workflow mehrere Schritte, zeigt der Kiosk eine Checkliste mit {ui("Ausfüllen")} bzw. {ui("Scannen")} je Schritt und am Ende
{ui("Abschließen")}. Schritte lassen sich als optional markieren.</p>

<h3>Schritt löschen</h3>
<p>{ui("Schritt löschen")} fragt mit „<em>Name</em>“ löschen? nach. Der Schritt samt importierter PDF-Vorlage (bei Scan-Schritten: samt Referenzscan und OCR-Zonen)
wird endgültig entfernt. Die Meldung nennt außerdem, wie viele offene Läufe oder Entwürfe den Schritt noch enthalten könnten (sie werden dabei nicht verworfen),
und welche Variablen danach ins Leere zeigen: Dateinamen, Ordner und Vorlagen, die darauf verweisen, bleiben beim Senden leer.</p>

<h3>Das Ende der Kette</h3>
<p>Der letzte Knoten heißt {ui("Hochladen &amp; fertig")}. Darunter steht {ui("Danke-Bildschirm")} oder, wenn {ui("Lokale Kopie behalten")} an ist,
{ui("Behält lokale Kopie")}. Bei einem mehrphasigen Workflow heißt er {ui("Hochladen — wartet auf Abschluss")}. Ein Tipp darauf öffnet die
<a href="#workflow-einstellungen">Workflow-Einstellungen</a>.</p>

<h3>Warnungen auf der Leinwand</h3>
<p>Die Leinwand weist auf Konfigurationsfehler hin, bevor sie im Kiosk auffallen:</p>
<ul>
  <li>{ui("Auswahlliste ohne Optionen — im Kiosk lässt sich nichts auswählen: …")}: Ein Eingabefeld vom Typ Auswahlliste hat keine Antworten.
      Ist es ein Pflichtfeld, käme niemand weiter.</li>
  <li>{ui("Variablennamen müssen im gesamten Workflow eindeutig sein. Doppelt: …")}: Zwei Eingaben, Zonen oder Felder haben denselben Variablennamen.</li>
  <li>{ui("Verweise auf nicht definierte Variablen: … — in …")}: Dateiname, Unterordner oder ein anderes Template nennt eine Variable, die es nicht (mehr) gibt,
      etwa nach dem Umbenennen einer Zone oder nach {ui("PDF ersetzen …")}. Diese Teile bleiben beim Senden leer.
      Mehr dazu unter <a href="variablen.html">Variablen</a>.</li>
</ul>

<h2 id="aktivieren">Aktivieren: was die App prüft</h2>
<p>Den Schalter {ui("Aktiv")} (in der Liste und in den Workflow-Einstellungen) schaltet die App nur ein, wenn der Workflow vollständig ist.
Andernfalls zeigt sie einen Hinweis mit dem nächsten Schritt. Die Prüfungen laufen in dieser Reihenfolge, die erste Meldung gewinnt:</p>
<ol>
  <li><strong>PDF-Vorlage:</strong> Ein PDF-Formular-Schritt ohne Vorlage. „Mindestens ein PDF-Formular-Schritt hat noch keine PDF-Vorlage. Bitte zuerst auf der Leinwand eine PDF wählen.“</li>
  <li><strong>Schritte:</strong> Kein Schritt. „Dieser Workflow hat noch keine Schritte. Bitte zuerst mindestens einen Scan- oder PDF-Formular-Schritt anlegen.“</li>
  <li><strong>Zustellweg:</strong> Weder {ui("Lokale Kopie behalten")} noch ein Ziel an einem Schritt, am Kombi-PDF oder ein Listen-Export mit Spalten-Zuordnung. Gibt es noch keine Verbindung, steht der Hinweis auf
      {ui("Verbindungen")} davor.</li>
  <li><strong>E-Mail-Ziele:</strong> Jedes E-Mail-Ziel braucht einen Empfänger im Ziel oder einen Standard-Empfänger in der Verbindung. Der Empfänger im Ziel muss aus gültigen, festen Adressen bestehen,
      getrennt durch Komma, Semikolon oder Leerraum. Platzhalter sind nicht möglich. Ein E-Mail-Ersatzziel braucht einen Standard-Empfänger in seiner Verbindung, außer es übernimmt die Empfänger eines E-Mail-Hauptziels.</li>
  <li><strong>Free-Stufe:</strong> Ein Workflow mit Server-Zielen oder Listen-Export, Scan-Schritten, Foto-Anhängen, mehrphasigem Dokument, Ablauf, Anwesenheit oder mit mehr als drei Schritten lässt sich nicht aktivieren.
      Außerdem ist nur ein aktiver Workflow möglich. Die Meldung nennt den auslösenden Grund.</li>
</ol>
<ul>
  <li><strong>Schon aktiv, aber unvollständig:</strong> Entfernen Sie später das letzte Ziel, bleibt der Workflow aktiv. In den Workflow-Einstellungen steht dann eine orange Warnung mit dem fehlenden Schritt. Der Kiosk lehnt das Absenden dann ab und zeigt
      „Das Formular konnte nicht gespeichert werden: Für diesen Workflow ist kein Zustellziel eingerichtet — das Dokument wurde nicht übermittelt. Bitte wenden Sie sich an das Personal.“ Die Eingaben bleiben dabei im Formular erhalten.</li>
  <li><strong>Import und Sync:</strong> Ein aktiver Workflow, der beim Import oder Sync ohne Schritte, ohne Zustellweg oder mit einem E-Mail-Ziel ohne gültigen Empfänger ankommt, wird inaktiv gesetzt.</li>
  <li><strong>Was die App nicht prüft:</strong> ob der Server erreichbar ist, ob die Anmeldedaten stimmen, ob der Ordner existiert und ob Platzhalter auf vorhandene Variablen zeigen. Das zeigen erst der erste Versand, die Warteschlange
      und die Warnungen am Feld. Füllen Sie das Formular nach der Einrichtung einmal im Kiosk aus.</li>
</ul>

<h2>Exporte: Kombi-PDF und SharePoint-Liste</h2>
<p>Über {ui("Export hinzufügen")} unter den Schritten ergänzen Sie zwei Exporte, jeden höchstens einmal je Workflow.</p>
<ul>
  <li><strong>{ui("Kombi-PDF (alle Schritte in einer Datei)")}:</strong> Die PDFs aller Schritte eines Laufs werden zu einem Dokument zusammengeführt.
      Im Knoten {ui("Kombi-PDF")} legen Sie unter {ui("Zustellziele")} fest, wohin es geht. Jedes Ziel hat eigenen Unterordner und Dateinamen.
      Variablen aus allen Schritten stehen zur Verfügung. Der Knoten zeigt die Zahl der Ziele.</li>
  <li><strong>{ui("SharePoint-Listen-Export")} (Pro):</strong> Die Werte eines Laufs (gelesene und eingegebene) werden als eine Zeile in eine SharePoint-Liste geschrieben,
      etwa Lieferscheinnummer und Scandatum in ein Wareneingangs-Register. Schalten Sie {ui("Werte in eine SharePoint-Liste exportieren")} ein.
      Das geht erst, wenn eine SharePoint-Verbindung existiert. Dann wählen Sie den {ui("SharePoint-Konnektor")} (Verbindung), laden mit {ui("Listen laden")}
      die Listen, wählen die {ui("Liste")} und ordnen unter {ui("Spalten-Zuordnung")} (nach {ui("Spalten laden")}) jeder Spalte einen Wert zu.
      Eine Zuordnung darf Variablen, Workflow-Tokens und Datumsmuster mischen. Bei <a href="#mehrphasige-dokumente">mehrphasigen</a> Workflows legt der erste Upload die Zeile an;
      mit {ui("Eintrag beim Abschluss aktualisieren")} ändert der Abschluss dieselbe Zeile, es entstehen keine Duplikate.
      Der Knoten heißt {ui("SharePoint-Liste")}. Ein Listen-Export ist ein Server-Ziel und daher nicht Teil der Free-Stufe.</li>
</ul>
<p>Entfernen: Halten Sie den Knoten gedrückt und wählen Sie {ui("Kombi-PDF entfernen")} bzw. {ui("Listen-Export entfernen")}.</p>

<h3 id="export-details">Kombi-PDF und SharePoint-Liste: Details</h3>
<ul>
  <li><strong>Kombi-PDF:</strong> Die App fügt die fertigen PDFs aller Schritte zusammen, in der Reihenfolge des Workflows. Schritte, die übersprungen wurden, fehlen im Ergebnis. Als <code>{{stepName}}</code> gilt „Kombiniert“ (in der englischen App „Combined“).
      Ohne Ziele im Kombi-Knoten entsteht kein Kombi-PDF. Bei {ui("Lokale Kopie behalten")} legt die App zusätzlich eine Datei <code>&lt;Workflow&gt;_Combined_&lt;Zeitstempel&gt;.pdf</code> ab.</li>
  <li><strong>SharePoint-Liste, Spalten:</strong> Jede zugeordnete Spalte bekommt den aufgelösten Wert ihres Templates. Pro Spalte stellen Sie den Typ ein: {ui("Text")}, {ui("Zahl")}, {ui("Datum")} oder {ui("Ja/Nein")}.
      Spalten, deren Wert leer aufgelöst wird, schreibt die App nicht.</li>
  <li><strong>Ohne Spalten-Zuordnung</strong> passiert nichts: Der Export zählt dann weder als Zustellweg noch legt er eine Zeile an. Die App warnt, wenn keine Liste gewählt ist oder die gespeicherte Liste nicht zur
      Site der Verbindung passt. {ui("Zuordnung verwerfen")} setzt sie zurück.</li>
  <li><strong>Zeile pro Lauf:</strong> Beim normalen Absenden entsteht eine Zeile. Bei Entwürfen und mehrphasigen Workflows legt der erste Upload (Zwischenstand) die Zeile an, der Abschluss ändert sie mit
      {ui("Eintrag beim Abschluss aktualisieren")} (Standard an). Ist der Schalter aus, bleibt die Zeile nach dem Abschluss unverändert.</li>
  <li><strong>Offline:</strong> Das Update des Abschlusses wartet, bis die Zeile des Zwischenstands angelegt ist, und wird dann nachgeholt.</li>
  <li><strong>Free-Stufe:</strong> Ein Listen-Export zählt als Server-Ziel und gehört nicht zu Free.</li>
</ul>

<h2>Felder, Pflichtfelder und Feldtypen</h2>
<p>Tippen Sie auf der Leinwand auf einen PDF-Schritt. Im Schritt-Editor legen Sie fest:</p>
{fig("de", "formulare-feldtypen", "Schritt-Editor mit „Markierung im Kiosk“ und „Feldtypen“", "Im Schritt-Editor: die Markierung leerer Felder im Kiosk und je Feld der Typ (z. B. Datum mit Picker oder Zahl) sowie „Automatisch ausfüllen“.", kind="crop")}
{fig("de", "formulare-markierung", "Formular im Kiosk mit orange markierten Pflichtfeldern", "Im Kiosk sind leere Pflichtfelder orange hinterlegt. Unten zeigt die App, wie viele noch fehlen.", kind="device")}
<ul>
  <li>{ui("Pflichtfelder")}: ein Schalter je Feld. Fehlt eines, zeigt der Kiosk z.&nbsp;B. {ui("1 Pflichtfeld fehlt noch")} und springt beim Tippen dorthin.</li>
  <li>{ui("Feldtypen")}: Textfelder können Datum (mit Kalender), Zahl oder Auswahlliste sein. Der Kiosk zeigt dann die passende Eingabe statt der Tastatur.
      Mit {ui("Automatisch ausfüllen")} (ab 1.1.3) setzt der Kiosk beim ersten Öffnen Datum, Uhrzeit, Gerätename, Standort, Workflow-Name oder einen festen Text ein.
      Einzelheiten unter <a href="#feldtypen-und-vorbelegung">Feldtypen und Automatisch ausfüllen</a>.</li>
  <li>{ui("Foto-Anhänge")}: Besucher fügen Fotos hinzu (Pro); sie werden als zusätzliche Seiten an das PDF gehängt. Die Höchstzahl legen Sie fest (siehe <a href="#foto-anhaenge">Foto-Anhänge</a>).</li>
  <li>{ui("PDF ersetzen …")}: neue Fassung des Formulars hochladen. Pflichtfelder, Feldtypen und Unterschriften bleiben erhalten, solange die Feldnamen gleich bleiben.</li>
</ul>

<h2>Foto-Anhänge</h2>
<p>Im Schritt-Editor eines PDF-Formulars schalten Sie unter {ui("Foto-Anhänge")} den Schalter {ui("Foto-Anhänge erlauben")} ein. Das gehört zur Stufe Pro.
Mit {ui("Maximal n Fotos")} stellen Sie die Höchstzahl ein: <strong>1 bis 10, voreingestellt sind 3.</strong> Im Kiosk tippen Besucher auf {ui("Foto hinzufügen")}
und nehmen ein Foto mit der Kamera auf oder wählen eines aus der Fotomediathek. Die Fotos werden als zusätzliche Seiten an das fertige PDF gehängt.</p>

<h2>Unterschriften</h2>
<ul>
  <li>{ui("Unterschrift erforderlich")} einschalten und unter {ui("Unterschriftsfeld")} mit {ui("Im Formular antippen …")} das Feld wählen,
      in dem die Unterschrift erscheinen soll. Am besten legen Sie dafür im PDF ein (schreibgeschütztes) Textfeld als Platzhalter an.</li>
  <li><strong>Mehrere Unterschriften</strong> (z.&nbsp;B. Übergeber und Übernehmer): {ui("Bereiche im PDF antippen …")}. Jeder Bereich bekommt
      eine Rolle und kann Pflicht oder freiwillig sein. Bereiche verschieben Sie per Ziehen, die Größe ändern Sie an der Ecke unten rechts.</li>
  <li>Unterschrieben wird mit Finger oder Apple Pencil. Die Unterschrift wird fest ins PDF eingebettet (<a href="#unterschrift-ins-pdf">Wie die Unterschrift ins PDF kommt</a>).</li>
</ul>
{fig("de", "formulare-kiosk", "Ausgefülltes Formular im Kiosk mit Unterschriften", "Im Kiosk: Felder ausfüllen, im Dokument unterschreiben, senden.")}

<h2 id="schritt-editor">Der Schritt-Editor im Einzelnen</h2>
<p>Tippen Sie auf der Leinwand auf einen PDF-Formular-Schritt, um seinen Editor zu öffnen. Hier steht, was jede Einstellung bewirkt
und was Besucher davon im Kiosk sehen. Was erst ab Version 1.1.3 gilt, ist gekennzeichnet.</p>

<h3 id="schritt-und-vorlage">Schritt und PDF-Vorlage</h3>
<table>
  <tr><th>Einstellung</th><th>Standard</th><th>Wirkung</th></tr>
  <tr><td>{ui("Schrittname — auf der Kiosk-Checkliste angezeigt")}</td><td>leer</td>
      <td>Name des Schritts. Er steht auf der Checkliste, steht als <code>{{stepName}}</code> in Dateinamen und Ordnern zur Verfügung und ist der Titel des
          Formulars, wenn es in einer Checkliste geöffnet wird. Bei einem Workflow mit nur einem Formular zeigt der Kiosk stattdessen den Workflow-Namen
          bzw. die {ui("Kiosk-Überschrift")}.</td></tr>
  <tr><td>{ui("Anleitung — optionaler Hinweis vor dem Ausfüllen")}</td><td>leer</td>
      <td>Kurzer Text in der Zeile des Schritts auf der Checkliste (höchstens drei Zeilen sichtbar). Das Feld erscheint nur, wenn der Workflow mehrere
          Schritte hat. Bei einem einzelnen Formular öffnet der Kiosk das PDF direkt, eine Anleitung hätte keinen Ort.</td></tr>
  <tr><td>{ui("Erforderlich")}</td><td>an</td>
      <td>Nur bei mehreren Schritten. Ein erforderlicher Schritt muss erledigt sein, bevor {ui("Abschließen")} auf der Checkliste freigeschaltet wird.
          Optionale Schritte tragen die Marke {ui("Optional")}. Mindestens ein Schritt muss erledigt sein, sonst bleibt {ui("Abschließen")} gesperrt.</td></tr>
  <tr><td>{ui("Zoomen im Formular erlauben")}</td><td>an</td>
      <td>An: Besucher können das PDF bis zu vierfach vergrößern. Aus: Das PDF bleibt in der Seitenbreite, Zoomen ist gesperrt. Mehrseitige PDFs scrollen
          fortlaufend, einseitige stehen fest.</td></tr>
  <tr><td>{ui("PDF wählen …")} / {ui("PDF ersetzen …")}</td><td>—</td>
      <td>Siehe unten. Die Zeile darüber zeigt, wie viele Felder die App im PDF gefunden hat.</td></tr>
</table>
<details><summary>PDF ersetzen: was bleibt, was fällt weg</summary>
<p>{ui("PDF ersetzen …")} prüft die neue Datei zuerst. Ein passwortgeschütztes PDF oder eines ohne Seiten wird abgelehnt, die bisherige Vorlage bleibt dann unverändert.
Erst danach speichert die App die neue Vorlage und löscht die alte.</p>
<ul>
  <li><strong>Bleibt erhalten</strong>, wenn der Feldname im neuen PDF noch vorkommt: Pflichtfeld-Schalter, Feldtyp und {ui("Automatisch ausfüllen")}.
      Einträge zu Feldern, die es nicht mehr gibt, entfallen.</li>
  <li><strong>Unterschriftsfeld:</strong> Gibt es das gewählte Feld im neuen PDF nicht mehr, steht es danach auf {ui("Keines")}.</li>
  <li><strong>Unterschriften-Bereiche:</strong> Bereiche auf Seiten, die es im neuen PDF nicht mehr gibt, entfallen. Die Position auf der Seite ändert die App nicht.
      Hat sich das Seitenlayout verschoben, setzen Sie die Bereiche neu.</li>
  <li><strong>Neue Felder</strong> übernehmen ihre Einstellungen aus dem PDF (siehe <a href="#aus-dem-pdf-uebernommen">Was die App aus dem PDF übernimmt</a>).
      Felder, die schon im alten PDF standen, behalten Ihre Einstellung aus der App.</li>
  <li><strong>Warnung:</strong> Verweisen Dateiname, Unterordner oder Listen-Spalten auf Felder, die im neuen PDF fehlen, nennt die App sie in einem Hinweis.
      Diese Teile bleiben beim Senden leer.</li>
  <li>Beim allerersten Wählen einer Vorlage schlägt die App ein Unterschriftsfeld vor und setzt {ui("Unterschrift erforderlich")} auf an, wenn sie eines erkennt, sonst auf aus.
      Beim späteren Ersetzen ändert sie diesen Schalter nicht.</li>
</ul>
</details>

<h3 id="unterschrift-einstellungen">Unterschrift</h3>
<table>
  <tr><th>Einstellung</th><th>Standard</th><th>Wirkung</th></tr>
  <tr><td>{ui("Unterschrift erforderlich")}</td><td>an</td>
      <td>An: Der Kiosk zeigt einen Unterschriftsbereich, und das Formular lässt sich erst absenden, wenn unterschrieben ist. Aus: kein Unterschriftsbereich,
          sofern Sie nicht eigene Bereiche setzen.</td></tr>
  <tr><td>{ui("Unterschriftsfeld")}, {ui("Im Formular antippen …")}, {ui("Aus Liste wählen")}</td><td>{ui("Keines")}</td>
      <td>Das Rechteck dieses PDF-Feldes wird zum Unterschriftsbereich. In der Liste stehen alle Felder des PDFs mit Typ und Seite. Das Feld erscheint nicht unter
          {ui("Pflichtfelder")}, weil die Unterschrift es füllt.</td></tr>
  <tr><td>{ui("Bereiche im PDF antippen …")}</td><td>keine Bereiche</td>
      <td>Eigene Unterschriftsbereiche, auch in PDFs ohne Formularfelder. Sobald mindestens ein Bereich existiert, gelten nur diese Bereiche. {ui("Unterschrift erforderlich")}
          und {ui("Unterschriftsfeld")} werden dann ignoriert, die App zeigt dazu einen Hinweis.</td></tr>
</table>
<details><summary>Wie die App den Ort der Unterschrift bestimmt</summary>
<ol>
  <li>Gibt es eigene Bereiche, gelten sie, jeder mit seiner eigenen {ui("Pflicht")}-Einstellung.</li>
  <li>Sonst, wenn {ui("Unterschrift erforderlich")} an ist: das Rechteck des gewählten Feldes, nach innen um 2 Punkt verkleinert.</li>
  <li>Ist kein Feld gewählt oder gefunden: ein Bereich unten rechts auf der letzten Seite, 210 × 80 Punkt groß.</li>
  <li>Ist {ui("Unterschrift erforderlich")} aus und gibt es keine Bereiche: keine Unterschrift.</li>
</ol>
<p>Echte PDF-Unterschriftsfelder (aus PDF24 oder Acrobat) blendet die App im Kiosk und im fertigen PDF aus (ab 1.1.3). Ein Kreuz oder eine eigene Darstellung des Feldes
erscheint also weder unter der Unterschrift noch im Ergebnis. Lage und Name des Feldes bleiben nutzbar.</p>
</details>
<details><summary>Eigene Unterschriften-Bereiche setzen</summary>
<ul>
  <li>Tippen Sie im PDF auf die Stelle. Dort entsteht ein Bereich von höchstens 240 Punkt Breite (höchstens 42 Prozent der Seitenbreite) und 64 Punkt Höhe,
      mit dem Namen „Unterschrift 1“, „Unterschrift 2“ usw. Mehrseitige PDFs blättern Sie über die Seitenleiste.</li>
  <li>Tippen Sie einen Bereich an, um ihn auszuwählen. Dann verschieben Sie ihn durch Ziehen und ändern die Größe an der Ecke unten rechts.
      Die Mindestgröße ist 30 × 18 Punkt, der Bereich bleibt innerhalb der Seite. Tippen auf eine freie Stelle wählt ab.</li>
  <li>In der Liste unter dem PDF tragen Sie die {ui("Rolle (z.B. Übergeber)")} ein. Sie steht im Kiosk vor dem Hinweis „Zum Unterschreiben tippen“. Neue Bereiche tragen zunächst die Rolle „Unterschrift 1“ usw.; leeren Sie das Feld, steht nur der Hinweis.</li>
  <li>{ui("Pflicht")} aus: Der Bereich darf leer bleiben. Wischen Sie in der Liste nach links, um einen Bereich zu löschen.</li>
</ul>
</details>
<details id="unterschrift-ins-pdf"><summary>Was Besucher beim Unterschreiben erleben</summary>
<ul>
  <li>Im PDF steht eine Box „Zum Unterschreiben tippen“, mit Rolle davor, falls vergeben. Ein Tipp öffnet das Unterschriftsfenster.</li>
  <li>Die Zeichenfläche hat das Seitenverhältnis des Unterschriftsbereichs, begrenzt auf 1,5:1 bis 4:1 (ab 1.1.3). So fallen Unterschriften nicht zu hoch aus
      und füllen den Bereich später besser.</li>
  <li>{ui("Fertig")} ist erst aktiv, wenn die Zeichnung als Unterschrift gilt. Ein Tippen oder kurzes Wackeln genügt nicht (Mindestausdehnung 24 Punkt).
      Bei zu kleiner Zeichnung erscheint „Das ist zu wenig — bitte unterschreiben Sie im Feld.“ {ui("Löschen")} leert die Fläche, {ui("Abbrechen")} schließt das Fenster.</li>
  <li>Die fertige Unterschrift erscheint als Stempel im Bereich. Ein Tipp darauf öffnet das Fenster erneut, eine neue Unterschrift ersetzt die alte.</li>
  <li>Im fertigen PDF liegt die Unterschrift als Bild im Bereich, im Seitenverhältnis eingepasst und mittig.</li>
  <li>Fehlen Pflicht-Unterschriften, steht links neben dem Knopf unten {ui("Bitte im Formular unterschreiben")}, bei mehreren Pflichtbereichen {ui("Bitte unterschreiben (2 offen)")}.
      Ein Tipp auf {ui("Senden")} scrollt zum ersten offenen Bereich.</li>
</ul>
</details>

<h3 id="pflichtfelder-verhalten">Pflichtfelder</h3>
<p>Unter {ui("Pflichtfelder")} steht ein Schalter je Feld. Nicht aufgeführt sind das Unterschriftsfeld und Schaltflächen (Push-Buttons).
Schalten Sie nichts ein, ist alles optional. Ist das PDF schon in einem PDF-Werkzeug mit Pflichtfeldern angelegt, übernimmt die App diese beim ersten Wählen (ab 1.1.3).</p>
<table>
  <tr><th>Feldart im PDF</th><th>Gilt als ausgefüllt, wenn …</th></tr>
  <tr><td>Textfeld, Auswahlliste</td><td>nach Entfernen von Leerzeichen etwas darin steht</td></tr>
  <tr><td>Kontrollkästchen</td><td>es angehakt ist</td></tr>
  <tr><td>Optionsfeld (Gruppe)</td><td>eine Option gewählt ist</td></tr>
</table>
<details><summary>Wie der Kiosk fehlende Pflichtfelder meldet</summary>
<ul>
  <li><strong>Fußleiste:</strong> Fehlt etwas, steht unten links {ui("1 Pflichtfeld fehlt noch")} bzw. {ui("3 Pflichtfelder fehlen noch")} in Orange, darunter die Namen der ersten vier. Ein Tipp darauf scrollt
      zum ersten fehlenden Feld und umrandet es für etwa zweieinhalb Sekunden.</li>
  <li><strong>Namen für Besucher:</strong> Die App nimmt zuerst die Kurzinfo (Tooltip) des Feldes aus dem PDF. Fehlt sie, bereitet sie den Feldnamen auf:
      „txtVorname“ wird „Vorname“, „Adresse_Zeile2“ wird „Adresse Zeile 2“. Namen mit Leerzeichen bleiben, wie sie sind. Tragen Sie in Acrobat oder PDF24 eine Kurzinfo ein,
      sind die Meldungen am verständlichsten.</li>
  <li><strong>Senden-Knopf:</strong> Er ist nie gesperrt, sondern grau, solange etwas fehlt. Ein Tipp zeigt {ui("Noch nicht vollständig")} mit „Pflichtfelder: …“ (bis zu acht Namen, dann „…“)
      und „Offene Unterschriften: n“. Nach {ui("OK")} springt der Kiosk zum ersten fehlenden Feld. Fehlt nur eine Unterschrift, gibt es keine Meldung, die Ansicht scrollt direkt zum Bereich.</li>
  <li>Die Prüfung läuft etwa einmal pro Sekunde und zusätzlich nach jedem Tipp auf ein Kontrollkästchen oder Optionsfeld und nach jeder Eingabe in einem Datums-, Zahl- oder Auswahlfenster.</li>
</ul>
</details>

<h3 id="markierung-im-kiosk">Markierung im Kiosk (ab 1.1.3)</h3>
<table>
  <tr><th>Einstellung</th><th>Standard</th><th>Wirkung</th></tr>
  <tr><td>{ui("Pflichtfelder markieren")}</td><td>an</td><td>Leere Pflichtfelder sind orange hinterlegt.</td></tr>
  <tr><td>{ui("Optionale Felder markieren")}</td><td>aus</td><td>Leere optionale Felder sind blau hinterlegt.</td></tr>
</table>
<ul>
  <li>Die Markierung verschwindet, sobald das Feld ausgefüllt ist. Sie ist nur eine Anzeige und kommt nie ins fertige PDF.</li>
  <li>Nicht markiert werden: Schaltflächen, Unterschriftsfelder, ausgeblendete Felder, im PDF schreibgeschützte Felder, gesperrte Vorbelegungen und das gewählte Unterschriftsfeld.</li>
  <li>Die Einstellung gilt je Schritt. In einem Workflow mit mehreren Formularen stellen Sie sie in jedem Schritt einzeln ein.</li>
  <li>Sind beide Schalter aus, erscheint keine Markierung. Die Fußleiste mit den fehlenden Pflichtfeldern bleibt davon unberührt.</li>
</ul>

<h3 id="feldtypen-und-vorbelegung">Feldtypen und Automatisch ausfüllen</h3>
<p>Unter {ui("Feldtypen")} stehen alle Textfelder des PDFs (ohne das Unterschriftsfeld). Kontrollkästchen, Optionsfelder und Auswahllisten des PDFs haben hier keine Einstellung.</p>
<table>
  <tr><th>Feldtyp</th><th>Standard</th><th>Wirkung im Kiosk</th></tr>
  <tr><td>{ui("Freitext (Standard)")}</td><td>ja</td><td>Gewöhnliche Tastatureingabe.</td></tr>
  <tr><td>{ui("Datum (Picker)")}</td><td></td><td>Ein Tipp auf das Feld öffnet einen Kalender. Das gewählte Datum wird im Format des Feldes eingetragen, ohne Angabe <code>dd.MM.yyyy</code>
      (z.&nbsp;B. 24.12.2026). Ein anderes Format übernimmt die App nur aus dem PDF (siehe unten). Im Editor lässt es sich nicht einstellen.</td></tr>
  <tr><td>{ui("Zahl")}</td><td></td><td>Ein Tipp öffnet einen Ziffernblock. {ui("Übernehmen")} ist erst aktiv, wenn die Eingabe eine Zahl ist. Ein Komma als Dezimalzeichen
      ist erlaubt und bleibt im Feld so stehen.</td></tr>
  <tr><td>{ui("Auswahlliste")}</td><td></td><td>Ein Tipp öffnet eine Liste mit Ihren Optionen. Sie legen sie darunter fest, eine pro Zeile, die Reihenfolge gilt auch im Kiosk.
      Ohne Optionen zeigt der Kiosk „Keine Optionen konfiguriert …“ und lässt nichts wählen.</td></tr>
</table>
<p>Das <strong>Auswahllisten-Feld eines PDFs</strong> (Dropdown) öffnet ohne Einstellung dieselbe große Auswahl mit den Optionen aus dem PDF (ab 1.1.3).
Haben Sie für ein Feld einen eigenen Typ gewählt, gilt Ihre Einstellung.</p>

<p><strong>Automatisch ausfüllen (ab 1.1.3)</strong> setzt beim ersten Öffnen eines neuen Formulars einen Wert in ein <em>leeres</em> Textfeld. Bei einer Auswahlliste gibt es die Option nicht.</p>
<table>
  <tr><th>Option</th><th>Eingesetzter Wert</th></tr>
  <tr><td>{ui("Aus")}</td><td>nichts (Standard)</td></tr>
  <tr><td>{ui("Datum heute")}</td><td>das heutige Datum, bei einem Feld vom Typ Datum im Format des Feldes, sonst <code>dd.MM.yyyy</code></td></tr>
  <tr><td>{ui("Uhrzeit jetzt")}</td><td>die Uhrzeit im Format <code>HH:mm</code> (24 Stunden)</td></tr>
  <tr><td>{ui("Gerätename")}</td><td>der Gerätename aus den Kiosk-Einstellungen</td></tr>
  <tr><td>{ui("Standort des Geräts")}</td><td>der Standort aus den Kiosk-Einstellungen</td></tr>
  <tr><td>{ui("Workflow-Name")}</td><td>der Name des Workflows</td></tr>
  <tr><td>{ui("Fester Text")}</td><td>Ihr Text aus {ui("Text für das Feld")}</td></tr>
</table>
<details><summary>Regeln zum automatischen Ausfüllen</summary>
<ul>
  <li><strong>Nur beim ersten Öffnen.</strong> Ein gespeicherter Entwurf behält seine Eingaben, die Vorbelegung überschreibt nichts. Auch ein Feld, das schon einen Wert hat, bleibt unberührt.</li>
  <li><strong>Leerer Wert:</strong> Ist der Wert leer, etwa weil für {ui("Standort des Geräts")} kein Standort gepflegt ist, bleibt das Feld leer und ausfüllbar.</li>
  <li>{ui("Im Kiosk änderbar")} (Standard an, erscheint, sobald eine Vorbelegung gewählt ist): Aus sperrt das Feld, wenn ein Wert eingesetzt wurde. Bei leerem Wert
      bleibt es ausfüllbar, damit ein leeres Pflichtfeld nie unausfüllbar wird.</li>
  <li>Ein Feld, das im PDF schreibgeschützt ist, lässt sich im Kiosk nicht ändern, auch wenn {ui("Im Kiosk änderbar")} an ist.</li>
  <li>Ein gesperrtes Feld ist nicht markiert, auch nicht als Pflichtfeld.</li>
  <li>Wechseln Sie den Feldtyp auf {ui("Auswahlliste")}, entfällt die Vorbelegung des Feldes.</li>
  <li>Ein Feld ohne besonderen Typ und ohne Vorbelegung braucht keinen Eintrag. Die App legt ihn nur an, wenn etwas eingestellt ist.</li>
</ul>
</details>

<h3 id="foto-anhaenge-details">Foto-Anhänge im Einzelnen</h3>
<table>
  <tr><th>Einstellung</th><th>Standard</th><th>Wirkung</th></tr>
  <tr><td>{ui("Foto-Anhänge erlauben")}</td><td>aus</td><td>Blendet über der Fußleiste eine Leiste mit {ui("Foto hinzufügen")} ein. Sobald ein Foto da ist, zeigt ein Zähler den Stand (z.&nbsp;B. 1/3). Das Einschalten gehört zu Pro.
      Ein Workflow mit Foto-Anhängen gehört nicht zur Free-Stufe.</td></tr>
  <tr><td>{ui("Maximal 3 Fotos")}</td><td>3</td><td>Von 1 bis 10. Ist die Höchstzahl erreicht, verschwindet der Knopf.</td></tr>
</table>
<ul>
  <li>Auf einem iPad mit Kamera öffnet der Knopf die Kamera. Ohne Kamera, etwa in der Verwaltungsstation am Mac, wählt der Besucher aus der Fotomediathek.</li>
  <li>Die App verkleinert jedes Foto auf höchstens 1600 Pixel Kantenlänge und richtet es nach der Aufnahme-Ausrichtung aus. Vorschaubilder lassen sich einzeln löschen.</li>
  <li>Beim Absenden hängt die App jedes Foto als eigene A4-Seite an das PDF, nach den Formularseiten, mit der Zeile „Anhang 1 von 3“. Das Foto ist darauf eingepasst.</li>
  <li>Fotos sind kein Pflichtfeld: Es gibt keine Mindestzahl.</li>
  <li>Bei einem Entwurf werden die Fotos mit gesichert.</li>
</ul>
<div class="box"><p>Die Auswahl der Feldtypen und der Vorbelegung gilt nur für Textfelder. Kontrollkästchen und Optionsfelder bedient der Kiosk durch Antippen.</p></div>

<h2 id="aus-dem-pdf-uebernommen">Was die App aus dem PDF übernimmt (ab 1.1.3)</h2>
<p>PDF-Werkzeuge wie PDF24, Acrobat oder LibreOffice speichern Einstellungen am Feld. Die App liest sie direkt aus der PDF-Datei, führt aber kein JavaScript aus.
Sie erkennt nur die bekannten Standardaufrufe.</p>
<table>
  <tr><th>Im PDF eingestellt</th><th>Was die App daraus macht</th></tr>
  <tr><td>Feld ist als Pflicht markiert</td><td>{ui("Pflichtfelder")}-Schalter an. Ausnahme: Ist das Feld zugleich schreibgeschützt und ohne „heute“-Vorbelegung, bleibt der Schalter aus, weil niemand es füllen könnte.</td></tr>
  <tr><td>Feld ist schreibgeschützt</td><td>Der Kiosk lässt es nicht ändern und markiert es nicht.</td></tr>
  <tr><td>Datumsformat (Acrobat-Formatskript für ein reines Datum)</td><td>Feldtyp {ui("Datum (Picker)")} mit diesem Format. Formate mit Uhrzeit übernimmt die App nicht, weil der Kalender nur den Tag wählt.</td></tr>
  <tr><td>Zahlformat (Acrobat-Skript für Zahl oder Prozent)</td><td>Feldtyp {ui("Zahl")}.</td></tr>
  <tr><td>Beim Öffnen mit heutigem Datum füllen (PDF24 „Mit heutigem Datum füllen“ oder ein einfaches Dokument-Skript mit <code>util.printd</code>)</td><td>{ui("Automatisch ausfüllen")} auf {ui("Datum heute")}, Feldtyp Datum.</td></tr>
  <tr><td>Auswahlliste mit Optionen</td><td>Der Kiosk öffnet die große Auswahl mit diesen Optionen. Es gibt dafür keinen Eintrag unter {ui("Feldtypen")}.</td></tr>
</table>
<details><summary>Wann die App das übernimmt und wann nicht</summary>
<ul>
  <li>Sie liest die Einstellungen beim <strong>ersten Wählen</strong> des PDFs und beim <strong>Ersetzen</strong>, dort nur für <strong>neue</strong> Feldnamen.</li>
  <li>Felder, die Sie schon in der App eingestellt haben, überschreibt die App nie, auch nicht beim Ersetzen.</li>
  <li>Das Unterschriftsfeld bleibt außen vor.</li>
  <li>Schreibschutz und Auswahllisten liest der Kiosk bei jedem Öffnen frisch aus dem PDF. Ändern Sie sie im PDF und ersetzen die Vorlage, wirken sie sofort.</li>
  <li>Skripte mit anderer Logik, etwa berechnete Felder oder Prüfungen, führt die App nicht aus.</li>
</ul>
</details>

<h2>Eingaben beim Start und Dateinamen</h2>
<p>Tippen Sie auf {ui("Laufstart")}, um {ui("Eingaben bei Laufstart")} festzulegen, z.&nbsp;B. ein Kennzeichen oder eine Auftragsnummer.
Diese Felder werden vor dem Formular abgefragt ({ui("Bevor Sie beginnen")}). Eine {ui("Format-Maske")} prüft die Eingabe, etwa auf ein
Nummernformat. Die Werte stehen danach als Variable <code>{{var:Name}}</code> zur Verfügung.</p>
<p>Je Ziel legen Sie {ui("Unterordner")} und {ui("Dateiname")} fest. Voreingestellt ist
<code>{{workflowName}}_{{stepName}}_{{yyyy-MM-dd_HHmmss}}.pdf</code>. Verwenden Sie immer ein Zeit-Token oder eine Variable, sonst ersetzt jedes
neue Dokument das vorherige; die App warnt in diesem Fall. Variablen eignen sich gut für Ordner, z.&nbsp;B.
<code>Fahrzeuge/{{var:Kennzeichen}}</code>.</p>

<h2 id="zustellziele-im-detail">Zustellziele im Detail</h2>
<p>Unter jedem Schritt hängen seine Ziele ({ui("+ Ziel")}, im Editor unter {ui("Zustellziele")}). Jedes Ziel hat eine Verbindung, einen Unterordner, einen Dateinamen
und optional ein Ersatzziel. Mehrere Ziele liefern parallel, jedes mit eigenem Pfad und Namen.</p>
<table>
  <tr><th>Einstellung</th><th>Standard</th><th>Wirkung</th></tr>
  <tr><td>{ui("Konnektor")} (Verbindung)</td><td>die erste Verbindung; in Free der lokale Ordner</td><td>Wohin die Datei geht. Wechseln Sie bei einem aktiven Workflow in Free auf ein Server-Ziel, blockiert die App das mit einem Hinweis.
      Wechseln Sie auf eine Nicht-E-Mail-Verbindung, entfallen die E-Mail-Angaben des Ziels.</td></tr>
  <tr><td>{ui("Unterordner")}</td><td>leer</td><td>Ordner unterhalb der Basis der Verbindung. Leer = direkt in die Basis. Entfällt bei E-Mail und Webhook.</td></tr>
  <tr><td>{ui("Ordner durchsuchen")} (ab 1.1.3)</td><td>—</td><td>Nur bei SharePoint, SMB, FTP und SFTP. Zeigt die Ordner des Servers. Die Auswahl ersetzt den festen Anfang des Unterordners;
      Segmente ab dem ersten Platzhalter bleiben stehen. Aus <code>Fahrzeuge/{{var:Kennzeichen}}</code> wird mit dem gewählten Ordner <code>Archiv/Fahrzeuge</code> also
      <code>Archiv/Fahrzeuge/{{var:Kennzeichen}}</code>.</td></tr>
  <tr><td>{ui("Dateiname")}</td><td><code>{{workflowName}}_{{stepName}}_{{yyyy-MM-dd_HHmmss}}.pdf</code></td><td>Name der Datei. Bei E-Mail-Zielen trägt der Abschnitt die Überschrift {ui("Name des Anhangs")} statt {ui("Pfad und Dateiname")}, einen Unterordner gibt es dort nicht.</td></tr>
  <tr><td>{ui("Ersatzziel")}</td><td>{ui("Keines")}</td><td>Verbindung, an die dieselbe Datei geht, wenn das Hauptziel nicht klappt (siehe unten).</td></tr>
  <tr><td>{ui("Upload-Phase")}</td><td>{ui("Beide")}</td><td>Nur sichtbar bei Entwürfen oder mehrphasigen Workflows. {ui("Zwischenstand")}: das Ziel bekommt nur Zwischenstände. {ui("Abschluss")}: nur die endgültige Fassung.</td></tr>
  <tr><td>{ui("Bei erneutem Upload")}</td><td>{ui("Original überschreiben")}</td><td>Nur bei Entwürfen oder mehrphasigen Workflows. {ui("Original überschreiben")} friert Ordner und Dateiname beim ersten Upload ein, der Abschluss ersetzt dieselbe Datei.
      {ui("Versionen behalten")} löst bei jedem Upload einen neuen Namen auf.</td></tr>
  <tr><td>{ui("Ziel entfernen")} (ab 1.1.3)</td><td>—</td><td>Entfernt das Ziel samt Verbindung, Ordner, Dateiname und E-Mail-Angaben nach einer Rückfrage.</td></tr>
</table>
<h3 id="platzhalter-in-namen">Platzhalter in Ordner und Dateiname</h3>
<p>Das <kbd>+</kbd>-Menü neben dem Feld fügt Platzhalter ein. Die Vorschau unter dem Feld zeigt das Ergebnis mit dem Beispielwert 4711 für alle Variablen.</p>
<table>
  <tr><th>Platzhalter</th><th>Ergebnis</th></tr>
  <tr><td><code>{{workflowName}}</code>, <code>{{formName}}</code></td><td>Name des Workflows. Beide sind gleichwertig.</td></tr>
  <tr><td><code>{{stepName}}</code></td><td>Name des Schritts. Beim Kombi-PDF ist es der feste Name „Kombiniert“ (in der englischen App „Combined“).</td></tr>
  <tr><td><code>{{var:Name}}</code>, <code>{{field:Name}}</code></td><td>Wert einer Variablen: Start-Eingabe oder PDF-Feld mit diesem Namen. Beide Schreibweisen sind gleichwertig.</td></tr>
  <tr><td><code>{{yyyy-MM-dd}}</code>, <code>{{yyyy-MM-dd_HHmmss}}</code>, <code>{{yyyy-MM}}</code>, <code>{{HHmmss}}</code></td><td>Datum und Uhrzeit des Absendens. Jedes andere Datumsmuster in Klammern geht ebenfalls.</td></tr>
</table>
<details><summary>Was die App mit Werten und leeren Variablen macht</summary>
<ul>
  <li><strong>Unzulässige Zeichen</strong> in Werten ersetzt die App durch „-“: <code>/ \ : * ? &quot; &lt; &gt; | # % &amp; {{ }}</code> sowie Zeilenumbrüche. Der Wert „Müller &amp; Söhne“
      wird im Dateinamen zu „Müller - Söhne“. In Mail-Betreff, Mail-Text und Listen-Werten bleiben Werte unverändert.</li>
  <li><strong>Pfade:</strong> Doppelte und führende Schrägstriche entfallen. Ein Segment aus nur Punkten („..“) wird zu „-“. Ein Feldwert kann den Ordner also nicht aus der Basis herausschieben.</li>
  <li><strong>Leerer Name:</strong> Ist der aufgelöste Dateiname leer, nimmt die App den Workflow-Namen. Fehlt die Endung <code>.pdf</code>, hängt sie sie an.</li>
  <li><strong>Leere Variable:</strong> Bleibt eine Variable in Ordner oder Dateiname leer, etwa weil ein optionales Feld nicht ausgefüllt wurde, hängt die App <code>_HHmmss_</code> und die
      ersten sechs Zeichen der Lauf-Kennung an den Namen, zum Beispiel <code>_142305_1A2B3C</code>. So überschreiben sich zwei Läufe nicht.</li>
  <li><strong>Unbekannte Variable:</strong> Verweist ein Platzhalter auf einen Namen, den es nicht gibt, wird er leer ersetzt. Das Feld zeigt dazu eine orange Warnung.</li>
  <li><strong>Eingefroren:</strong> Beim Einreihen werden Datum, Ordner und Name aufgelöst. Ein späterer Zwischenstand desselben Laufs mit {ui("Original überschreiben")} verwendet denselben Namen.</li>
</ul>
</details>
<details><summary>Warnungen am Ziel</summary>
<ul>
  <li><strong>Dateiname und Unterordner enthalten weder ein Zeit-Token noch eine Variable:</strong> Jedes neue Dokument ersetzt das vorherige am Ziel. Als eindeutig gelten Variablen und Muster mit Stunde, Minute
      oder Sekunde. Ein reines Datum (<code>{{yyyy-MM-dd}}</code>) unterscheidet zwei Dokumente desselben Tages nicht.</li>
  <li><strong>{ui("Versionen behalten")} ohne eindeutiges Token:</strong> Die erneuten Uploads überschreiben sich trotzdem.</li>
  <li>Für Mail- und Webhook-Ziele gibt es die Überschreib-Warnung nicht, sie überschreiben nichts.</li>
</ul>
</details>
<h3 id="ersatzziel">Ersatzziel</h3>
<ul>
  <li><strong>Wann:</strong> Die Zustellung scheitert dauerhaft (zum Beispiel falsche Anmeldedaten, Ordner nicht vorhanden), oder sie scheitert zum dritten Mal. Bei dauerhaftem Fehler wird das Ziel sofort
      umgestellt, bei vorübergehenden Fehlern nach dem dritten Versuch. Zugestellt wird dann beim nächsten Versuch der Warteschlange.</li>
  <li><strong>Was:</strong> Dieselbe Datei geht mit demselben Ordner und Dateinamen an die Ersatz-Verbindung. Das Ersatzziel hat selbst kein Ersatzziel.</li>
  <li><strong>E-Mail:</strong> Wechselt das Ziel von Nicht-Mail auf Mail (zum Beispiel NAS auf Mail), gelten Empfänger, Betreff und Text der Ersatz-Verbindung. Bei Mail auf Mail bleiben Ihre Angaben am Ziel.
      Hat die Ersatz-Verbindung keinen Standard-Empfänger, lässt sich der Workflow nicht aktivieren, außer das Hauptziel ist eine E-Mail mit eigenem Empfänger.</li>
  <li>In der Warteschlange steht dann „… nicht erreichbar, weiter an Ersatzziel: …“.</li>
</ul>

<h2 id="eingaben-laufstart-detail">Eingaben beim Laufstart im Detail</h2>
<p>Auf der Leinwand fügen Sie am Knoten {ui("Laufstart")} mit {ui("Eingabefeld hinzufügen")} Eingaben hinzu. Der Kiosk fragt sie in einem Fenster {ui("Bevor Sie beginnen")} ab, <em>vor</em> dem Formular.
Die Werte stehen als Variablen zur Verfügung. Die App trägt sie <strong>nicht</strong> in PDF-Felder ein.</p>
<table>
  <tr><th>Einstellung</th><th>Standard</th><th>Wirkung</th></tr>
  <tr><td>{ui("Bezeichnung — dem Kiosk-Nutzer über dem Feld angezeigt")}</td><td>leer</td><td>Beschriftung im Kiosk. Bei Pflichtfeldern steht ein roter Stern dahinter.</td></tr>
  <tr><td>{ui("Variablenname — in Templates als {var:…} nutzbar")}</td><td>leer</td><td>Name der Variablen. Er muss im ganzen Workflow eindeutig sein, auch gegenüber den PDF-Feldnamen. Die Leinwand warnt bei Doppelten.</td></tr>
  <tr><td>{ui("Typ")}</td><td>{ui("Freitext")}</td><td>{ui("Freitext")}, {ui("Zahl")}, {ui("Datum (Picker)")} oder {ui("Auswahlliste")}.</td></tr>
  <tr><td>{ui("Erforderlich")}</td><td>an</td><td>Pflichtfeld: {ui("Weiter")} bleibt gesperrt, bis ein Wert da ist.</td></tr>
  <tr><td>{ui("Auswahlmöglichkeiten")}</td><td>—</td><td>Nur bei Auswahllisten, eine Option pro Zeile. Eine Auswahlliste ohne nutzbare Option zeigt der Kiosk nicht an, sie gilt dann als optional.</td></tr>
  <tr><td>{ui("Format-Maske — optional, prüft die Eingabe")}</td><td>leer</td><td>Nur bei Freitext und Zahl. <code>#</code> Ziffer, <code>A</code> Großbuchstabe, <code>a</code> beliebiger Buchstabe, <code>?</code> beliebiges Zeichen,
      <code>*</code> beliebige Folge, <code>\</code> maskiert. Beispiel <code>####</code> oder <code>PO-####</code>. Reine Ziffernmasken öffnen den Ziffernblock.
      Passt die Eingabe nicht, steht „Der Wert entspricht nicht dem erwarteten Format (####).“</td></tr>
  <tr><td>{ui("Standardwert — optional, im Kiosk vorausgefüllt")}</td><td>leer</td><td>Vorbelegung des Feldes im Kiosk.</td></tr>
  <tr><td>{ui("Hilfetext — im Kiosk unter dem Feld angezeigt")}</td><td>leer</td><td>Erklärung unter dem Feld.</td></tr>
</table>
<ul>
  <li><strong>Datum:</strong> Ein Datumsfeld ist mit dem heutigen Datum vorbelegt. Es wird als <code>yyyy-MM-dd</code> gespeichert, zum Beispiel 2026-12-24. Dieses Format stellt der Editor nicht ein.</li>
  <li><strong>Wann das Fenster erscheint:</strong> Bei jedem frischen Lauf, auch wenn alle Eingaben optional sind. Bei einem fortgesetzten Lauf mit Fortschritt nur, wenn eine Pflichteingabe noch keinen Wert hat und der Lauf noch in Bearbeitung ist. Ein gespeicherter Entwurf fragt nicht erneut.</li>
  <li><strong>Reihenfolge:</strong> Zuerst der Datenschutzhinweis (falls aktiv, nur bei frischem Lauf), dann {ui("Bevor Sie beginnen")}, dann das Formular.</li>
  <li><strong>{ui("Abbrechen")}</strong> im Fenster verwirft den unberührten Lauf und geht zum Start. Ist das Formular das automatisch geöffnete einzige aktive Formular, entfällt der Knopf,
      weil er nur im Kreis führen würde. Das gilt auch für {ui("Abbrechen")} im Datenschutzhinweis.</li>
  <li><strong>Anzeigename:</strong> Der Name des Laufs in Listen wie {ui("Dokument fortsetzen")} setzt sich aus Workflow-Name und dem Wert der Schlüssel-Variablen zusammen. Standard ist die erste definierte Variable.</li>
</ul>
<p>Wie PDF-Felder zu Variablen werden: Beim Absenden übernimmt die App alle <em>nicht leeren</em> Feldwerte in die Variablen des Laufs.
Ein nicht angehaktes einzelnes Kontrollkästchen liefert „Nein“ und gilt als nicht leer, ein angehaktes „Ja“ (hat das Kästchen im PDF einen eigenen Exportwert, etwa „Akzeptiert“, liefert es diesen). Eine Optionsfeld-Gruppe liefert den Exportwert der gewählten Option.
Eine Gruppe ohne Auswahl liefert nichts. Die Werte stehen sofort in Dateiname, Ordner, Mail-Betreff und Listen-Spalten zur Verfügung.</p>

<h2>Datenschutzhinweis</h2>
<p>Unter {ui("Workflow-Einstellungen")} › {ui("Datenschutzhinweis")} schalten Sie {ui("Datenschutzhinweis anzeigen")} ein.
{ui("Vorlage einfügen")} liefert einen Text nach Art.&nbsp;13 DSGVO mit Platzhaltern für Verantwortlichen, Zweck, Rechtsgrundlage,
Empfänger, Speicherdauer und Rechte. Passen Sie ihn an Ihr Unternehmen an; die Vorlage ist keine Rechtsberatung.</p>
<p>Der Hinweis erscheint zu Beginn jedes neuen Vorgangs mit {ui("Weiter")} und {ui("Abbrechen")}, ohne Einwilligungs-Häkchen.
In der Anwesenheitsliste erscheint er bei jedem Ankommen.</p>
{fig("de", "formulare-datenschutz", "Datenschutzhinweis im Kiosk", "Der Datenschutzhinweis vor dem Start eines Vorgangs.")}

<h2 id="workflow-einstellungen">Workflow-Einstellungen</h2>
<p>Öffnen Sie die Einstellungen mit dem Regler-Symbol oben rechts auf der Leinwand oder mit einem Tipp auf den letzten Knoten ({ui("Workflow-Einstellungen")}).
Die Bereiche von oben nach unten:</p>
<table>
  <tr><th>Bereich und Feld</th><th>Bedeutung</th></tr>
  <tr><td>{ui("Workflow")} › {ui("Workflow-Name")}</td><td>Name in Liste und Kiosk. Er steckt auch in Dateinamen (<code>{{workflowName}}</code>).</td></tr>
  <tr><td>{ui("Kiosk-Überschrift")}</td><td>optional. Ersetzt den Namen als Überschrift im Kiosk, z.&nbsp;B. „Wareneingang — Lager Nord“.</td></tr>
  <tr><td>{ui("Aktiv")}</td><td>blendet die Kachel im Kiosk ein oder aus. Beim Einschalten gelten die <a href="#aktivieren">Prüfungen</a>.</td></tr>
  <tr><td>{ui("Symbol")}</td><td>Symbol der Kachel, aus einem Raster gewählt.</td></tr>
  <tr><td>{ui("Synchronisation")}</td><td>nur bei zentral verwalteten Workflows. Siehe unten.</td></tr>
  <tr><td>{ui("Kiosk-Hinweistexte")} › {ui("Einleitung")}</td><td>Text über der Checkliste im Kiosk. Nur bei Workflows mit mehr als einem Schritt: Ein einzelnes PDF-Formular öffnet der Kiosk direkt ohne Checkliste.</td></tr>
  <tr><td>{ui("Abschlussmeldung")}</td><td>Text auf dem Danke-Bildschirm, z.&nbsp;B. „Bitte legen Sie das Original zurück in den Ordner.“ Gilt auch für ein einzelnes Formular.</td></tr>
  <tr><td>{ui("Datenschutzhinweis")}</td><td>siehe <a href="#datenschutzhinweis">Datenschutzhinweis</a>.</td></tr>
  <tr><td>{ui("Entwürfe / wieder aufnehmbare Dokumente")}</td><td>nur bei genau einem PDF-Formular-Schritt. Siehe <a href="#entwuerfe">Entwürfe</a>.</td></tr>
  <tr><td>{ui("Mehrphasig")}</td><td>siehe <a href="#mehrphasige-dokumente">Mehrphasige Dokumente</a>. Bei Abläufen gibt es diesen Bereich nicht.</td></tr>
  <tr><td>{ui("Kiosk-Verhalten")} › {ui("Lokale Kopie behalten")}</td><td>Legt zusätzlich zu jedem Ziel eine Kopie des fertigen PDFs auf dem iPad ab, in einem Ordner mit dem Namen des Workflows (Dateien-App, Auf meinem iPad ›
      FormsAutomator). Die Kopie zählt als Zustellweg: Ein Workflow, der nur dies nutzt, lässt sich aktivieren.</td></tr>
  <tr><td>{ui("Inaktivitäts-Timeout")}</td><td>0 bis 60 Minuten. Bei 0 gilt die globale Einstellung (siehe <a href="einstellungen.html">Einstellungen</a>); sonst nach dieser Zeit ohne Eingabe in diesem Workflow
      zurück zum Start.</td></tr>
</table>
<p>Bei Abläufen stehen die Texte (Info, Ende) in den Bausteinen; die Bereiche {ui("Kiosk-Hinweistexte")} und {ui("Mehrphasig")} entfallen dort.</p>

<h3>Von Synchronisation trennen</h3>
<p>Workflows, die eine Sync-Quelle verteilt, tragen den Bereich {ui("Synchronisation")}. Solange sie zentral verwaltet sind, ersetzt der nächste Abruf lokale Änderungen durch den Stand der Quelle.
Bei Workflows aus einer Datei zeigt der Bereich die {ui("Quelldatei")} und den Knopf {ui("Von Synchronisation trennen")}. Danach ist der Workflow rein lokal, und der Sync fasst ihn nicht mehr an.
Mehr dazu unter <a href="flotte.html">Mehrere iPads</a>.</p>

<h2 id="entwuerfe">Entwürfe</h2>
<p>Mit {ui("Entwürfe erlauben")} können Personen ein Formular teilweise ausfüllen, speichern und später abschließen. Das ist für persönlich genutzte iPads gedacht; an
Besucher-Kiosks lassen Sie es aus.</p>
<ul>
  <li><strong>Voraussetzung:</strong> Der Workflow besteht aus genau einem PDF-Formular-Schritt. Bei mehreren Schritten, bei Scan-Workflows und bei Abläufen fehlt der Bereich.
      Entwürfe und <a href="#mehrphasige-dokumente">Mehrphasigkeit</a> schließen sich aus: Ist der Workflow mehrphasig, ist der Schalter nicht verfügbar.</li>
</ul>
<p>Sind Entwürfe an, erscheinen vier Unteroptionen:</p>
<table>
  <tr><th>Option</th><th>Voreinstellung</th><th>Wirkung</th></tr>
  <tr><td>{ui("Beim Abschließen bestätigen lassen")}</td><td>an</td><td>Vor dem endgültigen Abschluss fragt der Kiosk {ui("Endgültig abschließen?")} mit {ui("Jetzt abschließen")} und {ui("Abbrechen")}:
      „Das Dokument wird final hochgeladen und der Entwurf entfernt. Das kann nicht rückgängig gemacht werden.“</td></tr>
  <tr><td>{ui("Beim Speichern Zwischenstand hochladen")}</td><td>aus</td><td>Speichern lädt den Zwischenstand sofort zum Ziel hoch. Jeder Zwischenstand ersetzt dieselbe Zieldatei.</td></tr>
  <tr><td>{ui("Bei Timeout automatisch hochladen")}</td><td>aus</td><td>Endet die Sitzung durch den Inaktivitäts-Timeout oder wechselt die App in den Hintergrund, wird der Stand hochgeladen, sofern etwas eingegeben wurde. Ein unberührtes Formular wird nicht versendet.</td></tr>
  <tr><td>{ui("Letzte Dokumente anzeigen")}</td><td>aus</td><td>Zeigt abgeschlossene Dokumente dieses Formulars wieder an (siehe unten). Dazu {ui("Letzte n Dokumente")}: 1 bis 50, voreingestellt 5.</td></tr>
</table>
<p><strong>Im Kiosk</strong> hat das Formular statt des einen Sendeknopfs:</p>
<ul>
  <li>Das Menü {ui("Entwurf")} mit {ui("Als Entwurf speichern")} und {ui("Zwischenstand hochladen")}. Ist {ui("Beim Speichern Zwischenstand hochladen")} an, steht stattdessen der Knopf
      {ui("Speichern &amp; hochladen")}.</li>
  <li>Den Knopf {ui("Abschließen")}: lädt die endgültige Fassung hoch und entfernt den Entwurf. Pflichtfelder und Pflicht-Unterschriften müssen dafür ausgefüllt sein.</li>
</ul>
<p>Ein Entwurf wird außerdem lokal gesichert, wenn der Inaktivitäts-Timeout abläuft oder die Person zum Start zurückkehrt. Wie lange nicht abgeschlossene Entwürfe bleiben, stellen Sie unter
<a href="einstellungen.html">Einstellungen</a> ein.</p>

<h3>Entwürfe fortsetzen und letzte Dokumente</h3>
<ul>
  <li><strong>Fortsetzen:</strong> Gespeicherte Entwürfe erscheinen im Kiosk auf dem Startbildschirm unter {ui("Dokument fortsetzen")} als Kacheln mit Name und Zeit.
      Ein Tipp öffnet den Entwurf. Dort stehen auch offene Läufe mehrphasiger Workflows. Läufe deaktivierter Workflows erscheinen erst wieder, wenn der Workflow aktiv ist.</li>
  <li><strong>Letzte Dokumente:</strong> Ist {ui("Letzte Dokumente anzeigen")} an, öffnet langes Drücken auf die Kachel des Workflows die Liste {ui("Letzte Dokumente")} mit Name und Datum.
      Die App behält nur die neuesten n abgeschlossenen Dokumente; ältere werden entfernt. Die Liste zeigt Namen und PDFs früherer Nutzer. Schalten Sie sie deshalb nur auf persönlich genutzten Geräten ein.</li>
</ul>

<h2 id="mehrphasige-dokumente">Mehrphasige Dokumente</h2>
<p>Ein mehrphasiges Dokument wird in zwei Phasen bearbeitet: erst scannen und hochladen, später (etwa nachdem das Papierdokument von Hand abgeschlossen wurde) erneut scannen und abschließen.
Die Einstellung heißt {ui("Mehrphasiges Dokument")} und gehört zur Stufe Pro.</p>
<ul>
  <li>Sie gilt für Scan- und Mehrschritt-Workflows. Bei einem Workflow aus <strong>einem einzigen PDF-Formular-Schritt</strong> lässt sie sich nicht einschalten; die App verweist auf
      {ui("Entwürfe erlauben")}. Das gilt auch umgekehrt: Bei eingeschalteten Entwürfen bleibt {ui("Mehrphasiges Dokument")} gesperrt.</li>
  <li>{ui("Offene Läufe nach n Tagen verwerfen")} (0 bis 365): Läufe, die nie abgeschlossen werden, werden nach dieser Zeit entfernt. Bei 0 steht dort
      {ui("Offene Läufe für immer behalten")}.</li>
  <li>Offene Läufe stehen im Kiosk unter {ui("Dokument fortsetzen")}. Auf der Leinwand heißt das Ende {ui("Hochladen — wartet auf Abschluss")}.</li>
  <li>Scan-Schritte bekommen die Option {ui("In der Abschlussphase erneut scannen")} (voreingestellt an).</li>
  <li>Ziele mit {ui("Original überschreiben")} ersetzen den ersten Upload durch die abgeschlossene Version.</li>
</ul>

<h2 id="kiosk-verhalten">Im Kiosk: so verhält sich ein Formular</h2>
<p>Dieser Abschnitt beschreibt ein einzelnes Formular ohne Entwurf-Funktion. Was sich mit {ui("Entwürfe erlauben")} ändert, steht unter <a href="#entwuerfe">Entwürfe</a>.</p>

<h3 id="kiosk-oeffnen">Öffnen</h3>
<ul>
  <li><strong>Kachel oder Auto-Home:</strong> Sind mehrere Workflows aktiv, wählen Besucher eine Kachel. Ist genau ein Workflow aktiv und die Einstellung {ui("Einziges aktives Formular automatisch öffnen")} an (Standard),
      öffnet der Kiosk das Formular ohne Auswahl. Dieser Zustand heißt Auto-Home.</li>
  <li><strong>Auto-Home ohne „Zurück“:</strong> Solange niemand etwas berührt hat, fehlt der Knopf {ui("Zurück")}. Der Inaktivitäts-Timer läuft erst nach der ersten Eingabe, ein unberührtes Formular fragt nie „Sind Sie noch da?“.
      Aktivieren Sie in der Verwaltung einen zweiten Workflow oder schalten die Einstellung aus, während jemand das Formular bedient, bleibt es offen und bekommt {ui("Zurück")} (ab 1.1.3). Ein unberührtes Auto-Home folgt der Änderung sofort.</li>
  <li><strong>Auto-Home und Entwürfe:</strong> Gibt es bei einem Workflow mit Entwürfen offene Entwürfe, bleibt der Startbildschirm stehen, damit sie erreichbar sind.</li>
  <li><strong>Reihenfolge beim Öffnen:</strong> 1. Datenschutzhinweis (falls aktiv), 2. {ui("Bevor Sie beginnen")} (falls Start-Eingaben), 3. das Formular.
      Lässt sich das PDF nicht laden (Vorlage fehlt oder ist unlesbar), steht „Formular konnte nicht geladen werden. Bitte wenden Sie sich an das Personal.“</li>
  <li><strong>Vorbelegung:</strong> Beim ersten Öffnen setzt die App die Werte aus {ui("Automatisch ausfüllen")} ein (ab 1.1.3).</li>
</ul>

<h3 id="kiosk-ausfuellen">Ausfüllen</h3>
<ul>
  <li><strong>Textfelder</strong> tippen Besucher direkt ins PDF. Felder mit Typ Datum, Zahl oder Auswahlliste öffnen stattdessen ihr Eingabefenster mit {ui("Übernehmen")} und {ui("Abbrechen")}.</li>
  <li><strong>Kontrollkästchen und Optionsfelder</strong> schaltet ein Tipp um.</li>
  <li><strong>Gesperrte Felder</strong> (schreibgeschützt im PDF oder gesperrte Vorbelegung) lassen sich nicht ändern.</li>
  <li>Über dem Formular steht der Titel; bei mehr als einer Seite „Seite 1 von 3“.</li>
  <li><strong>Fotos</strong> fügt die Leiste über der Fußleiste hinzu (siehe Foto-Anhänge).</li>
</ul>

<h3 id="kiosk-absenden">Absenden und Prüfung</h3>
<table>
  <tr><th>Zustand</th><th>Knopf unten rechts</th><th>Ein Tipp bewirkt</th></tr>
  <tr><td>Alles vollständig</td><td>{ui("Senden")}, bei vorhandenen Unterschriftsbereichen {ui("Jetzt absenden")}, farbig</td><td>Absenden (siehe unten)</td></tr>
  <tr><td>Pflichtfelder fehlen</td><td>derselbe Knopf, grau</td><td>Meldung {ui("Noch nicht vollständig")}, nach {ui("OK")} Sprung zum ersten fehlenden Feld</td></tr>
  <tr><td>Nur Pflicht-Unterschrift fehlt</td><td>grau, daneben „Bitte im Formular unterschreiben“</td><td>Scrollt zum ersten offenen Bereich</td></tr>
  <tr><td>Während des Sendens</td><td>Fortschrittsanzeige</td><td>nichts, auch {ui("Zurück")} ist gesperrt</td></tr>
</table>
<ul>
  <li><strong>Zusätzlicher Empfänger:</strong> Hat ein Ziel eine E-Mail-Verbindung mit der Option {ui("Nach zusätzlichem Empfänger fragen")}, fragt ein Fenster vor dem Absenden nach einer Adresse. Es bleibt leer, wenn niemand eine Kopie braucht.
      Zwischenstände fragen nie.</li>
  <li><strong>Fehler:</strong> Scheitert das Absenden, erscheint „Das Formular konnte nicht gespeichert werden: …“. Das Formular bleibt ausgefüllt und offen, die Unterschriften sind wieder sichtbar. Der Besucher kann es erneut versuchen.</li>
</ul>

<h3 id="kiosk-zurueck">Zurück, Verwerfen und Timeout</h3>
<table>
  <tr><th>Situation</th><th>Ergebnis</th></tr>
  <tr><td>{ui("Zurück")}, Formular unberührt</td><td>Sofort zum Startbildschirm. Der leere Lauf wird gelöscht.</td></tr>
  <tr><td>{ui("Zurück")}, etwas eingegeben, unterschrieben oder fotografiert (ohne Entwürfe)</td><td>Rückfrage {ui("Erfasste Dokumente verwerfen?")} mit {ui("Verwerfen")} und {ui("Abbrechen")}: „Ihre Eingaben, Unterschriften und Fotos in diesem Formular gehen verloren.“ Nach {ui("Verwerfen")} ist alles weg.</td></tr>
  <tr><td>{ui("Zurück")} mit Entwürfen</td><td>Keine Rückfrage. Die App sichert den Stand als Entwurf. Lässt er sich nicht sichern, fragt sie mit der Fehlermeldung und verwirft erst nach {ui("Verwerfen")}.</td></tr>
  <tr><td>Ruhe bis zum Timeout</td><td>Es erscheint {ui("Sind Sie noch da?")} mit „Das Formular wird in 20 Sekunden zurückgesetzt.“ Jede Berührung, auch {ui("Weiter ausfüllen")}, setzt die Uhr zurück. Läuft sie ab, geht der Kiosk zum Start. Mit Entwürfen sichert er vorher den Stand.</td></tr>
  <tr><td>Timeout ohne Entwürfe</td><td>Die Eingaben gehen verloren. Der angefangene Lauf bleibt als Rest in der Datenbank und wird nach einem Tag aufgeräumt. Niemand setzt ihn fort.</td></tr>
  <tr><td>Dasselbe nach Eingabe im Auto-Home</td><td>Nach dem Reset öffnet der Kiosk ein neues, leeres Formular.</td></tr>
</table>
<ul>
  <li><strong>Dauer:</strong> Pro Workflow {ui("Inaktivitäts-Timeout")} (1 bis 60 Minuten), bei „globale Einstellung“ der Wert aus den Einstellungen: Standard 3 Minuten, einstellbar von 1 bis 30 Minuten oder {ui("Kein Timeout (nie zurücksetzen)")}.
      Der Wert im Workflow hat Vorrang. Die Warnung selbst dauert immer 20 Sekunden.</li>
  <li><strong>Hintergrund:</strong> Wechselt die App mit einem Entwurf-Formular in den Hintergrund, sichert sie den Stand (und lädt ihn hoch, wenn {ui("Bei Timeout automatisch hochladen")} an ist und etwas eingegeben wurde).</li>
</ul>

<h3 id="kiosk-checkliste">Mehrere Schritte: die Checkliste</h3>
<ul>
  <li>Bei mehr als einem Schritt öffnet sich eine Checkliste. {ui("Ausfüllen")} öffnet das Formular als Vollbild, dort heißt der linke Knopf {ui("Abbrechen")} und der rechte {ui("Fertig")}.</li>
  <li>{ui("Fertig")} sichert die Eingaben, rendert das PDF dieses Schritts und kehrt zur Checkliste zurück. Der Schritt zeigt „Ausgefüllt — zum erneuten Ausfüllen tippen“.
      Er lässt sich erneut öffnen, die Eingaben sind noch da. Gesendet wird noch nichts. {ui("Fertig")} prüft wie {ui("Senden")}, ob Pflichtfelder und Pflicht-Unterschriften vollständig sind.</li>
  <li>Erst {ui("Abschließen")} auf der Checkliste reiht alle erledigten Schritte ein. Der Knopf ist gesperrt, bis alle erforderlichen Schritte erledigt sind und mindestens einer erledigt ist.
      Darunter steht, was noch fehlt.</li>
  <li>{ui("Zurück")} auf der Checkliste fragt {ui("Erfasste Dokumente verwerfen?")}, sobald ein Schritt erledigt ist: „Bereits gescannte oder ausgefüllte Dokumente dieses Vorgangs gehen verloren.“</li>
</ul>

<h3 id="kiosk-danke">Danke-Bildschirm</h3>
<ul>
  <li>Nach dem Absenden erscheint {ui("Vielen Dank!")}, darunter Ihre {ui("Abschlussmeldung")}, falls Sie eine eingetragen haben, und „Zurück zum Start in 5 s …“. Ein Tipp irgendwo beendet das Warten sofort.</li>
  <li>Statustext, online: „Ihr Formular wird übermittelt.“ Ohne Netz: „Ihr Formular wurde gespeichert und wird übertragen, sobald der Server wieder erreichbar ist.“
      Bei einem Workflow mit Checkliste steht „Ihre Dokumente …“.</li>
  <li>Danach geht der Kiosk zum Startbildschirm. Im Auto-Home öffnet er sofort ein neues leeres Formular.</li>
</ul>

<h2 id="nach-dem-absenden">Nach dem Absenden</h2>
<p>Beim Tippen auf {ui("Senden")} läuft diese Kette. Bricht ein Schritt ab, bleibt das Formular mit allen Eingaben offen.</p>
<ol>
  <li><strong>Zustellweg prüfen:</strong> Hat der Workflow keinen, stoppt die App, bevor etwas gespeichert wird (Meldung siehe oben).</li>
  <li><strong>Flatten:</strong> Die App rendert jede Seite in ein neues PDF, mit den eingetragenen Werten, den Unterschriften als Bild und den Foto-Seiten am Ende.
      Markierungen, Unterschrifts-Boxen und echte Unterschriftsfelder sind nicht dabei. Das Ergebnis ist flach und nicht mehr editierbar.</li>
  <li><strong>Variablen:</strong> Die nicht leeren Feldwerte werden zu Variablen des Laufs. Damit lösen sich Dateiname, Ordner, Mail-Betreff und Listen-Spalten auf.</li>
  <li><strong>Einreihen:</strong> Pro Schritt entsteht ein Auftrag mit allen Zielen des Schritts (dazu je einer für Kombi-PDF und Listen-Export). Die Datei liegt zuerst im Postausgang des Geräts, dann erst der Eintrag.
      So gibt es keinen Auftrag ohne Datei.</li>
  <li><strong>Lauf abschließen:</strong> Der Lauf gilt als erledigt, sein Arbeitsordner mit Eingaben, Unterschriften und Fotos wird gelöscht. Ausnahme: Bei einem Workflow mit Entwürfen bewahrt {ui("Letzte Dokumente anzeigen")} das fertige PDF.</li>
  <li>Danke-Bildschirm.</li>
</ol>
<details><summary>Lokale Kopie</summary>
<p>Mit {ui("Lokale Kopie behalten")} legt die App je Schritt eine Datei in einem Ordner mit dem Namen des Workflows ab. Der Name der Datei lautet <code>&lt;Workflow&gt;_&lt;Schritt&gt;_&lt;Zeitstempel&gt;.pdf</code>
(der Zeitstempel ist die Unix-Zeit in Sekunden), nicht wie das Ziel. Die Kopie entsteht beim Einreihen, unabhängig von den Zielen und ihrer Upload-Phase. Sie zählt als Zustellweg.</p>
</details>
<details><summary>Warteschlange, Wiederholung, Ersatzziel</summary>
<ul>
  <li>Die Zustellung läuft im Hintergrund. Ist das Ziel nicht erreichbar, versucht die App es weiter. Die Wartezeit wächst von etwa 30 Sekunden (verdoppelt sich je Versuch) bis höchstens eine Stunde.</li>
  <li>Hat ein Auftrag mehrere Ziele und klappt nur ein Teil, gilt er als teilweise zugestellt. Die übrigen Ziele werden weiter versucht.</li>
  <li>Dauerhafte Fehler (etwa ein gelöschter Konnektor) wiederholt die App nicht. Der Auftrag steht dann auf „fehlgeschlagen“, bis jemand eingreift. Mit einem Ersatzziel wird das Ziel sofort umgestellt, die Datei geht dann beim nächsten Versuch dorthin.</li>
  <li>Mehr dazu unter <a href="verbindungen.html#warteschlange">Warteschlange</a>.</li>
</ul>
</details>
<details><summary>Archiv</summary>
<p>Ist ein Auftrag zugestellt, verschiebt die App die Datei aus dem Postausgang ins Archiv des Geräts. Archiv und zugehörige Einträge der Warteschlange räumt sie nach der Aufbewahrungsfrist auf
(Standard 30 Tage, einstellbar in den <a href="einstellungen.html">Einstellungen</a>). Die Frist beginnt mit der Zustellung, nicht mit dem Absenden.</p>
</details>
<details><summary>Was die App wann aufräumt</summary>
<table>
  <tr><th>Was</th><th>Wann entfernt</th></tr>
  <tr><td>Angefangener Lauf ohne Entwurf</td><td>nach einem Tag ohne Änderung</td></tr>
  <tr><td>Entwurf (wartender Lauf bei Entwürfen)</td><td>nach den Tagen aus den Einstellungen, Standard 30, 0 = nie</td></tr>
  <tr><td>Offener Lauf eines mehrphasigen Workflows</td><td>nach {ui("Offene Läufe nach n Tagen verwerfen")}, sonst nie</td></tr>
  <tr><td>Abgeschlossener Lauf</td><td>nach der Archiv-Aufbewahrung; mit {ui("Letzte Dokumente anzeigen")} nach der Zahl der letzten Dokumente</td></tr>
  <tr><td>Läufe eines gelöschten Workflows</td><td>beim nächsten Aufräumen</td></tr>
</table>
<p>Läufe, auf die noch ein nicht zugestellter Auftrag zeigt, löscht die App nie.</p>
</details>

<h2 id="beispiel-workflows">Beispiel-Workflows</h2>
<p>Alle Beispiele mit erfundenen Daten. Die Einstellungen sind Vorschläge, kein Muss.</p>

<details><summary>1. Besucherformular am Empfang, ein Gerät, kostenlos</summary>
<ul>
  <li><strong>Ziel:</strong> Besucher füllen ein PDF aus und unterschreiben. Das Ergebnis liegt in der Dateien-App.</li>
  <li><strong>Einstellungen:</strong> ein PDF-Formular-Schritt; {ui("Lokale Kopie behalten")} oder ein Ziel mit dem lokalen Ordner; {ui("Unterschrift erforderlich")} an; Pflichtfelder: Name, Firma, Besuchte Person.
      Feld „Datum“ mit {ui("Datum heute")}, {ui("Im Kiosk änderbar")} aus. {ui("Pflichtfelder markieren")} an. Datenschutzhinweis an. Dateiname <code>Besuch_{{var:Name}}_{{yyyy-MM-dd_HHmmss}}.pdf</code>.</li>
  <li><strong>Im Kiosk:</strong> Nur dieser Workflow ist aktiv, also öffnet er automatisch. Besucher sehen zuerst den Datenschutzhinweis mit {ui("Weiter")}, dann das Formular mit orangen Pflichtfeldern.
      Nach dem Unterschreiben und {ui("Jetzt absenden")} erscheint der Dank, nach 5 Sekunden steht ein leeres Formular bereit.</li>
  <li><strong>Gut zu wissen:</strong> Besucher mit Namen „Müller &amp; Söhne“ landen als „Müller - Söhne“ im Dateinamen. Das Feld Name lässt sich nicht leer lassen, es ist Pflicht.</li>
</ul>
</details>
<details><summary>2. Übergabeprotokoll Fahrzeug mit zwei Unterschriften</summary>
<ul>
  <li><strong>Ziel:</strong> Übergeber und Übernehmer unterschreiben auf demselben PDF.</li>
  <li><strong>Einstellungen:</strong> Start-Eingabe „Kennzeichen“ (Typ {ui("Freitext")}, Format-Maske <code>AA-AA ###</code>; Variablenname Kennzeichen), PDF mit Feldern.
      {ui("Bereiche im PDF antippen …")}: zwei Bereiche, „Übergeber“ und „Übernehmer“, beide {ui("Pflicht")}. Ziel: SharePoint, Unterordner <code>Fahrzeuge/{{var:Kennzeichen}}</code>, Dateiname
      <code>Uebergabe_{{var:Kennzeichen}}_{{yyyy-MM-dd}}.pdf</code>. Ersatzziel: eine E-Mail-Verbindung mit Standard-Empfänger.</li>
  <li><strong>Im Kiosk:</strong> Vor dem Formular fragt „Bevor Sie beginnen“ nach dem Kennzeichen, z.&nbsp;B. XY-AB 123. Unterschreiben beide, ist der Knopf farbig.
      Fehlt eine Unterschrift, steht neben dem Knopf „Bitte unterschreiben (1 offen)“.</li>
  <li><strong>Gut zu wissen:</strong> Mit einem reinen Datum im Dateinamen würde ein zweites Protokoll für dasselbe Kennzeichen am selben Tag das erste ersetzen. Wollen Sie das nicht, nehmen Sie
      <code>{{yyyy-MM-dd_HHmmss}}</code>. Ist SharePoint nicht erreichbar, wechselt das Ziel nach dem dritten Fehlversuch (bei einem dauerhaften Fehler sofort) auf die E-Mail, die Datei geht beim nächsten Versuch raus.</li>
</ul>
</details>
<details><summary>3. Schadensmeldung mit Fotos</summary>
<ul>
  <li><strong>Einstellungen:</strong> {ui("Foto-Anhänge erlauben")} an, {ui("Maximal 3 Fotos")} auf 5 gestellt (Pro). Pflichtfelder: Auftragsnummer, Beschreibung. Feld „Auftragsnummer“ als {ui("Zahl")}.
      Feld „Erfasst von“ mit {ui("Gerätename")}. Zwei Ziele: SFTP und lokaler Ordner.</li>
  <li><strong>Im Kiosk:</strong> Die Fotoleiste zeigt zuerst nur den Knopf. Nach dem ersten Foto erscheint der Zähler 1/5 und steigt mit jedem Foto, nach dem fünften verschwindet der Knopf. Das PDF hat danach fünf zusätzliche A4-Seiten mit „Anhang 1 von 5“ usw.</li>
  <li><strong>Gut zu wissen:</strong> Die Fotos stehen nur im PDF. Als Variable gibt es sie nicht. Einen Mindestwert für Fotos gibt es nicht.</li>
</ul>
</details>
<details><summary>4. Prüfprotokoll mit Entwurf auf einem persönlichen iPad</summary>
<ul>
  <li><strong>Einstellungen:</strong> {ui("Entwürfe erlauben")} an, {ui("Beim Abschließen bestätigen lassen")} an, {ui("Bei Timeout automatisch hochladen")} aus. Pflichtfelder: Anlage, Datum.
      Feld „Datum“ mit {ui("Datum heute")} (änderbar). Ziel: SMB, Unterordner <code>Pruefungen/{{yyyy-MM}}</code>.</li>
  <li><strong>Im Kiosk:</strong> Die Person füllt halb aus, tippt {ui("Entwurf")} › {ui("Als Entwurf speichern")}, geht zurück und macht später unter {ui("Dokument fortsetzen")} weiter. Das Datum steht beim Fortsetzen unverändert da,
      die Vorbelegung überschreibt nichts. {ui("Abschließen")} verlangt alle Pflichtfelder und fragt zur Sicherheit nach.</li>
  <li><strong>Gut zu wissen:</strong> Ein Entwurf, der 30 Tage unverändert bleibt, wird verworfen, wenn Sie die Frist nicht anders gestellt haben.</li>
</ul>
</details>
<details><summary>5. Zwei Formulare in einer Checkliste mit Kombi-PDF</summary>
<ul>
  <li><strong>Einstellungen:</strong> zwei PDF-Formular-Schritte „Antrag“ und „Einverständnis“, der zweite {ui("Erforderlich")} aus. Je Schritt Ziele; zusätzlich {ui("Kombi-PDF")} mit einem Ziel.
      Einleitung auf der Checkliste: „Bitte füllen Sie den Antrag aus. Das Einverständnis ist freiwillig.“</li>
  <li><strong>Im Kiosk:</strong> Die Checkliste zeigt zwei Zeilen, die zweite mit „Optional“. Nach dem Antrag ist {ui("Abschließen")} schon aktiv. Ein Kombi-PDF enthält dann nur den Antrag.</li>
  <li><strong>Gut zu wissen:</strong> Jeder Schritt hat eigene Markierungs-Einstellungen und eigene Pflichtfelder.</li>
</ul>
</details>

<h2>Testen</h2>
<p>Für reine Formular-Workflows gibt es keinen eigenen Testlauf. Aktivieren Sie den Workflow, füllen Sie ihn einmal im Kiosk aus und
prüfen Sie das Ergebnis im Ziel, beim lokalen Ordner in der Dateien-App. Scan-Schritte und Abläufe haben eigene Testfunktionen
(siehe <a href="scannen.html#testen">Scannen</a> und <a href="ablaeufe.html#testlauf">Abläufe</a>).</p>
"""

EN = f"""
<h2>Which PDFs work</h2>
<ul>
  <li><strong>Fillable PDFs (AcroForm)</strong>, for example from Adobe Acrobat or LibreOffice. Test elaborately designed forms in the kiosk early on.</li>
  <li>A PDF <strong>without form fields</strong> can be imported, but it can only be signed, not filled in.
      See <a href="fillable-pdf.html">Make a PDF fillable</a> for how to add fields.</li>
  <li>Password-protected PDFs and PDFs without pages are rejected (see <a href="#messages-on-import">Messages on import</a>).</li>
  <li>PDFs saved with the Preview app on a Mac often lose their form fields. Use the original.</li>
</ul>
<p>Text fields, checkboxes, radio buttons and choice lists are recognized. If a field is named e.g. “Signature” or “Unterschrift”,
the app suggests it as the signature field automatically.</p>

<h2>Messages on import</h2>
<p>The app checks the file on import. If it is unusable, {ui("Import failed")} appears with one of these messages:</p>
<table>
  <tr><th>Message</th><th>Cause and remedy</th></tr>
  <tr><td>{ui("The PDF is password-protected. Please import a version without password protection.")}</td>
      <td>The PDF requires a password to open. Save a version without that password. A PDF that is only protected against copying or printing
          can still be imported and filled in.</td></tr>
  <tr><td>{ui("The PDF contains no pages.")}</td><td>The file is empty. Export the PDF again.</td></tr>
  <tr><td>{ui("The file is not a readable PDF.")}</td><td>The file is not a PDF or is damaged.</td></tr>
</table>
<p>The same check applies when you replace the template with {ui("Replace PDF…")}.</p>

<h2>PDF without form fields</h2>
<p>A PDF without form fields (no AcroForm) can be imported. The app then reports:
{ui("Note: the PDF does not contain fillable form fields (AcroForm). It can only be signed, not filled in.")}
When importing on the canvas, {ui("Open guide")} leads to <a href="fillable-pdf.html">Make a PDF fillable</a>.</p>
<ul>
  <li><strong>To fill in</strong>, the PDF needs form fields. Add them in a PDF editor and replace the template with
      {ui("Replace PDF…")}. If the document only has to be signed, the PDF works as it is.</li>
  <li><strong>Signature:</strong> The import only turns on {ui("Signature required")} if it detects a signature field in the PDF
      (a name such as “Signature” or “Unterschrift”). Otherwise the switch stays off; turn it on yourself in the step editor.</li>
  <li><strong>Position:</strong> If no signature field is chosen, the app places the signature at the bottom right of the last page.
      The area is 210 × 80 points (about 7.4 × 2.8 cm). The step editor then warns with
      {ui("No signature field chosen …")}. For an exact spot, create a read-only text field in the PDF as a placeholder
      and select it as the {ui("Signature field")}.</li>
</ul>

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

<h2>The workflow list</h2>
<p>{ui("Workflows")} in the admin area shows all workflows. Each row has an icon, the name and below it what the workflow contains:
{ui("n steps")}, for an attendance list {ui("Attendance")}, for a flow {ui("Flow · n building blocks")}. If a step comes from a newer app version,
{ui("(+n needs a newer version)")} follows. On the right is the {ui("Active")} switch: only active workflows appear in the kiosk.
Tapping the row opens the canvas.</p>
{fig("en", "workflow-neu", "Workflow list with the Add menu open", "Use “+” to create new workflows: with the assistant, as a form workflow, as a flow (also from a template), by importing a PDF or as an attendance list. The switch in each row activates the workflow.", kind="crop")}
<p>The <kbd>+</kbd> at the top right ({ui("Add")}) offers:</p>
<table>
  <tr><th>Entry</th><th>What it does</th></tr>
  <tr><td>{ui("Assistant: Set up a PDF form …")}</td><td>starts the <a href="getting-started.html#the-setup-guide">setup guide</a></td></tr>
  <tr><td>{ui("Workflow")}</td><td>creates an empty workflow “New workflow”, without steps and initially inactive. You fill it on the canvas with
      scan and PDF form steps, for example for <a href="scanning.html">scanning</a> or multi-step processes. Part of the Pro tier.</td></tr>
  <tr><td>{ui("Flow (with conditions)")}</td><td>empty flow, inactive, Pro (see <a href="flows.html">Flows</a>)</td></tr>
  <tr><td>{ui("Flow from template …")}</td><td>flow from one of the templates, Pro</td></tr>
  <tr><td>{ui("Import PDF form")}</td><td>creates a one-step workflow from a PDF, named after the file, inactive. Also possible in Free.</td></tr>
  <tr><td>{ui("Attendance list")}</td><td>creates an attendance station, Pro (see <a href="attendance.html">Attendance</a>)</td></tr>
  <tr><td>{ui("Load demo form")}</td><td>creates the bundled demo form as a workflow with the local folder as destination and a required signature.
      There is a German and an English version; the form is not created twice. In Free it starts inactive if another workflow is already active.</td></tr>
</table>
<p><strong>Actions per row:</strong> swipe a row to the left or press and hold it (context menu).</p>
<ul>
  <li>{ui("Delete")} asks first. The workflow including its PDF templates and reference scans is permanently removed. The app states how many open runs and drafts
      are discarded with it. Deliveries that are already queued are kept.</li>
  <li>{ui("Duplicate")} creates a copy with the suffix “(Copy)”, inactive. PDF templates and reference scans are copied, not shared.</li>
  <li>{ui("As flow")} (Pro, not for flows and attendance lists) creates a copy as a flow (“(Flow)”, inactive). The original stays unchanged.
      The app shows notes about the conversion.</li>
</ul>
<p><strong>Edit and order:</strong> The {ui("Edit")} button at the top left shows red delete symbols and, from two workflows on, handles for moving.
Drag the workflows into the desired order: <strong>this is how the tiles appear in the kiosk.</strong> Centrally managed workflows (from a
sync source) may lose their position again at the next sync if the source specifies a different order.</p>

<h2>The canvas</h2>
<p>A workflow is a chain of steps. Each step is a PDF form or a scan. Each step's destinations hang below it.</p>
<ul>
  <li><strong>Run start</strong>: inputs asked for before filling in (see below).</li>
  <li><strong>Insert step</strong>: the <kbd>+</kbd> on the connecting line, then {ui("Scan step")} or {ui("PDF form step")}.
      The <kbd>⋯</kbd> menu at the top right of a step (or a long press) offers {ui("Move left")}, {ui("Move right")} and {ui("Delete step")}.</li>
  <li><strong>Destinations</strong>: {ui("+ Destination")} below a step. A step can go to several destinations, e.g. SharePoint and email.
      Tapping a destination opens its settings; {ui("Remove destination")} is at the very bottom. Long-pressing the destination is quicker.</li>
  <li><strong>Exports</strong>: {ui("Add export")} adds a {ui("Combined PDF")} (all steps in one file) or an entry in a
      {ui("SharePoint list")}.</li>
  <li><strong>Workflow settings</strong>: the slider icon at the top right. Name, kiosk headline, guidance texts and the privacy notice live there.</li>
</ul>
<p>If a workflow has several steps, the kiosk shows a checklist with {ui("Fill in")} or {ui("Scan")} per step and
{ui("Complete")} at the end. Steps can be marked optional.</p>

<h3>Delete a step</h3>
<p>{ui("Delete step")} asks Delete “<em>Name</em>”? first. The step including its imported PDF template (for scan steps: including reference scan and OCR zones)
is permanently removed. The message also states how many open runs or drafts may still contain the step (they are not discarded),
and which variables will point to nothing afterwards: file names, folders and templates that refer to them stay empty when sending.</p>

<h3>The end of the chain</h3>
<p>The last node is called {ui("Upload &amp; done")}. Below it you see {ui("Thank-you screen")} or, if {ui("Keep local copy")} is on,
{ui("Keeps a local copy")}. For a multi-phase workflow it is called {ui("Upload — awaits completion")}. Tapping it opens the
<a href="#workflow-settings">workflow settings</a>.</p>

<h3>Warnings on the canvas</h3>
<p>The canvas points out configuration errors before they show up in the kiosk:</p>
<ul>
  <li>{ui("Choice list without options — nothing can be selected in the kiosk: …")}: An input field of type choice list has no answers.
      If it is required, nobody could proceed.</li>
  <li>{ui("Variable names must be unique across the workflow. Duplicated: …")}: Two inputs, zones or fields have the same variable name.</li>
  <li>{ui("References to undefined variables: … — in …")}: A file name, subfolder or other template names a variable that does not (or no longer) exist,
      for example after renaming a zone or after {ui("Replace PDF…")}. These parts stay empty when sending.
      More under <a href="variables.html">Variables</a>.</li>
</ul>

<h2 id="activate">Activating: what the app checks</h2>
<p>The app only turns on the {ui("Active")} switch (in the list and in the workflow settings) if the workflow is complete.
Otherwise it shows a note with the next step. The checks run in this order, and the first message wins:</p>
<ol>
  <li><strong>PDF template:</strong> a PDF form step without a template. “At least one PDF form step doesn’t have a PDF template yet. Please choose a PDF on the canvas first.”</li>
  <li><strong>Steps:</strong> no step. “This workflow has no steps yet. Please add at least one scan or PDF form step first.”</li>
  <li><strong>Delivery path:</strong> neither {ui("Keep local copy")} nor a destination on a step, on the combined PDF, or a list export with a column mapping. If there is no connection yet, the note about
      {ui("Connections")} comes first.</li>
  <li><strong>Email destinations:</strong> every email destination needs a recipient on the destination or a default recipient on the connection. The recipient on the destination must consist of valid, fixed addresses,
      separated by commas, semicolons or spaces. Placeholders are not possible. An email fallback destination needs a default recipient on its connection, unless it takes over the recipients of an email main destination.</li>
  <li><strong>Free tier:</strong> a workflow with server destinations or a list export, scan steps, photo attachments, a multi-phase document, a flow, attendance or more than three steps cannot be activated.
      Also, only one workflow can be active. The message names the triggering reason.</li>
</ol>
<ul>
  <li><strong>Already active but incomplete:</strong> if you later remove the last destination, the workflow stays active. The workflow settings then show an orange warning with the missing step. The kiosk then rejects submitting and shows
      “The form could not be saved: No delivery destination is set up for this workflow — the document was not submitted. Please contact the staff.” The entries stay in the form.</li>
  <li><strong>Import and sync:</strong> an active workflow that arrives through import or sync without steps, without a delivery path or with an email destination without a valid recipient is set to inactive.</li>
  <li><strong>What the app does not check:</strong> whether the server is reachable, whether the credentials are right, whether the folder exists, and whether placeholders point to existing variables. These only show up on the first send, in the queue
      and in the warnings on the field. Fill in the form once in the kiosk after setting up.</li>
</ul>

<h2>Exports: combined PDF and SharePoint list</h2>
<p>With {ui("Add export")} below the steps you add two exports, each at most once per workflow.</p>
<ul>
  <li><strong>{ui("Combined PDF (all steps in one file)")}:</strong> The PDFs of all steps of a run are merged into one document.
      In the {ui("Combined PDF")} node you set under {ui("Delivery destinations")} where it goes. Each destination has its own subfolder and file name.
      Variables from all steps are available. The node shows the number of destinations.</li>
  <li><strong>{ui("SharePoint list export")} (Pro):</strong> The values of a run (read and entered) are written as one row to a SharePoint list,
      for example delivery note number and scan date into a goods-receipt register. Turn on {ui("Export values to a SharePoint list")}.
      This only works once a SharePoint connection exists. Then choose the {ui("SharePoint connector")} (connection), load the lists with {ui("Load lists")},
      pick the {ui("List")} and, under {ui("Column mapping")} (after {ui("Load columns")}), assign a value to each column.
      A mapping may mix variables, workflow tokens and date patterns. For <a href="#multi-phase-documents">multi-phase</a> workflows the first upload creates the row;
      with {ui("Update the entry on completion")} the completion changes the same row, so there are no duplicates.
      The node is called {ui("SharePoint list")}. A list export is a server destination and therefore not part of the Free tier.</li>
</ul>
<p>To remove one, press and hold the node and choose {ui("Remove combined PDF")} or {ui("Remove list export")}.</p>

<h3 id="export-details">Combined PDF and SharePoint list: details</h3>
<ul>
  <li><strong>Combined PDF:</strong> the app merges the finished PDFs of all steps, in the workflow’s order. Steps that were skipped are missing from the result. <code>{{stepName}}</code> is “Combined” (“Kombiniert” in the German app).
      Without destinations on the combined node, no combined PDF is created. With {ui("Keep local copy")} the app additionally stores a file <code>&lt;Workflow&gt;_Combined_&lt;timestamp&gt;.pdf</code>.</li>
  <li><strong>SharePoint list, columns:</strong> each mapped column gets the resolved value of its template. You set the type per column: {ui("Text")}, {ui("Number")}, {ui("Date")} or {ui("Yes/No")}.
      Columns whose value resolves to empty are not written.</li>
  <li><strong>Without a column mapping</strong> nothing happens: the export then counts neither as a delivery path nor creates a row. The app warns if no list is chosen or the saved list does not match the
      site of the connection. {ui("Discard mapping")} resets it.</li>
  <li><strong>Row per run:</strong> with a normal submit, one row is created. With drafts and multi-phase workflows, the first upload (interim version) creates the row, and the completion changes it with
      {ui("Update the entry on completion")} (default on). With the switch off, the row stays unchanged after completion.</li>
  <li><strong>Offline:</strong> the completion update waits until the row from the interim version has been created, and is then caught up.</li>
  <li><strong>Free tier:</strong> a list export counts as a server destination and is not part of Free.</li>
</ul>

<h2>Fields, required fields and field types</h2>
<p>Tap a PDF step on the canvas. In the step editor you set:</p>
{fig("en", "formulare-feldtypen", "Step editor with “Highlighting in kiosk” and “Field types”", "In the step editor: highlighting of empty fields in the kiosk and, per field, the type (e.g. date with picker or number) and “Fill in automatically”.", kind="crop")}
{fig("en", "formulare-markierung", "Form in the kiosk with required fields highlighted in orange", "In the kiosk, empty required fields are highlighted in orange. At the bottom, the app shows how many are still missing.", kind="device")}
<ul>
  <li>{ui("Required fields")}: one switch per field. If one is missing, the kiosk shows e.g. {ui("1 required field is still missing")} and jumps there when tapped.</li>
  <li>{ui("Field types")}: text fields can be a date (with calendar), a number or a choice list. The kiosk then shows the matching input instead of the keyboard.
      With {ui("Fill in automatically")} (from 1.1.3) the kiosk enters the date, time, device name, location, workflow name or a fixed text when it is first opened.
      Details under <a href="#field-types-and-prefill">Field types and Fill in automatically</a>.</li>
  <li>{ui("Photo attachments")}: visitors add photos (Pro); they are appended to the PDF as extra pages. You set the maximum (see <a href="#photo-attachments">Photo attachments</a>).</li>
  <li>{ui("Replace PDF…")}: upload a new version of the form. Required fields, field types and signatures are kept as long as the field names stay the same.</li>
</ul>

<h2>Photo attachments</h2>
<p>In the step editor of a PDF form, turn on {ui("Allow photo attachments")} under {ui("Photo attachments")}. This is part of the Pro tier.
With {ui("Up to n photos")} you set the maximum: <strong>1 to 10, the default is 3.</strong> In the kiosk, visitors tap {ui("Add photo")}
and take a photo with the camera or choose one from the photo library. The photos are appended to the finished PDF as extra pages.</p>

<h2>Signatures</h2>
<ul>
  <li>Turn on {ui("Signature required")} and under {ui("Signature field")} use {ui("Tap in the form …")} to choose the field where the
      signature should appear. Ideally, create a (read-only) text field in the PDF as a placeholder.</li>
  <li><strong>Several signatures</strong> (e.g. transferor and recipient): {ui("Tap areas in the PDF …")}. Each area gets a role and
      can be required or optional. Drag areas to move them; resize them at the bottom right corner.</li>
  <li>People sign with a finger or Apple Pencil. The signature is embedded permanently in the PDF (<a href="#signature-in-pdf">How the signature gets into the PDF</a>).</li>
</ul>
{fig("en", "formulare-kiosk", "Filled-in form in the kiosk with signatures", "In the kiosk: fill in fields, sign in the document, send.")}

<h2 id="step-editor">The step editor in detail</h2>
<p>Tap a PDF form step on the canvas to open its editor. This section lists what each setting does and what visitors see in the kiosk.
Anything that only applies from version 1.1.3 is marked.</p>

<h3 id="step-and-template">Step and PDF template</h3>
<table>
  <tr><th>Setting</th><th>Default</th><th>Effect</th></tr>
  <tr><td>{ui("Step name — shown on the kiosk checklist")}</td><td>empty</td>
      <td>Name of the step. It appears on the checklist, is available as <code>{{stepName}}</code> in file names and folders, and is the title of the form when it opens
          from a checklist. A workflow with a single form shows the workflow name or the {ui("Kiosk headline")} instead.</td></tr>
  <tr><td>{ui("Instructions — optional note before filling in")}</td><td>empty</td>
      <td>Short text in the step row on the checklist (at most three lines visible). The field only appears when the workflow has several steps.
          A single form opens directly, so an instruction would have nowhere to show.</td></tr>
  <tr><td>{ui("Required")}</td><td>on</td>
      <td>Only with several steps. A required step must be done before {ui("Complete")} unlocks on the checklist. Optional steps carry the tag {ui("Optional")}.
          At least one step must be done, otherwise {ui("Complete")} stays locked.</td></tr>
  <tr><td>{ui("Allow zooming in the form")}</td><td>on</td>
      <td>On: visitors can zoom the PDF up to four times. Off: the PDF stays at page width and zooming is locked. Multi-page PDFs scroll continuously, single pages stay fixed.</td></tr>
  <tr><td>{ui("Choose PDF…")} / {ui("Replace PDF…")}</td><td>—</td>
      <td>See below. The row above shows how many fields the app found in the PDF.</td></tr>
</table>
<details><summary>Replacing the PDF: what stays, what goes</summary>
<p>{ui("Replace PDF…")} checks the new file first. A password-protected PDF or one without pages is rejected, and the current template stays as it is.
Only then does the app store the new template and delete the old one.</p>
<ul>
  <li><strong>Kept</strong> if the field name still exists in the new PDF: the required-field switch, field type and {ui("Fill in automatically")}.
      Entries for fields that no longer exist are dropped.</li>
  <li><strong>Signature field:</strong> if the chosen field is missing from the new PDF, it is set to {ui("None")}.</li>
  <li><strong>Signature areas:</strong> areas on pages the new PDF no longer has are dropped. The app does not change an area’s position on its page.
      If the page layout shifted, place the areas again.</li>
  <li><strong>New fields</strong> take their settings from the PDF (see <a href="#adopted-from-pdf">What the app takes from the PDF</a>).
      Fields that were already in the old PDF keep the setting you made in the app.</li>
  <li><strong>Warning:</strong> if the file name, subfolder or list columns refer to fields missing from the new PDF, the app names them in a note.
      Those parts stay empty when sending.</li>
  <li>When you choose a template for the very first time, the app proposes a signature field and sets {ui("Signature required")} to on if it recognizes one, otherwise to off.
      When you replace the PDF later, it does not touch that switch.</li>
</ul>
</details>

<h3 id="signature-settings">Signature</h3>
<table>
  <tr><th>Setting</th><th>Default</th><th>Effect</th></tr>
  <tr><td>{ui("Signature required")}</td><td>on</td>
      <td>On: the kiosk shows a signature area, and the form can only be submitted once signed. Off: no signature area, unless you set your own areas.</td></tr>
  <tr><td>{ui("Signature field")}, {ui("Tap in the form …")}, {ui("Choose from list")}</td><td>{ui("None")}</td>
      <td>The rectangle of this PDF field becomes the signature area. The list shows all fields of the PDF with type and page. The field does not appear under
          {ui("Required fields")}, because the signature fills it.</td></tr>
  <tr><td>{ui("Tap areas in the PDF …")}</td><td>no areas</td>
      <td>Your own signature areas, also in PDFs without form fields. As soon as at least one area exists, only these areas apply. {ui("Signature required")} and
          {ui("Signature field")} are then ignored, and the app shows a note.</td></tr>
</table>
<details><summary>How the app decides where the signature goes</summary>
<ol>
  <li>If there are own areas, they apply, each with its own {ui("Required")} setting.</li>
  <li>Otherwise, with {ui("Signature required")} on: the rectangle of the chosen field, shrunk by 2 points on each side.</li>
  <li>If no field is chosen or found: an area at the bottom right of the last page, 210 × 80 points.</li>
  <li>With {ui("Signature required")} off and no areas: no signature.</li>
</ol>
<p>The app hides genuine PDF signature fields (from PDF24 or Acrobat) in the kiosk and in the finished PDF (from 1.1.3). A cross or any own appearance of the field
therefore shows neither under the signature nor in the result. The field’s position and name remain usable.</p>
</details>
<details><summary>Setting your own signature areas</summary>
<ul>
  <li>Tap the spot in the PDF. An area appears there, at most 240 points wide (at most 42 percent of the page width) and 64 points high,
      named “Signature 1”, “Signature 2” and so on. Page through multi-page PDFs with the page bar.</li>
  <li>Tap an area to select it. Then drag to move it and drag the bottom-right corner to resize it.
      The minimum size is 30 × 18 points, and the area stays within the page. Tapping an empty spot deselects.</li>
  <li>In the list below the PDF, enter the {ui("Role (e.g. transferor)")}. It shows in the kiosk before the note “Tap to sign”. New areas first carry the role “Signature 1” and so on; clear the field and only the note remains.</li>
  <li>{ui("Required")} off: the area may stay empty. Swipe left in the list to delete an area.</li>
</ul>
</details>
<details id="signature-in-pdf"><summary>What visitors experience when signing</summary>
<ul>
  <li>The PDF shows a box “Tap to sign”, with the role in front if you set one. A tap opens the signature window.</li>
  <li>The drawing pad has the aspect ratio of the signature area, limited to between 1.5:1 and 4:1 (from 1.1.3). That stops signatures from coming out too tall
      and lets them fill the area better.</li>
  <li>{ui("Done")} only becomes active once the drawing counts as a signature. A tap or a short wobble is not enough (minimum extent 24 points).
      If the drawing is too small, “That is too little — please sign within the field.” appears. {ui("Delete")} clears the pad, {ui("Cancel")} closes the window.</li>
  <li>The finished signature appears as a stamp in the area. A tap on it opens the window again, and a new signature replaces the old one.</li>
  <li>In the finished PDF the signature sits in the area as an image, fitted to its aspect ratio and centered.</li>
  <li>While required signatures are missing, the text to the left of the button at the bottom reads {ui("Please sign in the form")}, or {ui("Please sign (2 remaining)")} with several required areas.
      A tap on {ui("Send")} scrolls to the first open area.</li>
</ul>
</details>

<h3 id="required-fields-behavior">Required fields</h3>
<p>Under {ui("Required fields")} there is one switch per field. The signature field and push buttons are not listed.
If you turn nothing on, everything is optional. If the PDF already has required fields set in a PDF tool, the app adopts them when you first choose it (from 1.1.3).</p>
<table>
  <tr><th>Field kind in the PDF</th><th>Counts as filled when …</th></tr>
  <tr><td>Text field, choice list</td><td>there is something in it after trimming spaces</td></tr>
  <tr><td>Checkbox</td><td>it is ticked</td></tr>
  <tr><td>Radio buttons (group)</td><td>one option is selected</td></tr>
</table>
<details><summary>How the kiosk reports missing required fields</summary>
<ul>
  <li><strong>Footer:</strong> if something is missing, {ui("1 required field is still missing")} or {ui("3 required fields are still missing")} shows at the bottom left in orange, with the names of the first four below.
      A tap scrolls to the first missing field and outlines it for about two and a half seconds.</li>
  <li><strong>Names for visitors:</strong> the app first uses the field’s tooltip from the PDF. If there is none, it tidies up the field name:
      “txtVorname” becomes “Vorname”, “Adresse_Zeile2” becomes “Adresse Zeile 2”. Names containing spaces stay as they are. If you enter a tooltip in Acrobat or PDF24,
      the messages are easiest to understand.</li>
  <li><strong>Send button:</strong> it is never locked, only grey while something is missing. A tap shows {ui("Not complete yet")} with “Required fields: …” (up to eight names, then “…”)
      and “Open signatures: n”. After {ui("OK")} the kiosk jumps to the first missing field. If only a signature is missing, there is no message and the view scrolls straight to the area.</li>
  <li>The check runs about once a second and also after every tap on a checkbox or radio button and after every entry in a date, number or choice window.</li>
</ul>
</details>

<h3 id="highlighting-in-kiosk">Highlighting in the kiosk (from 1.1.3)</h3>
<table>
  <tr><th>Setting</th><th>Default</th><th>Effect</th></tr>
  <tr><td>{ui("Highlight required fields")}</td><td>on</td><td>Empty required fields are tinted orange.</td></tr>
  <tr><td>{ui("Highlight optional fields")}</td><td>off</td><td>Empty optional fields are tinted blue.</td></tr>
</table>
<ul>
  <li>The highlight disappears as soon as the field is filled in. It is display only and never ends up in the finished PDF.</li>
  <li>Not highlighted: buttons, signature fields, hidden fields, fields that are read-only in the PDF, locked prefills and the chosen signature field.</li>
  <li>The setting applies per step. In a workflow with several forms, set it in each step separately.</li>
  <li>With both switches off, nothing is highlighted. The footer listing the missing required fields is unaffected.</li>
</ul>

<h3 id="field-types-and-prefill">Field types and Fill in automatically</h3>
<p>Under {ui("Field types")} you see all text fields of the PDF (without the signature field). Checkboxes, radio buttons and choice lists of the PDF have no setting here.</p>
<table>
  <tr><th>Field type</th><th>Default</th><th>Effect in the kiosk</th></tr>
  <tr><td>{ui("Free text (default)")}</td><td>yes</td><td>Normal keyboard entry.</td></tr>
  <tr><td>{ui("Date (picker)")}</td><td></td><td>A tap on the field opens a calendar. The chosen date is entered in the field’s format, <code>dd.MM.yyyy</code> if none is given
      (e.g. 24.12.2026). The app only takes another format from the PDF (see below). The editor has no setting for it.</td></tr>
  <tr><td>{ui("Number")}</td><td></td><td>A tap opens a number pad. {ui("Apply")} only becomes active when the entry is a number. A comma as decimal separator
      is accepted and stays in the field as typed.</td></tr>
  <tr><td>{ui("Choice list")}</td><td></td><td>A tap opens a list with your options. You define them below, one per line, and the order applies in the kiosk as well.
      With no options, the kiosk shows “No options configured …” and nothing can be chosen.</td></tr>
</table>
<p>A PDF’s own <strong>dropdown field</strong> opens the same large selection with the options from the PDF without any setting (from 1.1.3).
If you chose a type of your own for a field, your setting applies.</p>

<p><strong>Fill in automatically (from 1.1.3)</strong> puts a value into an <em>empty</em> text field when a new form is first opened. The option does not exist for a choice list.</p>
<table>
  <tr><th>Option</th><th>Value entered</th></tr>
  <tr><td>{ui("Off")}</td><td>nothing (default)</td></tr>
  <tr><td>{ui("Today's date")}</td><td>today’s date, in the field’s format for a field of type date, otherwise <code>dd.MM.yyyy</code></td></tr>
  <tr><td>{ui("Current time")}</td><td>the time in the format <code>HH:mm</code> (24 hours)</td></tr>
  <tr><td>{ui("Device name")}</td><td>the device name from the kiosk settings</td></tr>
  <tr><td>{ui("Device location")}</td><td>the location from the kiosk settings</td></tr>
  <tr><td>{ui("Workflow name")}</td><td>the name of the workflow</td></tr>
  <tr><td>{ui("Fixed text")}</td><td>your text from {ui("Text for the field")}</td></tr>
</table>
<details><summary>Rules for filling in automatically</summary>
<ul>
  <li><strong>Only on first open.</strong> A saved draft keeps its entries, and the prefill overwrites nothing. A field that already has a value stays untouched as well.</li>
  <li><strong>Empty value:</strong> if the value is empty, for example because no location is set for {ui("Device location")}, the field stays empty and can be filled in.</li>
  <li>{ui("Editable in kiosk")} (default on, shown once a prefill is chosen): off locks the field if a value was entered. With an empty value
      it stays fillable, so an empty required field can never become impossible to fill.</li>
  <li>A field that is read-only in the PDF cannot be changed in the kiosk, even if {ui("Editable in kiosk")} is on.</li>
  <li>A locked field is not highlighted, not even as a required field.</li>
  <li>If you switch the field type to {ui("Choice list")}, the field’s prefill is dropped.</li>
  <li>A field with no special type and no prefill needs no entry. The app only creates one when something is set.</li>
</ul>
</details>

<h3 id="photo-attachments-detail">Photo attachments in detail</h3>
<table>
  <tr><th>Setting</th><th>Default</th><th>Effect</th></tr>
  <tr><td>{ui("Allow photo attachments")}</td><td>off</td><td>Shows a bar above the footer with {ui("Add photo")}. As soon as there is a photo, a counter shows the count (e.g. 1/3). Turning it on is part of Pro.
      A workflow with photo attachments is not part of the Free tier.</td></tr>
  <tr><td>{ui("Up to 3 photos")}</td><td>3</td><td>From 1 to 10. Once the maximum is reached, the button disappears.</td></tr>
</table>
<ul>
  <li>On an iPad with a camera, the button opens the camera. Without a camera, for example on the management station on a Mac, the visitor picks from the photo library.</li>
  <li>The app scales each photo to at most 1600 pixels on the long edge and corrects its orientation. Thumbnails can be deleted one by one.</li>
  <li>On submit, the app appends each photo to the PDF as its own A4 page, after the form pages, with the line “Attachment 1 of 3”. The photo is fitted to the page.</li>
  <li>Photos are not a required field: there is no minimum number.</li>
  <li>With a draft, the photos are saved too.</li>
</ul>
<div class="box"><p>The choice of field types and prefill only applies to text fields. The kiosk handles checkboxes and radio buttons by tapping.</p></div>

<h2 id="adopted-from-pdf">What the app takes from the PDF (from 1.1.3)</h2>
<p>PDF tools such as PDF24, Acrobat or LibreOffice store settings on the field. The app reads them directly from the PDF file but does not run JavaScript.
It only recognizes the well-known standard calls.</p>
<table>
  <tr><th>Set in the PDF</th><th>What the app makes of it</th></tr>
  <tr><td>Field is marked required</td><td>{ui("Required fields")} switch on. Exception: if the field is also read-only and has no “today” prefill, the switch stays off, because nobody could fill it in.</td></tr>
  <tr><td>Field is read-only</td><td>The kiosk does not allow changes and does not highlight it.</td></tr>
  <tr><td>Date format (Acrobat format script for a pure date)</td><td>Field type {ui("Date (picker)")} with that format. The app does not take formats with a time, because the calendar only picks the day.</td></tr>
  <tr><td>Number format (Acrobat script for number or percent)</td><td>Field type {ui("Number")}.</td></tr>
  <tr><td>Fill with today’s date on opening (PDF24 “Fill with today’s date” or a simple document script using <code>util.printd</code>)</td><td>{ui("Fill in automatically")} set to {ui("Today's date")}, field type date.</td></tr>
  <tr><td>Choice list with options</td><td>The kiosk opens the large selection with these options. There is no entry for it under {ui("Field types")}.</td></tr>
</table>
<details><summary>When the app takes this over and when not</summary>
<ul>
  <li>It reads the settings when you <strong>first choose</strong> the PDF and when you <strong>replace</strong> it, the latter only for <strong>new</strong> field names.</li>
  <li>Fields you have already set up in the app are never overwritten, not even when replacing.</li>
  <li>The signature field is left out.</li>
  <li>The kiosk reads read-only status and choice lists fresh from the PDF every time it opens. If you change them in the PDF and replace the template, they take effect at once.</li>
  <li>Scripts with other logic, such as calculated fields or validations, are not run by the app.</li>
</ul>
</details>

<h2>Inputs at start and file names</h2>
<p>Tap {ui("Run start")} to define {ui("Inputs at run start")}, e.g. a licence plate or an order number. These fields are asked
before the form ({ui("Before you start")}). A {ui("Format mask")} validates the entry, for example against a number format.
The values are then available as the variable <code>{{var:Name}}</code>.</p>
<p>Per destination you set {ui("Subfolder")} and {ui("File name")}. The default is
<code>{{workflowName}}_{{stepName}}_{{yyyy-MM-dd_HHmmss}}.pdf</code>. Always use a time token or a variable, otherwise each new document
replaces the previous one; the app warns you in that case. Variables work well for folders, e.g.
<code>Vehicles/{{var:LicensePlate}}</code>.</p>

<h2 id="destinations-in-detail">Delivery destinations in detail</h2>
<p>A step’s destinations hang below it ({ui("+ Destination")}, in the editor under {ui("Delivery destinations")}). Each destination has a connection, a subfolder, a file name
and optionally a fallback destination. Several destinations deliver in parallel, each with its own path and name.</p>
<table>
  <tr><th>Setting</th><th>Default</th><th>Effect</th></tr>
  <tr><td>{ui("Connector")} (connection)</td><td>the first connection; in Free the local folder</td><td>Where the file goes. If you switch an active workflow to a server destination in Free, the app blocks it with a note.
      If you switch to a non-email connection, the destination’s email details are dropped.</td></tr>
  <tr><td>{ui("Subfolder")}</td><td>empty</td><td>Folder below the connection’s base. Empty means straight into the base. Not available for email and webhook.</td></tr>
  <tr><td>{ui("Browse folders")} (from 1.1.3)</td><td>—</td><td>Only for SharePoint, SMB, FTP and SFTP. Shows the server’s folders. The choice replaces the fixed start of the subfolder;
      segments from the first placeholder onward stay. With the chosen folder <code>Archiv/Fahrzeuge</code>, <code>Fahrzeuge/{{var:Kennzeichen}}</code> becomes
      <code>Archiv/Fahrzeuge/{{var:Kennzeichen}}</code>.</td></tr>
  <tr><td>{ui("File name")}</td><td><code>{{workflowName}}_{{stepName}}_{{yyyy-MM-dd_HHmmss}}.pdf</code></td><td>Name of the file. For email destinations the section is headed {ui("Attachment name")} instead of {ui("Path and file name")}, and there is no subfolder.</td></tr>
  <tr><td>{ui("Fallback destination")}</td><td>{ui("None")}</td><td>Connection that receives the same file if the main destination fails (see below).</td></tr>
  <tr><td>{ui("Upload phase")}</td><td>{ui("Both")}</td><td>Only visible with drafts or multi-phase workflows. {ui("Interim")}: the destination only gets interim versions. {ui("Final")}: only the final version.</td></tr>
  <tr><td>{ui("On re-upload")}</td><td>{ui("Overwrite original")}</td><td>Only with drafts or multi-phase workflows. {ui("Overwrite original")} freezes folder and file name at the first upload, so the completion replaces the same file.
      {ui("Keep versions")} resolves a new name on every upload.</td></tr>
  <tr><td>{ui("Remove destination")} (from 1.1.3)</td><td>—</td><td>Removes the destination with its connection, folder, file name and email details after a confirmation.</td></tr>
</table>
<h3 id="placeholders-in-names">Placeholders in folder and file name</h3>
<p>The <kbd>+</kbd> menu next to the field inserts placeholders. The preview below the field shows the result with the sample value 4711 for all variables.</p>
<table>
  <tr><th>Placeholder</th><th>Result</th></tr>
  <tr><td><code>{{workflowName}}</code>, <code>{{formName}}</code></td><td>Name of the workflow. Both are equivalent.</td></tr>
  <tr><td><code>{{stepName}}</code></td><td>Name of the step. For the combined PDF it is the fixed name “Combined” (“Kombiniert” in the German app).</td></tr>
  <tr><td><code>{{var:Name}}</code>, <code>{{field:Name}}</code></td><td>Value of a variable: a start input or a PDF field of that name. Both spellings are equivalent.</td></tr>
  <tr><td><code>{{yyyy-MM-dd}}</code>, <code>{{yyyy-MM-dd_HHmmss}}</code>, <code>{{yyyy-MM}}</code>, <code>{{HHmmss}}</code></td><td>Date and time of submission. Any other date pattern in braces works as well.</td></tr>
</table>
<details><summary>What the app does with values and empty variables</summary>
<ul>
  <li><strong>Disallowed characters</strong> in values are replaced with “-”: <code>/ \ : * ? &quot; &lt; &gt; | # % &amp; {{ }}</code> and line breaks. The value “Müller &amp; Söhne”
      becomes “Müller - Söhne” in the file name. In email subject, email body and list values, values stay unchanged.</li>
  <li><strong>Paths:</strong> duplicate and leading slashes are dropped. A segment made only of dots (“..”) becomes “-”. A field value therefore cannot push the folder out of the base.</li>
  <li><strong>Empty name:</strong> if the resolved file name is empty, the app uses the workflow name. If the <code>.pdf</code> extension is missing, it appends it.</li>
  <li><strong>Empty variable:</strong> if a variable in folder or file name stays empty, for example because an optional field was not filled in, the app appends <code>_HHmmss_</code> and the
      first six characters of the run ID to the name, for example <code>_142305_1A2B3C</code>. That way two runs do not overwrite each other.</li>
  <li><strong>Unknown variable:</strong> if a placeholder points to a name that does not exist, it is replaced with nothing. The field shows an orange warning for this.</li>
  <li><strong>Frozen:</strong> date, folder and name are resolved when the document is queued. A later interim version of the same run with {ui("Overwrite original")} uses the same name.</li>
</ul>
</details>
<details><summary>Warnings at the destination</summary>
<ul>
  <li><strong>File name and subfolder contain neither a time token nor a variable:</strong> every new document replaces the previous one at the destination. Variables and patterns with hour, minute
      or second count as unique. A plain date (<code>{{yyyy-MM-dd}}</code>) does not tell two documents of the same day apart.</li>
  <li><strong>{ui("Keep versions")} without a unique token:</strong> the repeated uploads overwrite each other all the same.</li>
  <li>Email and webhook destinations do not get the overwrite warning, because they overwrite nothing.</li>
</ul>
</details>
<h3 id="fallback-destination">Fallback destination</h3>
<ul>
  <li><strong>When:</strong> delivery fails permanently (for example wrong credentials, folder does not exist), or it fails for the third time. For a permanent error the destination is switched
      at once, for temporary errors after the third attempt. The file is then delivered at the queue’s next attempt.</li>
  <li><strong>What:</strong> the same file goes to the fallback connection with the same folder and file name. The fallback destination has no fallback of its own.</li>
  <li><strong>Email:</strong> if the destination switches from non-mail to mail (for example NAS to mail), the recipients, subject and text of the fallback connection apply. For mail to mail, your details on the destination stay.
      If the fallback connection has no default recipient, the workflow cannot be activated, unless the main destination is an email with its own recipient.</li>
  <li>The queue then shows “… not reachable, continuing to fallback destination: …”.</li>
</ul>

<h2 id="run-start-inputs-detail">Inputs at run start in detail</h2>
<p>On the canvas, add inputs at the {ui("Run start")} node with {ui("Add input field")}. The kiosk asks for them in a window {ui("Before you start")}, <em>before</em> the form.
The values are available as variables. The app does <strong>not</strong> enter them into PDF fields.</p>
<table>
  <tr><th>Setting</th><th>Default</th><th>Effect</th></tr>
  <tr><td>{ui("Label — shown to the kiosk user above the field")}</td><td>empty</td><td>Caption in the kiosk. For required fields a red asterisk follows.</td></tr>
  <tr><td>{ui("Variable name — used in templates as {var:…}")}</td><td>empty</td><td>Name of the variable. It must be unique across the whole workflow, including the PDF field names. The canvas warns about duplicates.</td></tr>
  <tr><td>{ui("Type")}</td><td>{ui("Free text")}</td><td>{ui("Free text")}, {ui("Number")}, {ui("Date (picker)")} or {ui("Choice list")}.</td></tr>
  <tr><td>{ui("Required")}</td><td>on</td><td>Required field: {ui("Next")} stays locked until there is a value.</td></tr>
  <tr><td>{ui("Choices")}</td><td>—</td><td>Only for choice lists, one option per line. The kiosk does not show a choice list without a usable option; it then counts as optional.</td></tr>
  <tr><td>{ui("Format mask — optional, validates the entry")}</td><td>empty</td><td>Only for free text and number. <code>#</code> digit, <code>A</code> uppercase letter, <code>a</code> any letter, <code>?</code> any character,
      <code>*</code> any run, <code>\</code> escapes. Example <code>####</code> or <code>PO-####</code>. Pure digit masks open the number pad.
      If the entry does not fit, “The value does not match the expected format (####).” appears.</td></tr>
  <tr><td>{ui("Default value — optional, prefilled in the kiosk")}</td><td>empty</td><td>Prefill of the field in the kiosk.</td></tr>
  <tr><td>{ui("Help text — shown below the field in the kiosk")}</td><td>empty</td><td>Explanation below the field.</td></tr>
</table>
<ul>
  <li><strong>Date:</strong> a date field is prefilled with today’s date. It is stored as <code>yyyy-MM-dd</code>, for example 2026-12-24. The editor has no setting for this format.</li>
  <li><strong>When the window appears:</strong> on every fresh run, even if all inputs are optional. On a resumed run with progress, only if a required input still has no value and the run is still in progress. A saved draft does not ask again.</li>
  <li><strong>Order:</strong> first the privacy notice (if active, only on a fresh run), then {ui("Before you start")}, then the form.</li>
  <li><strong>{ui("Cancel")}</strong> in the window discards the untouched run and returns to the start. If the form is the automatically opened only active form, the button is hidden,
      because it would only lead in a circle. The same applies to {ui("Cancel")} in the privacy notice.</li>
  <li><strong>Display name:</strong> the run’s name in lists such as {ui("Continue document")} is made of the workflow name and the value of the key variable. The default is the first defined variable.</li>
</ul>
<p>How PDF fields become variables: on submit, the app copies all <em>non-empty</em> field values into the run’s variables.
A single checkbox that is not ticked yields “Nein” and counts as non-empty, a ticked one yields “Ja” (if the checkbox has its own export value in the PDF, such as “Accepted”, it yields that). A radio group yields the export value of the selected option.
A group with no selection yields nothing. The values are immediately available in file name, folder, email subject and list columns.</p>

<h2>Privacy notice</h2>
<p>Under {ui("Workflow settings")} › {ui("Privacy notice")} turn on {ui("Show privacy notice")}.
{ui("Insert template")} provides a text in line with Art.&nbsp;13 GDPR with placeholders for controller, purpose, legal basis,
recipients, storage period and rights. Adapt it to your company; the template is not legal advice.</p>
<p>The notice appears at the start of every new process with {ui("Next")} and {ui("Cancel")}, without a consent checkbox.
In an attendance list it appears at every check-in.</p>
{fig("en", "formulare-datenschutz", "Privacy notice in the kiosk", "The privacy notice before a process starts.")}

<h2 id="workflow-settings">Workflow settings</h2>
<p>Open the settings with the slider icon at the top right of the canvas or by tapping the last node ({ui("Workflow settings")}).
The sections from top to bottom:</p>
<table>
  <tr><th>Section and field</th><th>Meaning</th></tr>
  <tr><td>{ui("Workflow")} › {ui("Workflow name")}</td><td>Name in the list and kiosk. It is also part of file names (<code>{{workflowName}}</code>).</td></tr>
  <tr><td>{ui("Kiosk headline")}</td><td>optional. Replaces the name as the headline in the kiosk, e.g. “Goods receipt — North warehouse”.</td></tr>
  <tr><td>{ui("Active")}</td><td>shows or hides the tile in the kiosk. Turning it on triggers the <a href="#activate">checks</a>.</td></tr>
  <tr><td>{ui("Icon")}</td><td>icon of the tile, chosen from a grid.</td></tr>
  <tr><td>{ui("Synchronization")}</td><td>only for centrally managed workflows. See below.</td></tr>
  <tr><td>{ui("Kiosk guidance texts")} › {ui("Introduction")}</td><td>text above the checklist in the kiosk. Only for workflows with more than one step: the kiosk opens a single PDF form directly, without a checklist.</td></tr>
  <tr><td>{ui("Completion message")}</td><td>text on the thank-you screen, e.g. “Please put the original back into the folder.” Also applies to a single form.</td></tr>
  <tr><td>{ui("Privacy notice")}</td><td>see <a href="#privacy-notice">Privacy notice</a>.</td></tr>
  <tr><td>{ui("Drafts / resumable documents")}</td><td>only for exactly one PDF form step. See <a href="#drafts">Drafts</a>.</td></tr>
  <tr><td>{ui("Multi-phase")}</td><td>see <a href="#multi-phase-documents">Multi-phase documents</a>. Flows do not have this section.</td></tr>
  <tr><td>{ui("Kiosk behavior")} › {ui("Keep local copy")}</td><td>In addition to each destination, stores a copy of the finished PDF on the iPad, in a folder named after the workflow (Files app, On My iPad ›
      FormsAutomator). The copy counts as a delivery path: a workflow that uses only this can be activated.</td></tr>
  <tr><td>{ui("Inactivity timeout")}</td><td>0 to 60 minutes. At 0 the global setting applies (see <a href="settings.html">Settings</a>); otherwise, after this time without input in this workflow,
      the kiosk returns to the start.</td></tr>
</table>
<p>For flows, the texts (Info, End) live in the blocks; the sections {ui("Kiosk guidance texts")} and {ui("Multi-phase")} do not apply there.</p>

<h3>Detach from sync</h3>
<p>Workflows distributed by a sync source carry the {ui("Synchronization")} section. As long as they are centrally managed, the next fetch replaces local changes with the source's state.
For workflows from a file, the section shows the {ui("Source file")} and the button {ui("Detach from sync")}. Afterwards the workflow is purely local and sync no longer touches it.
More under <a href="fleet.html">Multiple iPads</a>.</p>

<h2 id="drafts">Drafts</h2>
<p>With {ui("Allow drafts")} people can partially fill in a form, save it and complete it later. This is meant for personally used iPads; leave it off on
visitor kiosks.</p>
<ul>
  <li><strong>Prerequisite:</strong> The workflow consists of exactly one PDF form step. With several steps, scan workflows and flows the section is missing.
      Drafts and <a href="#multi-phase-documents">multi-phase</a> are mutually exclusive: if the workflow is multi-phase, the switch is not available.</li>
</ul>
<p>When drafts are on, four sub-options appear:</p>
<table>
  <tr><th>Option</th><th>Default</th><th>Effect</th></tr>
  <tr><td>{ui("Confirm before completing")}</td><td>on</td><td>Before the final completion the kiosk asks {ui("Complete permanently?")} with {ui("Complete now")} and {ui("Cancel")}:
      “The document is uploaded as the final version and the draft is removed. This cannot be undone.”</td></tr>
  <tr><td>{ui("Upload interim version on save")}</td><td>off</td><td>Saving uploads the interim version to the destination right away. Each interim version replaces the same destination file.</td></tr>
  <tr><td>{ui("Upload automatically on timeout")}</td><td>off</td><td>If the session ends through the inactivity timeout or the app moves to the background, the current state is uploaded, provided something was entered. An untouched form is not sent.</td></tr>
  <tr><td>{ui("Show recent documents")}</td><td>off</td><td>Shows completed documents of this form again (see below). Plus {ui("Last n documents")}: 1 to 50, default 5.</td></tr>
</table>
<p><strong>In the kiosk</strong> the form has, instead of the single send button:</p>
<ul>
  <li>The {ui("Draft")} menu with {ui("Save as draft")} and {ui("Upload interim version")}. If {ui("Upload interim version on save")} is on, the button
      {ui("Save &amp; upload")} appears instead.</li>
  <li>The {ui("Complete")} button: uploads the final version and removes the draft. Required fields and required signatures must be filled in for this.</li>
</ul>
<p>A draft is also backed up locally when the inactivity timeout runs out or the person returns to the start. How long unfinished drafts are kept is set under
<a href="settings.html">Settings</a>.</p>

<h3>Resume drafts and recent documents</h3>
<ul>
  <li><strong>Resume:</strong> Saved drafts appear on the kiosk start screen under {ui("Continue document")} as tiles with name and time.
      A tap opens the draft. Open runs of multi-phase workflows are listed there too. Runs of deactivated workflows only reappear once the workflow is active again.</li>
  <li><strong>Recent documents:</strong> If {ui("Show recent documents")} is on, pressing and holding the workflow's tile opens the {ui("Recent documents")} list with name and date.
      The app keeps only the newest n completed documents; older ones are removed. The list shows names and PDFs of earlier users, so turn it on only on personally used devices.</li>
</ul>

<h2 id="multi-phase-documents">Multi-phase documents</h2>
<p>A multi-phase document is processed in two phases: first scan and upload, later (for example after the paper document was completed by hand) scan again and complete.
The setting is called {ui("Multi-phase document")} and is part of the Pro tier.</p>
<ul>
  <li>It applies to scan and multi-step workflows. For a workflow of <strong>a single PDF form step</strong> it cannot be turned on; the app points to
      {ui("Allow drafts")}. The reverse also holds: while drafts are on, {ui("Multi-phase document")} stays locked.</li>
  <li>{ui("Discard open runs after n days")} (0 to 365): runs that are never completed are removed after this time. At 0 it reads
      {ui("Keep open runs forever")}.</li>
  <li>Open runs appear in the kiosk under {ui("Continue document")}. On the canvas the end is called {ui("Upload — awaits completion")}.</li>
  <li>Scan steps get the option {ui("Re-scan in completion phase")} (on by default).</li>
  <li>Destinations set to {ui("Overwrite original")} replace the first upload with the completed version.</li>
</ul>

<h2 id="kiosk-behavior">In the kiosk: how a form behaves</h2>
<p>This section describes a single form without the draft feature. What changes with {ui("Allow drafts")} is under <a href="#drafts">Drafts</a>.</p>

<h3 id="kiosk-opening">Opening</h3>
<ul>
  <li><strong>Tile or auto-home:</strong> if several workflows are active, visitors choose a tile. If exactly one workflow is active and the setting {ui("Automatically open the only active form")} is on (default),
      the kiosk opens the form without a selection. This state is called auto-home.</li>
  <li><strong>Auto-home has no “Back”:</strong> as long as nobody has touched anything, the {ui("Back")} button is missing. The inactivity timer only starts after the first entry; an untouched form never asks “Are you still there?”.
      If you activate a second workflow in the admin area or turn the setting off while someone is using the form, it stays open and gets {ui("Back")} (from 1.1.3). An untouched auto-home follows the change at once.</li>
  <li><strong>Auto-home and drafts:</strong> if a workflow with drafts has open drafts, the start screen stays, so they remain reachable.</li>
  <li><strong>Order on opening:</strong> 1. privacy notice (if active), 2. {ui("Before you start")} (if there are start inputs), 3. the form.
      If the PDF cannot be loaded (template missing or unreadable), “The form could not be loaded. Please contact a member of staff.” appears.</li>
  <li><strong>Prefill:</strong> on first open the app enters the values from {ui("Fill in automatically")} (from 1.1.3).</li>
</ul>

<h3 id="kiosk-filling-in">Filling in</h3>
<ul>
  <li><strong>Text fields</strong> are typed straight into the PDF. Fields of type date, number or choice list open their input window with {ui("Apply")} and {ui("Cancel")} instead.</li>
  <li><strong>Checkboxes and radio buttons</strong> toggle with a tap.</li>
  <li><strong>Locked fields</strong> (read-only in the PDF, or a locked prefill) cannot be changed.</li>
  <li>The title stands above the form; with more than one page, “Page 1 of 3”.</li>
  <li><strong>Photos</strong> are added with the bar above the footer (see photo attachments).</li>
</ul>

<h3 id="kiosk-submitting">Submitting and checks</h3>
<table>
  <tr><th>State</th><th>Button bottom right</th><th>A tap does</th></tr>
  <tr><td>All complete</td><td>{ui("Send")}, with signature areas {ui("Submit now")}, colored</td><td>Submits (see below)</td></tr>
  <tr><td>Required fields missing</td><td>the same button, grey</td><td>Message {ui("Not complete yet")}, after {ui("OK")} jump to the first missing field</td></tr>
  <tr><td>Only a required signature missing</td><td>grey, next to it “Please sign in the form”</td><td>Scrolls to the first open area</td></tr>
  <tr><td>While sending</td><td>progress indicator</td><td>nothing, {ui("Back")} is locked too</td></tr>
</table>
<ul>
  <li><strong>Additional recipient:</strong> if a destination has an email connection with the option {ui("Ask for an additional recipient")}, a window asks for an address before submitting. It stays empty if nobody needs a copy.
      Interim versions never ask.</li>
  <li><strong>Error:</strong> if submitting fails, “The form could not be saved: …” appears. The form stays filled in and open, the signatures are visible again. The visitor can try again.</li>
</ul>

<h3 id="kiosk-back">Back, discard and timeout</h3>
<table>
  <tr><th>Situation</th><th>Result</th></tr>
  <tr><td>{ui("Back")}, form untouched</td><td>Straight to the start screen. The empty run is deleted.</td></tr>
  <tr><td>{ui("Back")}, something entered, signed or photographed (without drafts)</td><td>Confirmation {ui("Discard captured documents?")} with {ui("Discard")} and {ui("Cancel")}: “Your entries, signatures and photos in this form will be lost.” After {ui("Discard")} everything is gone.</td></tr>
  <tr><td>{ui("Back")} with drafts</td><td>No confirmation. The app saves the state as a draft. If it cannot be saved, the app asks with the error message and only discards after {ui("Discard")}.</td></tr>
  <tr><td>Idle until the timeout</td><td>{ui("Are you still there?")} appears with “The form will be reset in 20 seconds.” Any touch, including {ui("Continue filling in")}, resets the clock. If it runs out, the kiosk returns to the start. With drafts it saves the state first.</td></tr>
  <tr><td>Timeout without drafts</td><td>The entries are lost. The started run stays as a remnant in the database and is cleaned up after one day. Nobody resumes it.</td></tr>
  <tr><td>The same after input in auto-home</td><td>After the reset, the kiosk opens a new, empty form.</td></tr>
</table>
<ul>
  <li><strong>Duration:</strong> per workflow {ui("Inactivity timeout")} (1 to 60 minutes); with “global setting”, the value from the settings: default 3 minutes, adjustable from 1 to 30 minutes or {ui("No timeout (never reset)")}.
      The value in the workflow takes precedence. The warning itself always lasts 20 seconds.</li>
  <li><strong>Background:</strong> if the app moves to the background with a draft form, it saves the state (and uploads it if {ui("Upload automatically on timeout")} is on and something was entered).</li>
</ul>

<h3 id="kiosk-checklist">Several steps: the checklist</h3>
<ul>
  <li>With more than one step, a checklist opens. {ui("Fill in")} opens the form full screen, where the left button is {ui("Cancel")} and the right one {ui("Done")}.</li>
  <li>{ui("Done")} saves the entries, renders this step’s PDF and returns to the checklist. The step shows “Filled in — tap to fill in again”.
      It can be reopened and the entries are still there. Nothing is sent yet. {ui("Done")} checks like {ui("Send")} whether required fields and required signatures are complete.</li>
  <li>Only {ui("Complete")} on the checklist queues all finished steps. The button is locked until all required steps are done and at least one is done.
      A line below says what is still missing.</li>
  <li>{ui("Back")} on the checklist asks {ui("Discard captured documents?")} as soon as a step is done: “Documents of this process that have already been scanned or filled in will be lost.”</li>
</ul>

<h3 id="kiosk-thanks">Thank-you screen</h3>
<ul>
  <li>After submitting, {ui("Thank you!")} appears, below it your {ui("Completion message")} if you entered one, and “Back to start in 5 s …”. A tap anywhere ends the wait at once.</li>
  <li>Status text, online: “Your form is being submitted.” Without network: “Your form has been saved and will be transferred as soon as the server is reachable again.”
      With a checklist workflow it reads “Your documents …”.</li>
  <li>Then the kiosk goes to the start screen. In auto-home it opens a new empty form straight away.</li>
</ul>

<h2 id="after-submitting">After submitting</h2>
<p>When you tap {ui("Send")}, this chain runs. If a step fails, the form stays open with all entries.</p>
<ol>
  <li><strong>Check the delivery path:</strong> if the workflow has none, the app stops before anything is saved (message see above).</li>
  <li><strong>Flatten:</strong> the app renders each page into a new PDF, with the entered values, the signatures as images and the photo pages at the end.
      Highlights, signature boxes and genuine signature fields are not included. The result is flat and no longer editable.</li>
  <li><strong>Variables:</strong> the non-empty field values become the run’s variables. File name, folder, email subject and list columns resolve with them.</li>
  <li><strong>Queueing:</strong> one job per step is created with all of the step’s destinations (plus one each for the combined PDF and the list export). The file first goes to the device’s outbox, only then the entry.
      So there is never a job without a file.</li>
  <li><strong>Complete the run:</strong> the run counts as done, and its working folder with entries, signatures and photos is deleted. Exception: in a workflow with drafts, {ui("Show recent documents")} keeps the finished PDF.</li>
  <li>Thank-you screen.</li>
</ol>
<details><summary>Local copy</summary>
<p>With {ui("Keep local copy")} the app stores one file per step in a folder named after the workflow. The file is named <code>&lt;Workflow&gt;_&lt;Step&gt;_&lt;timestamp&gt;.pdf</code>
(the timestamp is Unix time in seconds), not like the destination. The copy is created when queueing, independent of the destinations and their upload phase. It counts as a delivery path.</p>
</details>
<details><summary>Queue, retries, fallback destination</summary>
<ul>
  <li>Delivery runs in the background. If the destination is not reachable, the app keeps trying. The wait grows from about 30 seconds (doubling with each attempt) up to at most one hour.</li>
  <li>If a job has several destinations and only some succeed, it counts as partially delivered. The remaining destinations are retried.</li>
  <li>The app does not retry permanent errors (such as a deleted connector). The job then shows as failed until someone steps in. With a fallback destination, the destination is switched at once, and the file goes there at the next attempt.</li>
  <li>More under <a href="connections.html#queue">Queue</a>.</li>
</ul>
</details>
<details><summary>Archive</summary>
<p>Once a job is delivered, the app moves the file from the outbox into the device’s archive. It cleans up the archive and the matching queue entries after the retention period
(default 30 days, adjustable in <a href="settings.html">Settings</a>). The period starts at delivery, not at submission.</p>
</details>
<details><summary>What the app cleans up and when</summary>
<table>
  <tr><th>What</th><th>Removed when</th></tr>
  <tr><td>Started run without a draft</td><td>after one day without changes</td></tr>
  <tr><td>Draft (waiting run with drafts)</td><td>after the days in the settings, default 30, 0 = never</td></tr>
  <tr><td>Open run of a multi-phase workflow</td><td>after {ui("Discard open runs after n days")}, otherwise never</td></tr>
  <tr><td>Completed run</td><td>after the archive retention; with {ui("Show recent documents")} after the number of recent documents</td></tr>
  <tr><td>Runs of a deleted workflow</td><td>at the next cleanup</td></tr>
</table>
<p>The app never deletes runs that an undelivered job still points to.</p>
</details>

<h2 id="example-workflows">Example workflows</h2>
<p>All examples use made-up data. The settings are suggestions, not requirements.</p>

<details><summary>1. Visitor form at reception, one device, free</summary>
<ul>
  <li><strong>Goal:</strong> visitors fill in a PDF and sign. The result is in the Files app.</li>
  <li><strong>Settings:</strong> one PDF form step; {ui("Keep local copy")} or a destination with the local folder; {ui("Signature required")} on; required fields: Name, Company, Person visited.
      Field “Date” with {ui("Today's date")}, {ui("Editable in kiosk")} off. {ui("Highlight required fields")} on. Privacy notice on. File name <code>Visit_{{var:Name}}_{{yyyy-MM-dd_HHmmss}}.pdf</code>.</li>
  <li><strong>In the kiosk:</strong> only this workflow is active, so it opens automatically. Visitors first see the privacy notice with {ui("Next")}, then the form with orange required fields.
      After signing and {ui("Submit now")} the thank-you appears, and after 5 seconds an empty form is ready.</li>
  <li><strong>Good to know:</strong> a visitor named “Müller &amp; Söhne” ends up as “Müller - Söhne” in the file name. The Name field cannot be left empty, it is required.</li>
</ul>
</details>
<details><summary>2. Vehicle handover record with two signatures</summary>
<ul>
  <li><strong>Goal:</strong> transferor and recipient sign the same PDF.</li>
  <li><strong>Settings:</strong> start input “Kennzeichen” (type {ui("Free text")}, format mask <code>AA-AA ###</code>; variable name Kennzeichen), PDF with fields.
      {ui("Tap areas in the PDF …")}: two areas, “Transferor” and “Recipient”, both {ui("Required")}. Destination: SharePoint, subfolder <code>Fahrzeuge/{{var:Kennzeichen}}</code>, file name
      <code>Uebergabe_{{var:Kennzeichen}}_{{yyyy-MM-dd}}.pdf</code>. Fallback destination: an email connection with a default recipient.</li>
  <li><strong>In the kiosk:</strong> before the form, “Before you start” asks for the plate, e.g. XY-AB 123. Once both have signed, the button is colored.
      If a signature is missing, “Please sign (1 remaining)” appears next to the button.</li>
  <li><strong>Good to know:</strong> with a plain date in the file name, a second record for the same plate on the same day would replace the first. If you do not want that, use
      <code>{{yyyy-MM-dd_HHmmss}}</code>. If SharePoint is unreachable, the destination switches to email after the third failed attempt (at once for a permanent error), and the file goes out at the next attempt.</li>
</ul>
</details>
<details><summary>3. Damage report with photos</summary>
<ul>
  <li><strong>Settings:</strong> {ui("Allow photo attachments")} on, {ui("Up to 3 photos")} set to 5 (Pro). Required fields: Order number, Description. Field “Order number” as {ui("Number")}.
      Field “Recorded by” with {ui("Device name")}. Two destinations: SFTP and local folder.</li>
  <li><strong>In the kiosk:</strong> the photo bar first shows only the button. After the first photo the counter 1/5 appears and rises with each photo, and after the fifth the button disappears. The PDF then has five additional A4 pages with “Attachment 1 of 5” and so on.</li>
  <li><strong>Good to know:</strong> the photos are only in the PDF. There is no variable for them. There is no minimum number of photos.</li>
</ul>
</details>
<details><summary>4. Inspection record with a draft on a personal iPad</summary>
<ul>
  <li><strong>Settings:</strong> {ui("Allow drafts")} on, {ui("Confirm before completing")} on, {ui("Upload automatically on timeout")} off. Required fields: Equipment, Date.
      Field “Date” with {ui("Today's date")} (editable). Destination: SMB, subfolder <code>Pruefungen/{{yyyy-MM}}</code>.</li>
  <li><strong>In the kiosk:</strong> the person fills in half, taps {ui("Draft")} › {ui("Save as draft")}, goes back and continues later under {ui("Continue document")}. The date is unchanged when resuming,
      the prefill overwrites nothing. {ui("Complete")} requires all required fields and asks for confirmation.</li>
  <li><strong>Good to know:</strong> a draft that stays unchanged for 30 days is discarded unless you set a different period.</li>
</ul>
</details>
<details><summary>5. Two forms in one checklist with a combined PDF</summary>
<ul>
  <li><strong>Settings:</strong> two PDF form steps, “Application” and “Consent”, the second with {ui("Required")} off. Destinations per step; in addition a {ui("Combined PDF")} with one destination.
      Introduction on the checklist: “Please fill in the application. The consent is optional.”</li>
  <li><strong>In the kiosk:</strong> the checklist shows two rows, the second with “Optional”. After the application, {ui("Complete")} is already active. A combined PDF then contains only the application.</li>
  <li><strong>Good to know:</strong> each step has its own highlight settings and its own required fields.</li>
</ul>
</details>

<h2>Testing</h2>
<p>Plain form workflows have no separate test run. Activate the workflow, fill it in once in the kiosk and check the result at the
destination; for the local folder, in the Files app. Scan steps and flows have their own test functions
(see <a href="scanning.html#testing">Scanning</a> and <a href="flows.html#test-run">Flows</a>).</p>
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
