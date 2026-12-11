from common import fig, ui

DE = f"""
<p>Eine Variable ist ein Name mit einem Wert, den die App während eines Vorgangs merkt, z.&nbsp;B. <code>Kennzeichen</code> mit dem
Wert „BOR-AB 123“. Mit einem Platzhalter setzen Sie den Wert an anderer Stelle wieder ein: im Dateinamen, im Ordner, in einer
E-Mail, in einem Hinweistext oder in einer Bedingung. Diese Seite erklärt, woher die Werte kommen, wie die Namen aufgebaut sind und
wo Sie Platzhalter verwenden können.</p>

<h2>So schreiben Sie einen Platzhalter</h2>
<p>Ein Platzhalter steht in geschweiften Klammern. Die App kennt diese Formen:</p>
{fig("de", "variablen-menue", "Menü mit Platzhaltern neben dem Feld „Dateiname“", "Das +-Menü neben einem Textfeld fügt Platzhalter ein: allgemeine Angaben, die Variablen des Workflows sowie Datum und Uhrzeit.", kind="crop")}
<table>
  <tr><th>Platzhalter</th><th>wird zu</th></tr>
  <tr><td><code>{{var:Name}}</code></td><td>dem Wert der Variable „Name“. <code>{{field:Name}}</code> ist eine gleichwertige ältere Schreibweise.</td></tr>
  <tr><td><code>{{workflowName}}</code></td><td>dem Namen des Workflows. <code>{{formName}}</code> ist eine gleichwertige ältere Schreibweise.</td></tr>
  <tr><td><code>{{stepName}}</code></td><td>dem Namen des Schritts. Bei „Senden“ im Ablauf ist es der Name des Dokuments (bei CSV-Tabellen der Tabellenname).
      Außerhalb eines Schritts bleibt es leer.</td></tr>
  <tr><td><code>{{yyyy-MM-dd}}</code>, <code>{{yyyy-MM-dd_HHmmss}}</code>, <code>{{dd.MM.yyyy}}</code> &hellip;</td>
      <td>dem aktuellen Datum und der Uhrzeit im angegebenen Muster. Üblich sind <code>yyyy</code> (Jahr), <code>MM</code> (Monat),
      <code>dd</code> (Tag), <code>HH</code> (Stunde), <code>mm</code> (Minute) und <code>ss</code> (Sekunde).</td></tr>
</table>
<p>Alles andere in geschweiften Klammern liest die App als Datumsmuster. Ein Tippfehler wie <code>{{Kennzeichen}}</code> statt
<code>{{var:Kennzeichen}}</code> ergibt deshalb keinen leeren Text, sondern unerwartete Buchstaben im Dateinamen. Monatsnamen
erscheinen in der Inhaltssprache der App (Deutsch oder Englisch).</p>
<p>In Eingabefeldern für Dateiname, Unterordner, Betreff und Text fügt das <kbd>+</kbd>-Menü die Platzhalter ein. Es hat die Gruppen
{ui("Allgemein")}, {ui("Variablen")} (alle Variablen des Workflows) und {ui("Datum/Uhrzeit")}. Die Tabelle der Platzhalter für Ziele finden Sie
auch unter <a href="verbindungen.html#platzhalter">Verbindungen</a>.</p>

<h2>Woher die Werte kommen</h2>
<p>Eine Variable entsteht, sobald ein Baustein oder ein Feld einen Variablennamen trägt. Die Tabelle zeigt die Quellen.</p>
{fig("de", "variablen-eingabe", "Eingabe-Baustein mit zwei Feldern und ihren Variablennamen", "Jedes Eingabefeld legt eine Variable an. Unter dem Feldnamen steht, wie Sie den Wert später einsetzen, hier <code>{var:Kennzeichen}</code>.", kind="crop")}
<table>
  <tr><th>Quelle</th><th>Name der Variable</th><th>Wert</th></tr>
  <tr><td><b>Eingaben bei Laufstart</b> (Workflows mit Scan- oder PDF-Schritten): Karte {ui("Laufstart")} im Workflow-Editor, {ui("Eingabefeld hinzufügen")}</td>
      <td>{ui("Variablenname")} des Feldes</td>
      <td>Text, Zahl, Datum oder gewählter Eintrag. Der Kiosk fragt sie unter „Bevor Sie beginnen“ ab, bevor der Vorgang startet.</td></tr>
  <tr><td><b>Eingaben nach dem Scan</b> (am Scan-Schritt)</td><td>{ui("Variablenname")} des Feldes</td><td>wie oben, nach dem Scan abgefragt</td></tr>
  <tr><td><b>Wert-Zonen beim Scannen</b> (siehe <a href="scannen.html">Scannen und Texterkennung</a>)</td>
      <td>{ui("Variablenname")} der Zone</td><td>der per Texterkennung gelesene Text der Zone</td></tr>
  <tr><td><b>Felder eines PDF-Formulars</b></td><td>der Feldname im PDF</td>
      <td>der Text, den die Person eingibt. Kontrollkästchen und Optionsfelder liefern „Ja“ oder „Nein“ bzw. den Exportwert der gewählten Option.
      Leere Felder setzen keine Variable.</td></tr>
  <tr><td>Baustein {ui("Auswahl")}</td><td>{ui("Ergebnis-Variable")}</td>
      <td>die gewählte Antwort. Bei {ui("Mehrfachauswahl")} eine Liste, die als „A, B“ eingesetzt wird.</td></tr>
  <tr><td>Baustein {ui("Eingabe")}</td><td>{ui("Variablenname")} je Feld</td><td>wie die Start-Eingaben</td></tr>
  <tr><td>Baustein Info mit {ui("Bestätigung verlangen")}</td><td>{ui("Variable für den Zeitpunkt")}</td><td>Zeitpunkt der Bestätigung als <code>yyyy-MM-dd HH:mm</code></td></tr>
  <tr><td>Baustein {ui("Unterschrift")}</td><td>{ui("Variable für den Zeitpunkt")}</td><td>Zeitpunkt der Unterschrift als <code>yyyy-MM-dd HH:mm</code></td></tr>
  <tr><td>Baustein {ui("Code scannen")}</td><td>{ui("Variable für den Code")}</td><td>der gelesene Barcode oder QR-Code als Text</td></tr>
  <tr><td>Baustein {ui("Dokument scannen")}</td><td>Zonen und Eingaben wie oben; {ui("Variable „Versuche aufgebraucht“ (wird „Ja“)")}</td>
      <td>wie bei den Zonen; die Versuchs-Variable steht auf „Ja“, wenn die erlaubten Scan-Versuche aufgebraucht sind</td></tr>
  <tr><td>Baustein {ui("Berechnen")}</td><td>{ui("Ergebnis-Variable")}</td><td>das Ergebnis als Text (siehe unten)</td></tr>
  <tr><td>Baustein {ui("Nachschlagen")}</td><td>{ui("Präfix der Variablen")} plus Spaltenname, z.&nbsp;B. <code>Artikel.Bezeichnung</code></td>
      <td>die Werte der gefundenen Zeile (siehe <a href="datenlisten.html">Datenlisten</a>)</td></tr>
  <tr><td>Baustein {ui("Prüfliste / Quiz")}</td><td>eine Variable je Prüfpunkt sowie optional Anzahl „Nein“, Punktzahl, „bestanden“ und eine Tabelle</td>
      <td>„Ja“, „Nein“ oder „entfällt“; Anzahl bzw. Punktzahl als Zahl; „bestanden“ als „Ja“ oder „Nein“</td></tr>
  <tr><td>Baustein {ui("Positionen")}</td><td>Tabelle, Summe, Abweichung in Prozent und Anzahl der Abweichungen (je optional)</td>
      <td>Zahlen als Text; die Tabelle enthält je Position die Spalten „Ist“, „Abweichung“ und „Kommentar“</td></tr>
  <tr><td>Baustein {ui("Wiederholen")}</td><td>Zähler (Standard <code>Nr</code>), bei „für jedes Element“ das aktuelle Element (Standard <code>Eintrag</code>), optional eine Tabelle</td>
      <td>die Nummer des Durchlaufs, das Element, je Durchlauf eine Tabellenzeile mit den erfassten Werten</td></tr>
  <tr><td>{ui("Anwesenheit")}</td><td><code>Vorname</code>, <code>Nachname</code>, <code>arrivedAt</code>, <code>departedAt</code>, <code>autoClosed</code> sowie Ihre {ui("Zusatzfelder")}</td>
      <td>Ankunft und Gehen als Datum mit Uhrzeit im Format ISO 8601, <code>autoClosed</code> als „true“ oder „false“</td></tr>
</table>
<p>Variablen aus dem Ablauf sehen Sie auf der Leinwand an den Karten als <code>{{Name}}</code>. Die Variablen sind im ganzen
Workflow gemeinsam. Eine Variable, die in einem früheren Schritt entsteht, steht in allen späteren zur Verfügung.</p>

<h2>Regeln für Namen</h2>
<ul>
  <li><b>Eindeutig:</b> Jeder Variablenname darf im Workflow nur einmal vergeben sein. Doppelte Namen meldet der Editor mit
      „Variablennamen müssen im gesamten Workflow eindeutig sein“. Neue Ablauf-Bausteine bekommen automatisch einen freien Namen.</li>
  <li><b>Schreibweise:</b> Groß- und Kleinschreibung zählt. <code>{{var:Kennzeichen}}</code> und <code>{{var:kennzeichen}}</code> sind
      verschiedene Variablen. Bedingungen und Nachschlagen vergleichen die Werte dagegen ohne Beachtung der Groß-/Kleinschreibung.</li>
  <li><b>Zeichen:</b> Wir empfehlen Buchstaben, Ziffern und den Unterstrich, ohne Leerzeichen. Die geschweifte Klammer <code>}}</code> darf nicht im Namen vorkommen,
      weil sie den Platzhalter beendet. Ein Punkt ist erlaubt und wird beim Nachschlagen genutzt (<code>Artikel.Bezeichnung</code>).</li>
  <li><b>Reserviert:</b> Bei Anwesenheit sind <code>Vorname</code>, <code>Nachname</code>, <code>arrivedAt</code>, <code>departedAt</code> und
      <code>autoClosed</code> belegt. Zusatzfelder dürfen diese Namen nicht verwenden.</li>
</ul>

<h2>Wenn eine Variable nicht existiert oder leer ist</h2>
<ul>
  <li><b>Verweis ohne Variable:</b> Verweist ein Dateiname, Unterordner, Betreff, Text oder eine Listen-Spalte auf eine Variable, die der
      Workflow nicht (mehr) definiert, zeigt der Editor „Verweise auf nicht definierte Variablen“ mit den Stellen an. Beim Senden bleibt
      dieser Teil leer. Dasselbe passiert, wenn Sie ein Feld umbenennen oder löschen. Beim Löschen fragt die App vorher nach, wenn noch Verweise bestehen.</li>
  <li><b>Im Ablauf:</b> Benutzt ein Baustein eine Variable, die erst weiter unten im Ablauf einen Wert bekommt, warnt die Karte:
      „Die Variable … wird hier schon benutzt, bekommt aber erst weiter unten im Ablauf einen Wert. An dieser Stelle ist sie noch leer.“
      Schieben Sie dann den Baustein hinter die Stelle, die den Wert setzt.</li>
  <li><b>Leer beim Senden:</b> Ein Platzhalter ohne Wert ergibt keinen Text. Aus <code>LS_{{var:Lieferscheinnr}}.pdf</code> wird ohne Wert <code>LS_.pdf</code>.
      Damit sich zwei Vorgänge dann nicht gegenseitig überschreiben, hängt die App bei einer leeren Variable im Dateinamen oder Unterordner
      automatisch Uhrzeit und Kennung des Vorgangs an, z.&nbsp;B. <code>LS__142305_1A2B3C.pdf</code>. In E-Mail-Betreff und -Text bleibt die Stelle einfach leer.</li>
  <li><b>Warnung bei gleichen Namen:</b> Enthalten Dateiname und Unterordner weder ein Datum mit Uhrzeit noch eine Variable, weist der Editor darauf hin, dass jedes
      neue Dokument das vorige ersetzt.</li>
</ul>

<h2>Wie Werte aussehen</h2>
<ul>
  <li><b>Alles ist Text.</b> Auch Zahlen und Daten sind Text. Zum Rechnen und Vergleichen liest die App sie als Zahl oder Datum.</li>
  <li><b>Zahlen:</b> Dezimalkomma und Dezimalpunkt werden erkannt. „1.234,5“ gilt als 1234,5.</li>
  <li><b>Datum in einem Eingabefeld</b> (Typ {ui("Datum (Picker)")}): Das Feld beginnt immer mit dem heutigen Datum. Der Wert wird als <code>yyyy-MM-dd</code>
      gespeichert, z.&nbsp;B. <code>2026-12-10</code>. In der App lässt sich dieses Format nicht ändern. Ein Standardwert wirkt bei Datumsfeldern nicht.</li>
  <li><b>Datum in einem PDF-Feld</b> (Feldtyp {ui("Datum (Picker)")}, siehe <a href="formulare.html">PDF-Formulare</a>): Standardformat ist <code>dd.MM.yyyy</code>, z.&nbsp;B. <code>10.12.2026</code>.</li>
  <li><b>Daten vergleichen und rechnen:</b> Bedingungen und {ui("Berechnen")} verstehen <code>yyyy-MM-dd</code> und <code>dd.MM.yyyy</code>; {ui("Berechnen")} versteht außerdem <code>d.M.yyyy</code>.
      Ergebnisse von „Datum plus Tage“ erhalten das Format des eingegebenen Datums (<code>yyyy-MM-dd</code> oder <code>dd.MM.yyyy</code>).</li>
  <li><b>Ja/Nein:</b> Kontrollkästchen, Prüflisten und Kennzeichen wie „Versuche aufgebraucht“ liefern die deutschen Wörter „Ja“ und „Nein“, auch in einer englischen App.
      Vergleichen Sie in Bedingungen deshalb mit „Ja“ bzw. „Nein“.</li>
  <li><b>Listen und Tabellen:</b> Eine Mehrfachauswahl ist eine Liste. In einem Dateinamen wird sie kommagetrennt eingesetzt. Eine Tabelle (aus Wiederholen,
      Nachschlagen, Prüfliste oder Positionen) hat Spalten und Zeilen. Sie wird für „für jedes Element“, „Berechnen“ (Summe, Anzahl &hellip;), Berichte,
      CSV-Anhänge und die Zeilen einer SharePoint-Liste verwendet.</li>
</ul>

<h2>Wo Sie Variablen verwenden können</h2>
<table>
  <tr><th>Stelle</th><th>Was gilt</th></tr>
  <tr><td>Dateiname und Unterordner eines Ziels</td>
      <td>Alle Platzhalter. Unzulässige Zeichen in Werten (<code>/ \\ : * ? " &lt; &gt; | # % &amp; {{ }}</code> und Zeilenumbrüche) ersetzt die App durch einen Bindestrich.
      Pfadteile, die nur aus Punkten bestehen, werden zu „-“. Siehe <a href="verbindungen.html#platzhalter">Verbindungen</a>.</td></tr>
  <tr><td>Betreff und Text einer E-Mail (am Ziel)</td>
      <td>Alle Platzhalter. Die Werte bleiben unverändert (Umlaute, „&amp;“ usw.). Im Betreff werden Zeilenumbrüche zu einem Leerzeichen, er hat höchstens 200 Zeichen.</td></tr>
  <tr><td>Empfänger einer E-Mail am Ziel</td><td>Nur feste Adressen, keine Platzhalter.</td></tr>
  <tr><td>Baustein {ui("Senden")}: zusätzliche Empfänger</td><td>Ein Platzhalter wie <code>{{var:Kundenmail}}</code> ist erlaubt, mehrere Adressen durch Komma getrennt. Sie erhalten die E-Mail zusätzlich.</td></tr>
  <tr><td>Texte im Ablauf</td><td>Titel, Hinweise und Texte der Bausteine (z.&nbsp;B. Info) setzen <code>{{var:Name}}</code> beim Anzeigen ein. Datum und Workflow-Name sind dort nicht verfügbar.</td></tr>
  <tr><td>Baustein {ui("Info")} mit {ui("Erfasste Werte anzeigen")}</td><td>Listet die bisher erfassten Werte als Zusammenfassung.</td></tr>
  <tr><td>Baustein {ui("Wenn/Sonst")}</td>
      <td>Bedingungen prüfen eine Variable („ist gleich“, „enthält“, „ist leer“, „größer als“ &hellip;). Mit {ui("Mit anderer Variable vergleichen")} steht rechts ebenfalls eine Variable.
      Hier tragen Sie den Namen ohne Klammern ein.</td></tr>
  <tr><td>Baustein {ui("Berechnen")}</td>
      <td>Die Werte A und B sind Zahlen, <code>{{var:&hellip;}}</code> oder ein Datumsplatzhalter, z.&nbsp;B. <code>{{dd.MM.yyyy}}</code> für heute. Ergebnis ist eine Variable.
      Rechenarten: Zahlen (z.&nbsp;B. {ui("Prozent von")}, {ui("Runden")}, {ui("Zähler erhöhen")}), Spalten einer Tabelle ({ui("Summe einer Spalte")}, {ui("Anzahl Zeilen")} &hellip;),
      Datum ({ui("Datum plus Tage")}, {ui("Tage zwischen zwei Daten")}, {ui("Arbeitstage zwischen zwei Daten")}, {ui("Alter in Jahren")}) und Text
      ({ui("Text zusammensetzen")}, {ui("Zuordnung (Wertetabelle)")}). Ist etwas nicht berechenbar (kein Datum, Division durch 0), ist das Ergebnis leer.</td></tr>
  <tr><td>Baustein {ui("Nachschlagen")}</td><td>Das Feld {ui("Gesuchter Wert")} nimmt einen Platzhalter, z.&nbsp;B. <code>{{var:Artikelnummer}}</code>.</td></tr>
  <tr><td>Baustein {ui("Auswahl")} mit {ui("Antworten aus Datenliste")}</td><td>Der {ui("Filterwert")} nimmt einen Platzhalter, z.&nbsp;B. <code>{{var:Abteilung}}</code>.</td></tr>
  <tr><td>Baustein {ui("Wiederholen")}</td><td>„n-mal“ nimmt eine Zahl oder <code>{{var:Anzahl}}</code>. „Für jedes Element“ nimmt den Namen einer Liste oder Tabelle.</td></tr>
  <tr><td>Baustein {ui("Seiten trennen")}</td><td>Seitenangaben dürfen Variablen enthalten, z.&nbsp;B. <code>1-{{var:SeitenVollmacht}}</code>.</td></tr>
  <tr><td>Baustein {ui("Vorlage befüllen")}</td><td>Pro Feld ein Text mit Platzhaltern, z.&nbsp;B. <code>{{var:Vorname}} {{var:Nachname}}</code>. Siehe nächster Abschnitt.</td></tr>
  <tr><td>Baustein {ui("Bericht erzeugen")}, {ui("Positionen")}</td><td>Wählen Sie Variablen und Tabellen aus der Liste der vorhandenen Namen.</td></tr>
  <tr><td>SharePoint-Liste ({ui("Werte in eine SharePoint-Liste exportieren")})</td>
      <td>Je Spalte ein {ui("Wert-Template")} mit Variablen, Workflow-Platzhaltern und Datumsmustern (siehe <a href="verbindungen.html">Verbindungen</a>).</td></tr>
  <tr><td>Anzeigename in „Offene Vorgänge“</td><td>Die App zeigt die erste Variable des Workflows, die einen Wert hat (bei Workflows mit Scan oder PDF nach dem Workflow-Namen). Vergeben Sie
      deshalb als Erstes die Variable, an der Sie einen Vorgang erkennen, z.&nbsp;B. das Kennzeichen.</td></tr>
  <tr><td>Webhook</td><td>Die App schickt alle Variablen des Vorgangs als <code>fields</code> mit (Variablenname und Wert).</td></tr>
</table>

<h2>Vorbelegung: was die App einträgt und was nicht</h2>
<h3>Standardwert und Hilfetext</h3>
<p>Ein Eingabefeld hat diese Einstellungen: {ui("Bezeichnung")}, {ui("Variablenname")}, {ui("Typ")}
({ui("Freitext")}, {ui("Zahl")}, {ui("Datum (Picker)")}, {ui("Auswahlliste")}), {ui("Erforderlich")} (standardmäßig an),
{ui("Auswahlmöglichkeiten")} (bei einer Auswahlliste), {ui("Format-Maske")} (bei Freitext und Zahl), {ui("Standardwert")} und {ui("Hilfetext")}.</p>
<ul>
  <li>Der {ui("Standardwert")} steht im Kiosk schon im Feld, die Person kann ihn ändern. Er wirkt nur, wenn noch kein Wert vorhanden ist.
      Bei Datumsfeldern gilt immer das heutige Datum.</li>
  <li>Die {ui("Format-Maske")} prüft die Eingabe: <code>#</code> eine Ziffer, <code>A</code> ein Großbuchstabe, <code>a</code> ein Buchstabe,
      <code>?</code> ein beliebiges Zeichen, <code>*</code> eine beliebige Folge, <code>\\</code> hebt die Bedeutung eines Zeichens auf.
      <code>####</code> verlangt vier Ziffern, <code>PO-####</code> eine Nummer mit Präfix. Passt der Wert nicht, meldet das Feld
      „Der Wert entspricht nicht dem erwarteten Format“ und der Vorgang geht nicht weiter.</li>
  <li>Ist ein Pflichtfeld leer, kommt die Person nicht weiter. Ist ein Feld nicht {ui("Erforderlich")}, darf es leer bleiben. Eine Auswahlliste ohne eine einzige Auswahlmöglichkeit
      wird im Kiosk nicht angezeigt und gilt als optional.</li>
  <li>Im Ablauf zeigt eine Eingabe oder ein Erfassen-Bildschirm einen schon gesetzten Wert wieder an, wenn die Person zurückgeht. In einer Schleife beginnt jeder neue Durchlauf leer.</li>
</ul>

<h3>Automatisch ausfüllen im PDF-Formular (ab 1.1.3)</h3>
<p>Ein Textfeld eines PDF-Formulars kann beim ersten Öffnen einen Wert bekommen: {ui("Datum heute")}, {ui("Uhrzeit jetzt")}, {ui("Gerätename")},
{ui("Standort des Geräts")}, {ui("Workflow-Name")} oder einen {ui("Fester Text")}. Sie stellen das im Schritt-Editor unter {ui("Feldtypen")} › {ui("Automatisch ausfüllen")} ein;
mit {ui("Im Kiosk änderbar")} legen Sie fest, ob die Person den Wert ändern darf. Variablen aus dem Ablauf setzt diese Einstellung nicht ein.
Einzelheiten unter <a href="formulare.html#feldtypen-und-vorbelegung">Feldtypen und Automatisch ausfüllen</a>.</p>

<h3>Vorlage befüllen</h3>
<p>Der Baustein {ui("Vorlage befüllen")} füllt ein PDF ohne Bildschirm aus den Werten des Vorgangs und legt es als flaches Dokument ab, z.&nbsp;B. für ein Archiv-Exemplar.
Die Reihenfolge der Quellen für jedes Feld:</p>
<ol class="steps">
  <li>Tabellenzeilen: Mit {ui("Tabelle — optional")} gewählt, füllt Zeile 2 der Spalte „Menge“ das Feld <code>Menge_2</code> (auch <code>Menge2</code> oder <code>Menge 2</code>).</li>
  <li>Gleichnamige Variable: Heißt ein PDF-Feld wie eine Variable, übernimmt es deren Wert automatisch.</li>
  <li>Eigene Zuordnung unter {ui("Felder")}: ein Text mit Platzhaltern. Sie gewinnt gegen die beiden anderen Quellen. Lassen Sie das Textfeld leer, gilt die gleichnamige Variable. Ergibt der Text nach dem Einsetzen nichts (z.&nbsp;B. eine leere Variable), bleibt das Feld leer. Ankreuzfelder nehmen „Ja“ oder „Nein“.</li>
</ol>
<p>Unterschriften setzen Sie mit {ui("Unterschrift einsetzen")} aus einem Baustein {ui("Unterschrift")} in ein Feld ein. Mit {ui("Vorlage je Wert")} nimmt der Baustein je nach Sprache
des Vorgangs oder je nach Wert einer Variable ein anderes PDF; passt keine Variante, gilt die Hauptvorlage. Das gibt es auch beim Baustein {ui("PDF-Formular")}.
Liegt ein Baustein {ui("Vorlage befüllen")} im Ablauf vor dem Baustein, der einen Wert oder eine Unterschrift erzeugt, bleibt das Feld leer. Die Karte warnt dann.</p>

<h3>Was nicht automatisch passiert</h3>
<ul>
  <li><b>Start-Eingaben füllen keine PDF-Felder.</b> Ein Wert aus {ui("Eingaben bei Laufstart")} steht danach als Variable zur Verfügung (für Dateinamen, E-Mail, Bedingungen). In ein gleichnamiges
      Feld eines PDF-Formular-Schritts schreibt ihn die App nicht. Die Person tippt es dort noch einmal ein. Der Kiosk öffnet das Formular so, wie es in der Vorlage vorbereitet ist.
      Werte aus dem Ablauf schreibt nur der Baustein {ui("Vorlage befüllen")} in ein PDF. {ui("Automatisch ausfüllen")} (siehe oben) setzt nur Datum, Uhrzeit, Geräteangaben,
      Workflow-Name oder einen festen Text ein.</li>
  <li><b>Variablen eines PDF-Formulars wirken erst nach dem Ausfüllen.</b> Die Felder eines PDF-Formulars werden mit dem Absenden zu Variablen. Vorher sind sie leer.</li>
  <li><b>Variablen gelten nur in einem Vorgang.</b> Ein neuer Vorgang beginnt ohne Werte. Eine Ausnahme sind Datenlisten: Die gelten für alle Vorgänge (siehe <a href="datenlisten.html">Datenlisten</a>).</li>
  <li><b>Werte eines Vorgangs werden nicht zwischen iPads geteilt</b>, außer bei einem Haltepunkt, der auf anderen iPads fortsetzbar ist (siehe <a href="ablaeufe.html">Abläufe</a>).</li>
</ul>

<h2>Beispiele</h2>
<table>
  <tr><th>Ziel</th><th>Einstellung</th></tr>
  <tr><td>Lieferschein pro Lieferant und Tag ablegen</td>
      <td>Unterordner <code>Wareneingang/{{var:Lieferant}}</code>, Dateiname <code>Lieferschein_{{var:Lieferant}}_{{yyyy-MM-dd_HHmmss}}.pdf</code></td></tr>
  <tr><td>Nummer prüfen und im Namen verwenden</td>
      <td>Start-Eingabe mit Variablenname <code>Bestellnr</code> und Format-Maske <code>PO-####</code>; Dateiname <code>{{var:Bestellnr}}.pdf</code></td></tr>
  <tr><td>E-Mail mit Bezug</td>
      <td>Betreff <code>Neue Meldung {{var:Kennzeichen}} vom {{dd.MM.yyyy}}</code>, Text <code>Meldung zu {{var:Kennzeichen}} im Workflow {{workflowName}}.</code></td></tr>
  <tr><td>Kunde bekommt eine Kopie</td>
      <td>Im Baustein {ui("Senden")} bei den zusätzlichen Empfängern <code>{{var:Kundenmail}}</code>, wenn das Ziel eine E-Mail ist</td></tr>
  <tr><td>Ablauf nur bei hohem Wert fortsetzen</td>
      <td>{ui("Berechnen")} mit „Summe einer Spalte“ in der Variable <code>Gesamt</code>, danach {ui("Wenn/Sonst")} mit der Bedingung „Gesamt größer als 500“</td></tr>
  <tr><td>Artikel aus der Liste anzeigen</td>
      <td>{ui("Nachschlagen")} mit Gesuchtem Wert <code>{{var:Artikelnummer}}</code> und Präfix <code>Artikel</code>; ein Info-Text zeigt danach <code>{{var:Artikel.Bezeichnung}}</code></td></tr>
</table>

<h2>Wenn etwas nicht wie erwartet erscheint</h2>
<ul>
  <li><b>Der Dateiname enthält „-“ statt Zeichen:</b> Die App ersetzt unzulässige Zeichen aus Werten. Das ist gewollt.</li>
  <li><b>Der Dateiname enthält Buchstaben statt Wert:</b> Prüfen Sie, ob <code>var:</code> fehlt. Ein Platzhalter ohne <code>var:</code> gilt als Datumsmuster.</li>
  <li><b>Der Platzhalter ist leer:</b> Prüfen Sie Schreibweise und Groß-/Kleinschreibung des Namens. Auf der Leinwand sehen Sie die Warnung zu nicht definierten Variablen.</li>
  <li><b>Der Ablauf nimmt den falschen Weg:</b> In „Wenn/Sonst“ steht der Variablenname ohne Klammern. Eine nicht gesetzte Variable gilt als leer.</li>
  <li><b>Ein Wert fehlt im PDF der Vorlage:</b> Heißt das Feld wie die Variable? Sonst legen Sie eine Zuordnung unter {ui("Felder")} an.</li>
</ul>
"""

