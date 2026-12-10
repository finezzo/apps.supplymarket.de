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
  <li><strong>Ziele</strong>: {ui("+ Ziel")} unter einem Schritt. Ein Schritt kann an mehrere Ziele gehen, z.&nbsp;B. SharePoint und E-Mail.</li>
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
Andernfalls zeigt sie einen Hinweis mit dem nächsten Schritt:</p>
<ul>
  <li>Kein Schritt: „Dieser Workflow hat noch keine Schritte. Bitte zuerst mindestens einen Scan- oder PDF-Formular-Schritt anlegen.“</li>
  <li>Ein PDF-Formular-Schritt ohne Vorlage: „… hat noch keine PDF-Vorlage. Bitte zuerst auf der Leinwand eine PDF wählen.“</li>
  <li>Kein Ziel: Tippen Sie unter einem Schritt auf {ui("+ Ziel")} oder schalten Sie {ui("Lokale Kopie behalten")} ein. Gibt es noch keine Verbindung,
      weist der Hinweis zuerst auf {ui("Verbindungen")} hin.</li>
  <li>E-Mail-Ziel ohne Empfänger (weder im Ziel noch als Standard-Empfänger der Verbindung) oder mit ungültiger Adresse: Tragen Sie feste Adressen ein,
      getrennt durch Komma. Platzhalter sind für Empfänger nicht möglich.</li>
  <li>Free-Stufe: nur ein Workflow gleichzeitig aktiv, und keine Pro-Funktionen (siehe <a href="lizenz.html">Lizenz</a>).</li>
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

<h2>Felder, Pflichtfelder und Feldtypen</h2>
<p>Tippen Sie auf der Leinwand auf einen PDF-Schritt. Im Schritt-Editor legen Sie fest:</p>
{fig("de", "formulare-feldtypen", "Schritt-Editor mit „Markierung im Kiosk“ und „Feldtypen“", "Im Schritt-Editor: die Markierung leerer Felder im Kiosk und je Feld der Typ (z. B. Datum mit Picker oder Zahl) sowie „Automatisch ausfüllen“.", kind="crop")}
{fig("de", "formulare-markierung", "Formular im Kiosk mit orange markierten Pflichtfeldern", "Im Kiosk sind leere Pflichtfelder orange hinterlegt. Unten zeigt die App, wie viele noch fehlen.", kind="device")}
<ul>
  <li>{ui("Pflichtfelder")}: ein Schalter je Feld. Fehlt eines, zeigt der Kiosk z.&nbsp;B. {ui("1 Pflichtfeld fehlt noch")} und springt beim Tippen dorthin.</li>
  <li>{ui("Feldtypen")}: Textfelder können Datum (mit Kalender), Zahl oder Auswahlliste sein. Der Kiosk zeigt dann die passende Eingabe statt der Tastatur.</li>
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
  <li><strong>Destinations</strong>: {ui("+ Destination")} below a step. A step can go to several destinations, e.g. SharePoint and email.</li>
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
Otherwise it shows a note with the next step:</p>
<ul>
  <li>No step: “This workflow has no steps yet. Please add at least one scan or PDF form step first.”</li>
  <li>A PDF form step without a template: “… doesn’t have a PDF template yet. Please choose a PDF on the canvas first.”</li>
  <li>No destination: tap {ui("+ Destination")} under a step or turn on {ui("Keep local copy")}. If there is no connection yet,
      the note first points to {ui("Connections")}.</li>
  <li>Email destination without a recipient (neither in the destination nor as the connection's default recipient) or with an invalid address: enter fixed addresses,
      separated by commas. Placeholders are not possible for recipients.</li>
  <li>Free tier: only one workflow active at a time, and no Pro features (see <a href="license.html">License</a>).</li>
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

<h2>Fields, required fields and field types</h2>
<p>Tap a PDF step on the canvas. In the step editor you set:</p>
{fig("en", "formulare-feldtypen", "Step editor with “Highlighting in kiosk” and “Field types”", "In the step editor: highlighting of empty fields in the kiosk and, per field, the type (e.g. date with picker or number) and “Fill in automatically”.", kind="crop")}
{fig("en", "formulare-markierung", "Form in the kiosk with required fields highlighted in orange", "In the kiosk, empty required fields are highlighted in orange. At the bottom, the app shows how many are still missing.", kind="device")}
<ul>
  <li>{ui("Required fields")}: one switch per field. If one is missing, the kiosk shows e.g. {ui("1 required field is still missing")} and jumps there when tapped.</li>
  <li>{ui("Field types")}: text fields can be a date (with calendar), a number or a choice list. The kiosk then shows the matching input instead of the keyboard.</li>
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