EN = f"""
<p>A variable is a name with a value that the app remembers during a process, e.g. <code>LicensePlate</code> with the value
"BOR-AB 123". A placeholder inserts the value elsewhere: in a file name, a folder, an email, a notice or a condition. This page
explains where values come from, how names work and where you can use placeholders.</p>

<h2>How to write a placeholder</h2>
<p>A placeholder is written in curly braces. The app knows these forms:</p>
{fig("en", "variablen-menue", "Placeholder menu next to the file name field", "The + menu next to a text field inserts placeholders: general details, the workflow’s variables, and date and time.", kind="crop")}
<table>
  <tr><th>Placeholder</th><th>becomes</th></tr>
  <tr><td><code>{{var:Name}}</code></td><td>the value of the variable "Name". <code>{{field:Name}}</code> is an equivalent older spelling.</td></tr>
  <tr><td><code>{{workflowName}}</code></td><td>the name of the workflow. <code>{{formName}}</code> is an equivalent older spelling.</td></tr>
  <tr><td><code>{{stepName}}</code></td><td>the name of the step. For "Send" in a flow it is the name of the document (for CSV tables, the table name).
      Outside a step it stays empty.</td></tr>
  <tr><td><code>{{yyyy-MM-dd}}</code>, <code>{{yyyy-MM-dd_HHmmss}}</code>, <code>{{dd.MM.yyyy}}</code> &hellip;</td>
      <td>the current date and time in the given pattern. Common letters are <code>yyyy</code> (year), <code>MM</code> (month),
      <code>dd</code> (day), <code>HH</code> (hour), <code>mm</code> (minute) and <code>ss</code> (second).</td></tr>
</table>
<p>The app reads anything else in curly braces as a date pattern. A typo such as <code>{{LicensePlate}}</code> instead of
<code>{{var:LicensePlate}}</code> therefore does not give empty text, but unexpected letters in the file name. Month names appear in the
content language of the app (German or English).</p>
<p>In the fields for file name, subfolder, subject and text, the <kbd>+</kbd> menu inserts the placeholders. It has the groups
{ui("General")}, {ui("Variables")} (all variables of the workflow) and {ui("Date/time")}. You also find the placeholder table for destinations under
<a href="connections.html#placeholders">Connections</a>.</p>

<h2>Where values come from</h2>
<p>A variable exists as soon as a block or a field carries a variable name. The table shows the sources.</p>
{fig("en", "variablen-eingabe", "Input building block with two fields and their variable names", "Each input field creates a variable. Below the field name you see how to use the value later, here <code>{var:LicensePlate}</code>.", kind="crop")}
<table>
  <tr><th>Source</th><th>Name of the variable</th><th>Value</th></tr>
  <tr><td><b>Inputs at run start</b> (workflows with scan or PDF steps): card {ui("Run start")} in the workflow editor, {ui("Add input field")}</td>
      <td>{ui("Variable name")} of the field</td>
      <td>text, number, date or the chosen entry. The kiosk asks for them under "Before you start", before the process begins.</td></tr>
  <tr><td><b>Inputs after the scan</b> (on the scan step)</td><td>{ui("Variable name")} of the field</td><td>as above, asked after the scan</td></tr>
  <tr><td><b>Value zones when scanning</b> (see <a href="scanning.html">Scanning and OCR</a>)</td>
      <td>{ui("Variable name")} of the zone</td><td>the text of the zone read by text recognition</td></tr>
  <tr><td><b>Fields of a PDF form</b></td><td>the field name in the PDF</td>
      <td>the text the person enters. Checkboxes and option fields give "Ja" (yes) or "Nein" (no), or the export value of the chosen option.
      Empty fields do not set a variable.</td></tr>
  <tr><td>Block {ui("Selection")}</td><td>{ui("Result variable")}</td>
      <td>the chosen answer. With {ui("Multiple selection")} a list, inserted as "A, B".</td></tr>
  <tr><td>Block {ui("Input")}</td><td>{ui("Variable name")} per field</td><td>like the start inputs</td></tr>
  <tr><td>Info block with {ui("Require confirmation")}</td><td>{ui("Variable for the time")}</td><td>time of the confirmation as <code>yyyy-MM-dd HH:mm</code></td></tr>
  <tr><td>Block {ui("Signature")}</td><td>{ui("Variable for the time")}</td><td>time of the signature as <code>yyyy-MM-dd HH:mm</code></td></tr>
  <tr><td>Block {ui("Scan code")}</td><td>{ui("Variable for the code")}</td><td>the barcode or QR code read, as text</td></tr>
  <tr><td>Block {ui("Scan document")}</td><td>zones and inputs as above; {ui("Variable “attempts used up” (becomes “Ja”)")}</td>
      <td>as for zones; the attempts variable is set to "Ja" when the allowed scan attempts are used up</td></tr>
  <tr><td>Block {ui("Calculate")}</td><td>{ui("Result variable")}</td><td>the result as text (see below)</td></tr>
  <tr><td>Block {ui("Look up")}</td><td>{ui("Variable prefix")} plus column name, e.g. <code>Article.Description</code></td>
      <td>the values of the row found (see <a href="data-lists.html">Data lists</a>)</td></tr>
  <tr><td>Block {ui("Checklist / Quiz")}</td><td>one variable per check item, plus optionally number of "No", score, "passed" and a table</td>
      <td>"Ja", "Nein" or "entfällt"; number or score as a number; "passed" as "Ja" or "Nein"</td></tr>
  <tr><td>Block {ui("Positions")}</td><td>table, total, deviation in percent and number of deviations (each optional)</td>
      <td>numbers as text; the table has the columns "Ist", "Abweichung" and "Kommentar" per position</td></tr>
  <tr><td>Block {ui("Repeat")}</td><td>counter (default <code>Nr</code>), with "for each item" the current item (default <code>Eintrag</code>), optionally a table</td>
      <td>the number of the pass, the item, one table row per pass with the captured values</td></tr>
  <tr><td>{ui("Attendance")}</td><td><code>Vorname</code>, <code>Nachname</code>, <code>arrivedAt</code>, <code>departedAt</code>, <code>autoClosed</code> and your {ui("Extra fields")}</td>
      <td>arrival and departure as date with time in ISO 8601 format, <code>autoClosed</code> as "true" or "false"</td></tr>
</table>
<p>In a flow you see the variables on the canvas cards as <code>{{Name}}</code>. Variables are shared across the whole workflow. A variable that
is created in an earlier step is available in all later ones.</p>

<h2>Rules for names</h2>
<ul>
  <li><b>Unique:</b> Each variable name may be used only once in a workflow. The editor reports duplicates with
      "Variable names must be unique across the workflow". New flow blocks automatically get a free name.</li>
  <li><b>Spelling:</b> Upper and lower case matter. <code>{{var:LicensePlate}}</code> and <code>{{var:licenseplate}}</code> are
      different variables. Conditions and lookups, however, compare values without regard to case.</li>
  <li><b>Characters:</b> We recommend letters, digits and the underscore, without spaces. The closing brace <code>}}</code> must not appear in a name,
      because it ends the placeholder. A dot is allowed and is used by lookups (<code>Article.Description</code>).</li>
  <li><b>Reserved:</b> For attendance, <code>Vorname</code>, <code>Nachname</code>, <code>arrivedAt</code>, <code>departedAt</code> and
      <code>autoClosed</code> are taken. Extra fields must not use these names.</li>
</ul>

<h2>When a variable does not exist or is empty</h2>
<ul>
  <li><b>Reference without a variable:</b> If a file name, subfolder, subject, text or list column refers to a variable that the
      workflow does not (or no longer) define, the editor shows "References to undefined variables" with the places. When sending,
      that part stays empty. The same happens when you rename or delete a field. When you delete, the app asks first if references still exist.</li>
  <li><b>In a flow:</b> If a block uses a variable that only gets a value further down in the flow, the card warns:
      "The variable … is used here but only gets a value further down in the flow. At this point it is still empty."
      Then move the block behind the place that sets the value.</li>
  <li><b>Empty when sending:</b> A placeholder without a value gives no text. Without a value, <code>LS_{{var:DeliveryNo}}.pdf</code> becomes <code>LS_.pdf</code>.
      So that two processes do not overwrite each other in that case, the app automatically appends the time and an ID of the process to a file name or
      subfolder with an empty variable, e.g. <code>LS__142305_1A2B3C.pdf</code>. In email subject and text the spot simply stays empty.</li>
  <li><b>Warning about identical names:</b> If file name and subfolder contain neither a date with time nor a variable, the editor points out that each
      new document replaces the previous one.</li>
</ul>

<h2>What values look like</h2>
<ul>
  <li><b>Everything is text.</b> Numbers and dates are text too. For calculating and comparing, the app reads them as a number or a date.</li>
  <li><b>Numbers:</b> Decimal comma and decimal point are recognized. "1.234,5" counts as 1234.5.</li>
  <li><b>Date in an input field</b> (type {ui("Date (picker)")}): The field always starts with today's date. The value is stored as <code>yyyy-MM-dd</code>,
      e.g. <code>2026-12-10</code>. You cannot change this format in the app. A default value has no effect on date fields.</li>
  <li><b>Date in a PDF field</b> (field type {ui("Date (picker)")}, see <a href="forms.html">PDF forms</a>): the default format is <code>dd.MM.yyyy</code>, e.g. <code>10.12.2026</code>.</li>
  <li><b>Comparing and calculating dates:</b> Conditions and {ui("Calculate")} understand <code>yyyy-MM-dd</code> and <code>dd.MM.yyyy</code>; {ui("Calculate")} also understands <code>d.M.yyyy</code>.
      Results of "Date plus days" take the format of the date entered (<code>yyyy-MM-dd</code> or <code>dd.MM.yyyy</code>).</li>
  <li><b>Yes/No:</b> Checkboxes, checklists and flags such as "attempts used up" give the German words "Ja" and "Nein", even in an English app.
      So compare with "Ja" or "Nein" in conditions.</li>
  <li><b>Lists and tables:</b> A multiple selection is a list. In a file name it is inserted separated by commas. A table (from Repeat,
      Look up, Checklist or Positions) has columns and rows. It is used for "for each item", "Calculate" (sum, count &hellip;), reports,
      CSV attachments and the rows of a SharePoint list.</li>
</ul>

<h2>Where you can use variables</h2>
<table>
  <tr><th>Place</th><th>What applies</th></tr>
  <tr><td>File name and subfolder of a destination</td>
      <td>All placeholders. The app replaces characters that are not allowed in values (<code>/ \\ : * ? " &lt; &gt; | # % &amp; {{ }}</code> and line breaks) with a hyphen.
      Path parts that consist only of dots become "-". See <a href="connections.html#placeholders">Connections</a>.</td></tr>
  <tr><td>Subject and text of an email (on the destination)</td>
      <td>All placeholders. The values stay unchanged (umlauts, "&amp;" etc.). In the subject, line breaks become a space, and it has at most 200 characters.</td></tr>
  <tr><td>Recipients of an email on the destination</td><td>Fixed addresses only, no placeholders.</td></tr>
  <tr><td>Block {ui("Send")}: additional recipients</td><td>A placeholder such as <code>{{var:CustomerMail}}</code> is allowed, several addresses separated by commas. They receive the email in addition.</td></tr>
  <tr><td>Texts in a flow</td><td>Titles, notices and texts of the blocks (e.g. Info) insert <code>{{var:Name}}</code> when displayed. Date and workflow name are not available there.</td></tr>
  <tr><td>Info block with {ui("Show captured values")}</td><td>Lists the values captured so far as a summary.</td></tr>
  <tr><td>Block {ui("If/Else")}</td>
      <td>Conditions check a variable ("is equal to", "contains", "is empty", "greater than" &hellip;). With {ui("Compare with another variable")} a variable also stands on the right.
      Enter the name here without braces.</td></tr>
  <tr><td>Block {ui("Calculate")}</td>
      <td>The values A and B are numbers, <code>{{var:&hellip;}}</code> or a date placeholder, e.g. <code>{{dd.MM.yyyy}}</code> for today. The result is a variable.
      Operations: numbers (e.g. {ui("Percent of")}, {ui("Round")}, {ui("Increase counter")}), columns of a table ({ui("Sum of a column")}, {ui("Number of rows")} &hellip;),
      dates ({ui("Date plus days")}, {ui("Days between two dates")}, {ui("Working days between two dates")}, {ui("Age in years")}) and text
      ({ui("Compose text")}, {ui("Mapping (value table)")}). If something cannot be calculated (no date, division by 0), the result is empty.</td></tr>
  <tr><td>Block {ui("Look up")}</td><td>The field {ui("Value to look up")} takes a placeholder, e.g. <code>{{var:ArticleNumber}}</code>.</td></tr>
  <tr><td>Block {ui("Selection")} with {ui("Answers from data list")}</td><td>The {ui("Filter value")} takes a placeholder, e.g. <code>{{var:Department}}</code>.</td></tr>
  <tr><td>Block {ui("Repeat")}</td><td>"n times" takes a number or <code>{{var:Count}}</code>. "For each item" takes the name of a list or table.</td></tr>
  <tr><td>Block {ui("Split pages")}</td><td>Page ranges may contain variables, e.g. <code>1-{{var:PagesPowerOfAttorney}}</code>.</td></tr>
  <tr><td>Block {ui("Fill template")}</td><td>One text with placeholders per field, e.g. <code>{{var:FirstName}} {{var:LastName}}</code>. See the next section.</td></tr>
  <tr><td>Block {ui("Create report")}, {ui("Positions")}</td><td>Choose variables and tables from the list of existing names.</td></tr>
  <tr><td>SharePoint list ({ui("Export values to a SharePoint list")})</td>
      <td>One {ui("Value template")} per column with variables, workflow placeholders and date patterns (see <a href="connections.html">Connections</a>).</td></tr>
  <tr><td>Display name in open processes</td><td>The app shows the first variable of the workflow that has a value (for workflows with scan or PDF, after the workflow name). So define
      first the variable by which you recognize a process, e.g. the license plate.</td></tr>
  <tr><td>Webhook</td><td>The app sends all variables of the process as <code>fields</code> (variable name and value).</td></tr>
</table>

<h2>Pre-filled values: what the app enters and what it does not</h2>
<h3>Default value and help text</h3>
<p>An input field has these settings: {ui("Label")}, {ui("Variable name")}, {ui("Type")}
({ui("Free text")}, {ui("Number")}, {ui("Date (picker)")}, {ui("Choice list")}), {ui("Required")} (on by default),
{ui("Choices")} (for a choice list), {ui("Format mask")} (for free text and number), {ui("Default value")} and {ui("Help text")}.</p>
<ul>
  <li>The {ui("Default value")} is already in the field in the kiosk; the person can change it. It only applies if there is no value yet.
      For date fields, today's date always applies.</li>
  <li>The {ui("Format mask")} validates the entry: <code>#</code> a digit, <code>A</code> an uppercase letter, <code>a</code> a letter,
      <code>?</code> any character, <code>*</code> any sequence, <code>\\</code> removes the special meaning of a character.
      <code>####</code> requires four digits, <code>PO-####</code> a number with a prefix. If the value does not match, the field reports
      "The value does not match the expected format" and the process does not continue.</li>
  <li>If a required field is empty, the person cannot continue. If a field is not {ui("Required")}, it may stay empty. A choice list without a single choice
      is not shown in the kiosk and counts as optional.</li>
  <li>In a flow, an input or capture screen shows an already set value again when the person goes back. In a loop, each new pass starts empty.</li>
</ul>

<h3>Fill in automatically in a PDF form (from 1.1.3)</h3>
<p>A text field of a PDF form can get a value when it is first opened: {ui("Today's date")}, {ui("Current time")}, {ui("Device name")},
{ui("Device location")}, {ui("Workflow name")} or a {ui("Fixed text")}. You set this in the step editor under {ui("Field types")} › {ui("Fill in automatically")};
with {ui("Editable in kiosk")} you decide whether the person may change the value. This setting does not insert variables from the flow.
Details under <a href="forms.html#field-types-and-prefill">Field types and Fill in automatically</a>.</p>

<h3>Fill template</h3>
<p>The block {ui("Fill template")} fills a PDF without a screen from the values of the process and stores it as a flat document, e.g. for an archive copy.
The order of sources for each field:</p>
<ol class="steps">
  <li>Table rows: with {ui("Table — optional")} filled in, row 2 of the column "Menge" fills the field <code>Menge_2</code> (also <code>Menge2</code> or <code>Menge 2</code>).</li>
  <li>Variable with the same name: if a PDF field is named like a variable, it takes its value automatically.</li>
  <li>Own mapping under {ui("Fields")}: a text with placeholders. It wins over the two other sources. If you leave the text box empty, the variable with the same name applies. If the text gives nothing after insertion (e.g. an empty variable), the field stays empty. Checkboxes take "Ja" or "Nein".</li>
</ol>
<p>With {ui("Insert signature")} you place a signature from a {ui("Signature")} block into a field. With {ui("Template per value")}, the block uses a different PDF depending on the language
of the process or the value of a variable; if no variant matches, the main template applies. The block {ui("PDF form")} offers this too.
If a {ui("Fill template")} block sits in the flow before the block that creates a value or a signature, the field stays empty. The card then warns you.</p>

<h3>What does not happen automatically</h3>
<ul>
  <li><b>Start inputs do not fill PDF fields.</b> A value from {ui("Inputs at run start")} is then available as a variable (for file names, email, conditions). The app does not write it into a field
      of the same name in a PDF form step. The person types it in again there. The kiosk opens the form as it is prepared in the template.
      Only the block {ui("Fill template")} writes values from the flow into a PDF. {ui("Fill in automatically")} (see above) only enters the date, time, device details,
      workflow name or a fixed text.</li>
  <li><b>Variables of a PDF form only take effect after filling it in.</b> The fields of a PDF form become variables when it is submitted. Before that they are empty.</li>
  <li><b>Variables apply within one process only.</b> A new process starts without values. Data lists are the exception: they apply to all processes (see <a href="data-lists.html">Data lists</a>).</li>
  <li><b>Values of a process are not shared between iPads</b>, except for a pause point that can be continued on other iPads (see <a href="flows.html">Flows</a>).</li>
</ul>

<h2>Examples</h2>
<table>
  <tr><th>Goal</th><th>Setting</th></tr>
  <tr><td>File a delivery note per supplier and day</td>
      <td>Subfolder <code>GoodsReceipt/{{var:Supplier}}</code>, file name <code>DeliveryNote_{{var:Supplier}}_{{yyyy-MM-dd_HHmmss}}.pdf</code></td></tr>
  <tr><td>Check a number and use it in the name</td>
      <td>Start input with variable name <code>OrderNo</code> and format mask <code>PO-####</code>; file name <code>{{var:OrderNo}}.pdf</code></td></tr>
  <tr><td>Email with a reference</td>
      <td>Subject <code>New report {{var:LicensePlate}} from {{dd.MM.yyyy}}</code>, text <code>Report for {{var:LicensePlate}} in workflow {{workflowName}}.</code></td></tr>
  <tr><td>Customer gets a copy</td>
      <td>In the block {ui("Send")} under additional recipients <code>{{var:CustomerMail}}</code>, if the destination is an email</td></tr>
  <tr><td>Continue a flow only for a high value</td>
      <td>{ui("Calculate")} with "Sum of a column" into the variable <code>Total</code>, then {ui("If/Else")} with the condition "Total greater than 500"</td></tr>
  <tr><td>Show an article from the list</td>
      <td>{ui("Look up")} with value to look up <code>{{var:ArticleNumber}}</code> and prefix <code>Article</code>; an info text then shows <code>{{var:Article.Description}}</code></td></tr>
</table>

<h2>When something does not look as expected</h2>
<ul>
  <li><b>The file name contains "-" instead of characters:</b> The app replaces characters that are not allowed in values. This is intended.</li>
  <li><b>The file name contains letters instead of a value:</b> Check whether <code>var:</code> is missing. A placeholder without <code>var:</code> counts as a date pattern.</li>
  <li><b>The placeholder is empty:</b> Check spelling and case of the name. On the canvas you see the warning about undefined variables.</li>
  <li><b>The flow takes the wrong path:</b> In "If/Else" the variable name is entered without braces. A variable that is not set counts as empty.</li>
  <li><b>A value is missing in the PDF of the template:</b> Is the field named like the variable? Otherwise create a mapping under {ui("Fields")}.</li>
</ul>
"""

PAGE = {
    "order": 35,
    "slug": {"de": "variablen.html", "en": "variables.html"},
    "de": {"nav": "Variablen", "title": "Variablen, Platzhalter und Vorbelegung",
           "desc": "Woher Variablen kommen, wie Sie Platzhalter wie {var:Name} in Dateinamen, E-Mails, Bedingungen und Vorlagen verwenden und was die App vorbelegt.",
           "body": DE},
    "en": {"nav": "Variables", "title": "Variables, placeholders and pre-filled values",
           "desc": "Where variables come from, how to use placeholders like {var:Name} in file names, emails, conditions and templates, and what the app pre-fills.",
           "body": EN},
}
