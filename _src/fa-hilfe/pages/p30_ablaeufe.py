from common import fig, ui

DE = f"""
<h2>Was ein Ablauf ist</h2>
<p>Ein Ablauf führt durch mehrere Bildschirme nacheinander: Fragen, Eingaben, Hinweise, Fotos, Scans und Unterschriften. Je nach
Antwort geht es auf einem eigenen Weg weiter, etwa „Neue Schäden?“ Ja → Fotos aufnehmen, Nein → weiter. Danach laufen die Wege
wieder zusammen. Am Ende entstehen Dokumente, die an Ihre Ziele gehen.</p>
<p>Abläufe gehören zur Stufe Pro (in der Startphase hat jeder Max, siehe <a href="lizenz.html">Lizenz</a>).</p>
{fig("de", "ablauf-kiosk", "Ablauf im Kiosk: Auswahl Neue Schäden", "Ein Bildschirm im Kiosk: eine Auswahl, deren Antwort den weiteren Weg bestimmt.")}

<h2 id="anlegen">Einen Ablauf anlegen</h2>
<p>Es gibt drei Wege zu einem Ablauf. Alle drei legen einen neuen, <strong>inaktiven</strong> Ablauf an und setzen die Stufe Pro voraus.</p>
<ol class="steps">
  <li>{ui("Workflows")} › <kbd>+</kbd> › {ui("Ablauf (mit Bedingungen)")} legt einen leeren Ablauf an und öffnet den Editor.</li>
  <li>{ui("Workflows")} › <kbd>+</kbd> › {ui("Ablauf aus Vorlage …")} legt einen fertigen Ablauf an (siehe <a href="#vorlagen">Vorlagen</a>).
      Tragen Sie danach an den Bausteinen {ui("Senden")} Ihre Ziele ein und passen Sie die Texte an.</li>
  <li>Ein vorhandener, klassischer Workflow lässt sich in einen Ablauf umwandeln (siehe <a href="#umwandeln">Klassischen Workflow umwandeln</a>).</li>
</ol>
<p>Im Editor ergänzen Sie mit {ui("Baustein hinzufügen")} Bausteine aus den Gruppen {ui("Bildschirme")}, {ui("Logik")} und
{ui("Dokumente und Senden")}. Probieren Sie den Ablauf mit dem {ui("Testlauf")} aus (siehe <a href="#testlauf">unten</a>) und aktivieren Sie ihn dann.</p>
{fig("de", "ablauf-editor", "Ablauf-Editor im Kompaktmodus", "Der Ablauf-Editor (Ansicht kompakt): von oben nach unten so, wie der Kiosk die Bildschirme zeigt.")}

<h2 id="vorlagen">Vorlagen</h2>
<p>{ui("Ablauf aus Vorlage …")} bietet fünf fertige Abläufe. Jede Vorlage wird als neuer, inaktiver Ablauf angelegt und lässt sich
danach frei ändern.</p>
{fig("de", "ablauf-vorlagen", "Auswahl „Ablauf aus Vorlage“", "„Ablauf aus Vorlage“: fünf fertige Abläufe zum Anpassen. Die Vorlage wird als neuer, inaktiver Ablauf angelegt.", kind="sheet")}
<table>
  <tr><th>Vorlage</th><th>Was sie zeigt</th></tr>
  <tr><td>{ui("Besucheranmeldung (mehrsprachig)")}</td><td>Sprachwahl (Deutsch, English, Türkçe), Angaben, Sicherheitshinweise mit Bestätigung, Unterschrift, Besucherausweis als Bericht</td></tr>
  <tr><td>{ui("Unterweisung mit Quiz")}</td><td>Info-Seiten, Quiz mit Bestehensgrenze, Wiederholung bei Nichtbestehen, Nachweis mit Unterschrift</td></tr>
  <tr><td>{ui("Schadens- und Unfallmeldung")}</td><td>Art, Ort, Beschreibung, Fotos; bei Personenschaden ein Erste-Hilfe-Hinweis; Meldung als PDF</td></tr>
  <tr><td>{ui("Wareneingang mit Prüfung")}</td><td>Lieferschein scannen (OCR), Sichtprüfung als Prüfliste mit Mängelfotos, Unterschrift, alles in ein PDF</td></tr>
  <tr><td>{ui("Übergabe mit zwei Unterschriften")}</td><td>Partner A unterschreibt, Haltepunkt, Partner B setzt später fort und unterschreibt</td></tr>
</table>

<h2 id="umwandeln">Klassischen Workflow umwandeln</h2>
<p>In der Liste unter {ui("Workflows")} wischen Sie einen klassischen Workflow nach links (oder halten ihn gedrückt) und tippen auf
{ui("Als Ablauf")}. Die App legt eine <strong>Kopie</strong> als Ablauf an, der Name endet auf „(Ablauf)“. Der Ablauf ist inaktiv, das
Original bleibt unverändert. Scan- und PDF-Formular-Schritte werden zu Bausteinen, die Ziele zu {ui("Senden")}-Bausteinen. Was sich nicht
übernehmen ließ, nennt die App in einem Hinweis. Für Anwesenheits-Workflows und Abläufe gibt es {ui("Als Ablauf")} nicht.</p>

<h2 id="bausteine">Die Bausteine</h2>
<p>Der Katalog hat 22 Bausteine in drei Gruppen. Die Tabellen geben den Überblick, danach folgt jeder Baustein mit seinen Optionen.</p>
{fig("de", "ablauf-bausteine", "Dialog „Baustein hinzufügen“", "Ein Tipp auf „+“ zwischen zwei Bausteinen öffnet die Auswahl aller Bausteine, nach Gruppen sortiert.", kind="sheet")}

<h3>Gruppe {ui("Bildschirme")}</h3>
<p>Diese Bausteine zeigen einen Bildschirm im Kiosk.</p>
<table>
  <tr><th>Baustein</th><th>Wofür</th></tr>
  <tr><td>{ui("Auswahl")}</td><td>Frage mit großen Knöpfen, auch Mehrfachauswahl, auf Wunsch mit eigenem Weg je Antwort oder als Sprachwahl</td></tr>
  <tr><td>{ui("Eingabe")}</td><td>Eingabefelder für Text, Zahl, Datum oder Auswahlliste</td></tr>
  <tr><td>{ui("Info")}</td><td>Hinweis, Warnung oder Notfall, auf Wunsch mit Bestätigung, Wartezeit oder Übergabe an eine andere Person</td></tr>
  <tr><td>{ui("PDF-Formular")}</td><td>Ein PDF-Formular im Kiosk ausfüllen und unterschreiben</td></tr>
  <tr><td>{ui("Dokument scannen")}</td><td>Papierdokument mit der Kamera scannen, mit Prüfung und OCR</td></tr>
  <tr><td>{ui("Fotos")}</td><td>Ein oder mehrere Fotos aufnehmen</td></tr>
  <tr><td>{ui("Code scannen")}</td><td>Barcode oder QR-Code in eine Variable lesen</td></tr>
  <tr><td>{ui("Unterschrift")}</td><td>Unterschrift mit Erklärung, ergibt eine Signaturseite</td></tr>
  <tr><td>{ui("Prüfliste / Quiz")}</td><td>Ja/Nein-Punkte, bei „Nein“ Kommentar oder Foto; als Quiz mit Bestehensgrenze</td></tr>
  <tr><td>{ui("Positionen")}</td><td>Zeilen aus einer Tabelle oder Liste mit Ist-Menge oder Haken, Abweichung mit Grund</td></tr>
</table>

<h3>Gruppe {ui("Logik")}</h3>
<p>Diese Bausteine steuern den Weg. Sie zeigen meist keinen eigenen Bildschirm.</p>
<table>
  <tr><th>Baustein</th><th>Wofür</th></tr>
  <tr><td>{ui("Wenn/Sonst")}</td><td>Verzweigen je nach erfassten Werten</td></tr>
  <tr><td>{ui("Wiederholen")}</td><td>Bausteine mehrmals durchlaufen: weitere hinzufügen, für jedes Element oder n-mal</td></tr>
  <tr><td>{ui("Berechnen")}</td><td>Zahlen, Summen, Datum, Text oder Zuordnung in eine Variable</td></tr>
  <tr><td>{ui("Nachschlagen")}</td><td>In einer Datenliste (CSV) oder SharePoint-Liste per Schlüssel suchen, mit Weg „nicht gefunden“</td></tr>
  <tr><td>{ui("Zurück zu")}</td><td>Zu einem früheren Bildschirm zurückspringen, z.&nbsp;B. um erneut zu scannen</td></tr>
  <tr><td>{ui("Haltepunkt")}</td><td>Vorgang speichern; eine andere Person setzt ihn später fort</td></tr>
  <tr><td>{ui("Ende")}</td><td>Ablauf hier beenden: abschließen oder abbrechen</td></tr>
</table>

<h3>Gruppe {ui("Dokumente und Senden")}</h3>
<p>Diese Bausteine erzeugen, verändern und verschicken Dokumente.</p>
<table>
  <tr><th>Baustein</th><th>Wofür</th></tr>
  <tr><td>{ui("Zusammenführen")}</td><td>Mehrere Dokumente zu einem PDF zusammenfügen</td></tr>
  <tr><td>{ui("Seiten trennen")}</td><td>Seiten eines Dokuments auf mehrere Dokumente aufteilen</td></tr>
  <tr><td>{ui("Bericht erzeugen")}</td><td>PDF aus Werten, Tabellen und Fotos, z.&nbsp;B. Teilnehmerliste, Quittung, Mängelliste</td></tr>
  <tr><td>{ui("Vorlage befüllen")}</td><td>Ein weiteres PDF-Formular ohne Eingabe aus den Werten füllen, z.&nbsp;B. Archivfassung oder Ausweis</td></tr>
  <tr><td>{ui("Senden")}</td><td>Dokumente oder Werte an Ihre Ziele zustellen</td></tr>
</table>
<p>Tippen Sie im Editor auf einen Baustein, um seine Optionen zu öffnen. Mit {ui("Baustein löschen")} am Ende der Maske entfernen Sie ihn.</p>

<h3 id="b-auswahl">{ui("Auswahl")}</h3>
<p>Eine Frage mit Antworten als große Knöpfe, zum Beispiel für das Anliegen oder die Sprache.</p>
<ul>
  <li>{ui("Titel")} und ein optionaler Hinweis unter dem Titel.</li>
  <li>{ui("Antworten")}: je Antwort ein Text und ein Symbol, eine Flagge oder ein eigenes Emoji. {ui("Gespeicherter Wert (leer = Antworttext)")} legt fest, was in der Variable und in Bedingungen steht, unabhängig von der Anzeigesprache.</li>
  <li>{ui("Ergebnis-Variable")}: Name der Variable für die Antwort.</li>
  <li>{ui("Mehrfachauswahl")}: mehrere Antworten sind möglich. Dann ist kein eigener Weg je Antwort möglich.</li>
  <li>{ui("Eigener Weg je Antwort")}: unter der Auswahl erscheint je Antwort ein Weg, der nur bei dieser Antwort läuft. Danach laufen alle Wege wieder zusammen.</li>
  <li>{ui("Antwort erforderlich")}: ist standardmäßig an.</li>
  <li>{ui("Als Sprache des Vorgangs verwenden")} und je Antwort {ui("Sprachcode, z.B. en")}: macht aus der Auswahl eine Sprachwahl (siehe <a href="#mehrsprachig">Mehrsprachige Abläufe</a>).</li>
  <li>{ui("Antworten aus Datenliste")}: Die Antworten kommen aus einer Spalte einer Datenliste, auf Wunsch gefiltert ({ui("Filtern nach Spalte")} mit einem Filterwert wie <code>{{var:Abteilung}}</code>). Dann entfallen feste Antworten und eigene Wege. Mehr dazu auf der Seite <a href="datenlisten.html">Datenlisten</a>.</li>
</ul>

<h3 id="b-eingabe">{ui("Eingabe")}</h3>
<p>Ein Bildschirm mit einem oder mehreren Eingabefeldern. Neben {ui("Titel")} und Hinweis legen Sie die Felder an. Je Feld gibt es:</p>
<ul>
  <li>Bezeichnung (über dem Feld) und Variablenname (als <code>{{var:Name}}</code> nutzbar).</li>
  <li>{ui("Typ")}: {ui("Freitext")}, {ui("Zahl")}, {ui("Datum")} oder {ui("Auswahlliste")}. Bei der Auswahlliste tragen Sie die Auswahlmöglichkeiten ein, eine je Zeile.</li>
  <li>{ui("Erforderlich")}: ist standardmäßig an.</li>
  <li>Format-Maske, die die Eingabe prüft: <code>#</code> Ziffer, <code>A</code> Großbuchstabe, <code>a</code> beliebiger Buchstabe, <code>?</code> beliebiges Zeichen, <code>*</code> beliebige Folge. Beispiel: <code>PO-####</code>.</li>
  <li>Standardwert (im Kiosk vorausgefüllt) und Hilfetext (im Kiosk unter dem Feld).</li>
</ul>

<h3 id="b-info">{ui("Info")}</h3>
<p>Ein Text für Hinweise, Unterweisungen, Übergaben oder eine Zusammenfassung.</p>
<ul>
  <li>{ui("Titel")}, Text und {ui("Darstellung")}: {ui("Normal")}, {ui("Hinweis")}, {ui("Warnung")} oder {ui("Notfall")}.</li>
  <li>{ui("Erfasste Werte anzeigen")}: zeigt die bisher erfassten Werte auf dem Bildschirm.</li>
  <li>{ui("Bestätigung verlangen")}: Der Besucher muss bestätigen, bevor es weitergeht. Der Text der Bestätigung lässt sich ändern. In einer optionalen Variable wird der Zeitpunkt gespeichert.</li>
  <li>Wartezeit: „Weiter“ ist erst nach einer Zeit von 5 bis 300 Sekunden möglich (Standard: sofort). Mit „Automatisch weiter“ geht es nach 5 bis 600 Sekunden von selbst weiter (Standard: aus).</li>
  <li>{ui("Übergabe an eine andere Person")}: für Texte wie „Bitte bringen Sie das iPad zurück zur Rezeption“. Mit {ui("Weiter nur mit Admin-PIN")} kann nur das Personal weitertippen.</li>
</ul>

<h3 id="b-pdfformular">{ui("PDF-Formular")}</h3>
<p>Ein PDF-Formular, das im Kiosk ausgefüllt und unterschrieben wird. Die Optionen entsprechen dem PDF-Formular-Schritt eines Workflows
(siehe <a href="formulare.html">Formulare</a>). Gesendet wird nicht hier, sondern mit einem {ui("Senden")}-Baustein. Mit „Vorlage je Wert“ kann
je Sprache des Vorgangs oder je Wert einer Variable ein anderes PDF gelten. Passt kein Wert, gilt die Hauptvorlage.</p>

<h3 id="b-scan">{ui("Dokument scannen")}</h3>
<p>Ein Papierdokument wird mit der Kamera gescannt.</p>
<ul>
  <li>{ui("Titel")} (leer = Dokumentname), Anleitung und {ui("Erforderlich")} (Standard: an).</li>
  <li>{ui("Dokumentname — für Zusammenführen, Senden und {stepName}")}: unter diesem Namen steht das Dokument später in den Bausteinen {ui("Zusammenführen")} und {ui("Senden")} bereit.</li>
  <li>{ui("Seiten, Prüfungen und OCR-Zonen")}: öffnet dieselben Einstellungen wie ein Scan-Schritt (siehe <a href="scannen.html">Dokumente scannen</a>).</li>
  <li>Scan-Versuche: Standardmäßig darf der Besucher beliebig oft neu scannen, wenn ein Scan abgelehnt wird. Sie können auf 1 bis 10 Versuche begrenzen. Dann nennen Sie eine Variable „Versuche aufgebraucht“, die danach „Ja“ enthält. Mit {ui("Wenn/Sonst")} leiten Sie solche Fälle auf einen anderen Weg.</li>
</ul>

<h3 id="b-fotos">{ui("Fotos")}</h3>
<p>Ein Bildschirm zum Aufnehmen von Fotos. Die Fotos werden ein PDF.</p>
<ul>
  <li>Dokumentname für das PDF, Titel, Anleitung und {ui("Erforderlich")}.</li>
  <li>{ui("Mindestens")} (ab 1) und {ui("Höchstens")} (bis zu 30) Fotos. Eine neue Foto-Seite startet mit mindestens 1 und höchstens 10 Fotos.</li>
  <li>{ui("Feste Positionen — optional, durch Komma getrennt")}, z.&nbsp;B. „Front, Heck, Links, Rechts“. Dann fragt der Kiosk die Fotos der Reihe nach ab („Foto aufnehmen: Front“).</li>
</ul>

<h3 id="b-code">{ui("Code scannen")}</h3>
<p>Liest Barcodes und QR-Codes mit der Kamera in eine Variable. Der Code lässt sich auch von Hand eingeben. Sie legen Titel, Anleitung,
{ui("Erforderlich")} und den Namen der Variable fest.</p>

<h3 id="b-unterschrift">{ui("Unterschrift")}</h3>
<p>Eine Unterschriftsseite mit Erklärung. Sie legen den Titel, die Erklärung über dem Unterschriftsfeld und eine Rolle unter der Unterschrift
fest (z.&nbsp;B. „Kunde“). Das Ergebnis ist eine Seite mit Erklärung, Unterschrift, Rolle und Zeitpunkt. Der Dokumentname der Signaturseite
(Standard „Unterschrift“) dient dem Zusammenführen mit anderen Dokumenten. In einer optionalen Variable wird der Zeitpunkt gespeichert.</p>

<h3 id="b-pruefliste">{ui("Prüfliste / Quiz")}</h3>
<p>Eine Liste von Prüfpunkten, die mit „Ja“, „Nein“ oder „entfällt“ beantwortet werden. Als Quiz gelten richtige Antworten und eine Bestehensgrenze.</p>
<ul>
  <li>{ui("Titel")}, Hinweis und die Prüfpunkte (jeweils Text, optional eine eigene Variable für die Antwort).</li>
  <li>{ui("„Entfällt“ anbieten")}: ist standardmäßig an.</li>
  <li>{ui("Bei „Nein“ Kommentar verlangen")} und {ui("Bei „Nein“ Foto verlangen")}: Ohne den Kommentar bzw. das Foto lässt sich die Seite nicht abschließen. Die Fotos ergeben ein Dokument mit dem eingestellten Namen.</li>
  <li>{ui("Quiz (richtige Antworten, Bestehensgrenze)")}: je Prüfpunkt legen Sie die richtige Antwort „Ja“ oder „Nein“ fest. {ui("Bestanden ab n richtigen Antworten")} setzt die Grenze.</li>
  <li>Ergebnis-Variablen: Anzahl „Nein“ (z.&nbsp;B. Mängel), Punktzahl (nur Quiz), „bestanden“ mit Ja/Nein und optional eine Tabelle aller Antworten mit den Spalten Punkt, Antwort und Kommentar.</li>
</ul>
<p>Ohne Quiz gilt „bestanden“, wenn kein Punkt mit „Nein“ beantwortet wurde. Ein nicht bestandenes Quiz wiederholen Sie mit {ui("Wenn/Sonst")} und {ui("Zurück zu")}. Die Vorlage {ui("Unterweisung mit Quiz")} zeigt das.</p>

<h3 id="b-positionen">{ui("Positionen")}</h3>
<p>Zeilen aus einer Tabelle oder Liste werden mit Ist-Menge oder Haken erfasst, zum Beispiel die Positionen eines Lieferscheins.</p>
<ul>
  <li>{ui("Erfassung")}: {ui("Ist-Menge eingeben")} oder {ui("Abhaken")}.</li>
  <li>Quelle: eine Tabellen-Variable (z.&nbsp;B. aus {ui("Nachschlagen")}), mit den Spalten für Bezeichnung und optional Soll-Menge. Ohne Variable tragen Sie feste Positionen ein, eine je Zeile.</li>
  <li>Einheit (optional). {ui("Ist mit Soll vorbelegen")} (Standard: an) trägt die Soll-Menge als Ist-Menge vor.</li>
  <li>Bei Abweichung: {ui("Kommentar verlangen")} (Standard: an) und {ui("Foto verlangen")} (Standard: aus, mit Dokumentname der Fotos).</li>
  <li>Ergebnis: eine Tabelle mit allen Spalten der Quelle plus Ist, Abweichung und Kommentar, eine Variable für die Summe, eine für die Gesamtabweichung in Prozent und eine für die Anzahl abweichender Positionen.</li>
</ul>
<p>Beispiel: „Wenn AbweichungProzent größer als 5, dann Mail an die Disposition“.</p>

<h3 id="b-wenn">{ui("Wenn/Sonst")}</h3>
<p>Verzweigt je nach erfassten Werten. Jeder Fall hat eine Bezeichnung (optional), eine oder mehrere Bedingungen und einen eigenen Weg. Der erste
zutreffende Fall läuft, sonst der Weg {ui("Sonst")}.</p>
<ul>
  <li>Bedingung: eine Variable, ein Vergleich und ein Wert. Vergleiche: {ui("ist gleich")}, {ui("ist ungleich")}, {ui("enthält")}, {ui("enthält nicht")}, {ui("ist leer")}, {ui("ist ausgefüllt")}, {ui("größer als")}, {ui("größer oder gleich")}, {ui("kleiner als")}, {ui("kleiner oder gleich")}.</li>
  <li>{ui("Mit anderer Variable vergleichen")}: Der Vergleichswert ist dann eine zweite Variable.</li>
  <li>Bei mehreren Bedingungen: {ui("Alle müssen zutreffen")} oder {ui("Eine genügt")}.</li>
  <li>Zahlen (auch mit Komma) und Daten werden als solche verglichen. Bei Mehrfachauswahl prüft „enthält“, ob die Antwort gewählt wurde.</li>
</ul>

<h3 id="b-wiederholen">{ui("Wiederholen")}</h3>
<p>Die Bausteine im Weg {ui("Je Durchlauf")} laufen mehrmals. Der Kiosk zeigt dabei z.&nbsp;B. „2 von 5“.</p>
<ul>
  <li>{ui("Weitere hinzufügen?")}: Nach jedem Durchlauf erscheint eine Frage (z.&nbsp;B. „Weitere Person hinzufügen?“). Höchstens 1 bis 200 Durchläufe (Standard 20).</li>
  <li>{ui("Für jedes Element")}: Der Weg läuft für jeden Eintrag einer Liste oder Tabelle, z.&nbsp;B. aus einer Mehrfachauswahl. Eine Variable enthält den aktuellen Eintrag (Standard „Eintrag“).</li>
  <li>{ui("n-mal")}: feste Anzahl oder <code>{{var:Anzahl}}</code> (Standard 1).</li>
  <li>Eine Variable für die Nummer des Durchlaufs (Standard „Nr“).</li>
  <li>Optional ein Tabellenname: Jeder Durchlauf wird eine Zeile mit den Werten der Bausteine in der Schleife. Dokumente aus der Schleife werden je Name gesammelt: {ui("Zusammenführen")} nimmt alle, {ui("Senden")} schickt jedes einzeln (nummeriert).</li>
</ul>

<h3 id="b-berechnen">{ui("Berechnen")}</h3>
<p>Ein Assistent statt einer Formelsprache: Sie wählen eine Berechnung, geben die Werte an und nennen die Ergebnis-Variable. Werte dürfen
<code>{{var:…}}</code> enthalten. Zahlen dürfen ein Dezimalkomma haben, Daten sind TT.MM.JJJJ oder JJJJ-MM-TT. Ist ein Wert nicht berechenbar, bleibt das
Ergebnis leer. Prüfen Sie das mit {ui("Wenn/Sonst")} und „ist leer“.</p>
<table>
  <tr><th>Gruppe</th><th>Berechnungen</th></tr>
  <tr><td>Zahlen</td><td>{ui("Addieren")}, {ui("Subtrahieren")}, {ui("Multiplizieren")}, {ui("Dividieren")}, {ui("Prozent von")}, {ui("Runden")}, {ui("Zähler erhöhen")}</td></tr>
  <tr><td>Tabellenspalte</td><td>{ui("Summe einer Spalte")}, {ui("Anzahl Zeilen")}, {ui("Minimum einer Spalte")}, {ui("Maximum einer Spalte")}, {ui("Durchschnitt einer Spalte")} (aus einer Tabelle, z.&nbsp;B. von {ui("Wiederholen")})</td></tr>
  <tr><td>Datum</td><td>{ui("Datum plus Tage")} (auch negativ), {ui("Tage zwischen zwei Daten")}, {ui("Arbeitstage zwischen zwei Daten")}, {ui("Alter in Jahren")} (am Stichtag, leer = heute)</td></tr>
  <tr><td>Text</td><td>{ui("Text zusammensetzen")} aus Platzhaltern, {ui("Zuordnung (Wertetabelle)")} (z.&nbsp;B. Mietvertrag → MV, mit einem Wert {ui("Ohne Treffer")}; Groß-/Kleinschreibung wird ignoriert)</td></tr>
</table>
<p>Für „heute“ nutzen Sie ein Datums-Token wie <code>{{dd.MM.yyyy}}</code>. Bei Zahlen und Tabellen stellen Sie die Nachkommastellen ein (0 bis 6, Standard 2).</p>

<h3 id="b-nachschlagen">{ui("Nachschlagen")}</h3>
<p>Sucht per Schlüssel in einer Datenliste und liefert die Werte der Zeile. Es gibt zwei Wege: {ui("Gefunden")} und {ui("Nicht gefunden")}.
Bausteine für „nicht gefunden“ fügen Sie in der Ablauf-Übersicht ein, z.&nbsp;B. einen Hinweis mit {ui("Zurück zu")}.</p>
<ul>
  <li>{ui("Quelle")}: {ui("Datenliste (CSV)")} (funktioniert offline) oder {ui("SharePoint-Liste (online)")} (Stufe Max, braucht eine SharePoint-Verbindung; wird beim Erreichen frisch gelesen).</li>
  <li>{ui("Suchen in Spalte")} und {ui("Gesuchter Wert — z.B. {var:Artikelnummer}")}. Groß-/Kleinschreibung und Leerzeichen am Rand werden ignoriert.</li>
  <li>{ui("Ergebnis")}: {ui("Erste passende Zeile")} liefert je Spalte eine Variable <code>{{var:Präfix.Spalte}}</code>. {ui("Alle passenden Zeilen (Tabelle)")} liefert eine Tabelle, die z.&nbsp;B. {ui("Positionen")} oder {ui("Wiederholen")} weiterverwenden.</li>
  <li>Bei einer Online-Liste ohne Verbindung kann der Besucher es erneut versuchen oder „ohne Liste weiter“ wählen, das zählt wie „nicht gefunden“.</li>
</ul>
<p>Datenlisten pflegen Sie unter {ui("Datenlisten verwalten")}, siehe <a href="datenlisten.html">Datenlisten</a>.</p>

<h3 id="b-zurueck">{ui("Zurück zu")}</h3>
<p>Springt zu einem früheren Bildschirm des Ablaufs, z.&nbsp;B. um erneut zu scannen oder ein Quiz zu wiederholen. Sie wählen das Ziel unter den
früheren Bildschirmen. {ui("Höchstens n×")} begrenzt die Versuche (1 bis 20, Standard 3). Mit 0 gilt {ui("Beliebig oft")}.
Sind die Versuche aufgebraucht, läuft der Weg {ui("Wenn keine Versuche mehr übrig sind")}, z.&nbsp;B. mit einem Hinweis und einem Abbruch.</p>

<h3 id="b-haltepunkt">{ui("Haltepunkt")}</h3>
<p>Speichert den Vorgang. Eine andere Person setzt ihn später fort. Mehr dazu unter <a href="#pausieren">Pausieren und fortsetzen</a>.</p>
<ul>
  <li>{ui("Titel in „Offene Vorgänge“")}, z.&nbsp;B. „Wartet auf Freigabe“, und ein Text auf dem Bildschirm.</li>
  <li>{ui("Bisherige Sendungen jetzt als Zwischenstand senden")}: Ein späteres Senden an dasselbe Ziel ersetzt den Zwischenstand (Einstellung „Überschreiben“).</li>
  <li>{ui("Fortsetzen nur mit Admin-PIN")}.</li>
  <li>{ui("Auch auf anderen iPads fortsetzbar")}: siehe <a href="#pausieren">Pausieren und fortsetzen</a>.</li>
</ul>

<h3 id="b-ende">{ui("Ende")}</h3>
<p>Beendet den Ablauf an dieser Stelle.</p>
<ul>
  <li>{ui("Abbrechen (nichts senden)")}: verwirft alle gesammelten Sendungen. Ohne diese Option schließt der Ablauf ab.</li>
  <li>{ui("Text auf dem Abschluss-Bildschirm")}.</li>
  <li>„Zurück zum Start nach n s“: 5 bis 120 Sekunden in Schritten von 5 (Standard 5 s).</li>
</ul>
<p>Endet der Ablauf ohne diesen Baustein, gilt er am Ende der Liste als abgeschlossen. Gesendet wird bei „Ende“.</p>

<h3 id="b-zusammenfuehren">{ui("Zusammenführen")}</h3>
<p>Fügt mehrere Dokumente zu einem PDF zusammen. Sie wählen die Dokumente mit {ui("Dokument hinzufügen")} und bringen sie in die gewünschte
Reihenfolge. {ui("Name des Ergebnisses")} ist der Name des neuen Dokuments (Vorgabe „Gesamtdokument“), das dann z.&nbsp;B. {ui("Senden")} verwendet.
Ein Dokument, das im Vorgang nicht entstanden ist (etwa weil ein anderer Weg lief), wird übersprungen.</p>

<h3 id="b-trennen">{ui("Seiten trennen")}</h3>
<p>Teilt die Seiten eines Dokuments auf mehrere neue Dokumente auf. Sie wählen das Dokument und legen je Teil die Seiten und den
{ui("Name des Teils")} fest. Eine neue Vorlage enthält zwei Teile: Seite 1 und die restlichen Seiten (<code>2-</code>).</p>
<ul>
  <li>Einzelne Seite: <code>1</code>. Bereich: <code>2-5</code>.</li>
  <li>Bis zum Ende: <code>2-</code> oder <code>ab 2</code>. Bis Seite 3: <code>bis 3</code>.</li>
  <li>Letzte Seite: <code>-1</code> oder <code>letzte</code>.</li>
  <li>Mehrere Angaben mit Komma: <code>1,3</code>. Auch mit Variablen: <code>1-{{var:Seiten}}</code>.</li>
</ul>
<p>Beispiel: Seite 1 geht an die Buchhaltung, der Rest ins Archiv.</p>

<h3 id="b-bericht">{ui("Bericht erzeugen")}</h3>
<p>Erzeugt ein PDF aus erfassten Werten, Tabellen und Bildern, z.&nbsp;B. eine Teilnehmerliste, eine Quittung, eine Mängelliste oder einen Besucherausweis.</p>
<ul>
  <li>{ui("Überschrift — mit {var:…}")}, {ui("Einleitung — optional")}, {ui("Fußzeile — optional")} und {ui("Dokumentname")} (Vorgabe „Bericht“).</li>
  <li>{ui("Werte")}: Wählen Sie, welche Variablen erscheinen. Nichts gewählt = alle erfassten Werte in der Reihenfolge des Ablaufs.</li>
  <li>{ui("Tabellen")}: Wählen Sie Tabellen, z.&nbsp;B. aus {ui("Wiederholen")}, {ui("Prüfliste / Quiz")}, {ui("Positionen")} oder {ui("Nachschlagen")} (alle passenden Zeilen).</li>
  <li>{ui("Bilder")}: Wählen Sie Dokumente, deren Fotos oder Unterschriften als Bilder in den Bericht kommen. Bei Dokumenten aus einer Schleife kommen alle Einträge.</li>
</ul>

<h3 id="b-vorlage-befuellen">{ui("Vorlage befüllen")}</h3>
<p>Füllt ein ausfüllbares PDF im Hintergrund, ohne eigenen Bildschirm, aus den erfassten Werten. Das Ergebnis ist ein flaches PDF, z.&nbsp;B. eine Archivfassung neben der Gast-Fassung. Sie wählen beim Einfügen die PDF-Datei. Dann legen Sie den Dokumentnamen fest.</p>
<ul>
  <li>Felder: Heißen Variable und PDF-Feld gleich, füllt die App das Feld automatisch. Andere Felder ordnen Sie mit <code>{{var:Name}}</code> zu. Ankreuzfelder nehmen „Ja“ oder „Nein“.</li>
  <li>Unterschriften aus einem {ui("Unterschrift")}-Baustein können als Bild in ein Feld.</li>
  <li>Tabellenzeilen (z.&nbsp;B. aus {ui("Wiederholen")} oder {ui("Positionen")}) füllen nummerierte Felder: Spalte „Menge“, Zeile 2 → Feld <code>Menge_2</code> oder <code>Menge2</code>.</li>
  <li>{ui("Vorlage je Wert")}: Mit {ui("Vorlage wählen nach")} wählen Sie je {ui("Sprache des Vorgangs")} oder je Wert einer Variable ein anderes PDF. Passt kein Wert, gilt die Hauptvorlage.</li>
</ul>

<h3 id="b-senden">{ui("Senden")}</h3>
<p>Stellt Dokumente oder Werte an Ihre Ziele zu. Gesendet wird bei „Ende“, bei einem Haltepunkt als Zwischenstand oder, mit {ui("Sofort senden")}, sofort. Steht der Baustein in einem Weg, wird nur gesendet, wenn der Weg durchlaufen wurde.</p>
<ul>
  <li>Dokumente: Sie wählen, welche Dokumente des Ablaufs gesendet werden. Ohne Dokument gehen nur die Werte hinaus: an Webhooks die Werte, an E-Mail-Ziele Betreff und Text des Ziels.</li>
  <li>{ui("Als Einzelbilder (JPEG je Seite)")}: sendet jede Seite als JPEG statt als PDF.</li>
  <li>{ui("Zustellziele")}: die Ziele dieses Bausteins. <code>{{stepName}}</code> im Dateinamen steht für den Dokumentnamen.</li>
  <li>{ui("Zusätzliche Empfänger als Blindkopie (BCC) — optional")}, z.&nbsp;B. <code>{{var:E-Mail}}</code>: geht an E-Mail-Ziele als Blindkopie.</li>
  <li>{ui("Tabellen als CSV")}: gewählte Tabellen gehen als CSV-Datei an die Ziele (für Excel mit „;“ und UTF-8). <code>{{stepName}}</code> ist dann der Tabellenname.</li>
  <li>{ui("SharePoint-Listenzeile schreiben")}: schreibt eine Zeile in eine SharePoint-Liste, auf Wunsch je Zeile einer Tabelle ({ui("Je Zeile der Tabelle")}). Mit {ui("Vorhandene Zeile aktualisieren")} und einer Schlüsselspalte wird die Zeile mit gleichem Wert aktualisiert, sonst neu angelegt. Die Spaltenzuordnung gilt für den ganzen Workflow.</li>
  <li>{ui("Sofort senden")}: Die Sendung wird beim Erreichen des Bausteins eingereiht, nicht erst bei „Ende“. So sehen z.&nbsp;B. andere iPads einen Status gleich, oder eine Alarm-Mail geht sofort hinaus. „Zurück“ und „Abbrechen“ nehmen eine solche Sendung nicht mehr zurück.</li>
</ul>
<p>Ein Ablauf lässt sich ohne {ui("Senden")}-Baustein mit mindestens einem Ziel nicht aktivieren.</p>

<h2 id="wege">Wege und Verschachtelung</h2>
<p>{ui("Auswahl")}, {ui("Wenn/Sonst")}, {ui("Wiederholen")}, {ui("Nachschlagen")} und {ui("Zurück zu")} arbeiten mit eigenen Wegen. Wege laufen danach
automatisch wieder zusammen. Wege können bis zu drei Ebenen tief ineinander liegen. Über das Menü {ui("Ansicht")} klappen Sie Wege ein und aus
({ui("Alle Wege einklappen")}), stellen sie nebeneinander oder untereinander ({ui("Wege nebeneinander")}, {ui("Wege untereinander")}) und schalten
auf {ui("Kompakt")}.</p>

<h2 id="variablen">Variablen im Ablauf</h2>
<p>Viele Bausteine speichern, was erfasst wurde, in einer <strong>Variable</strong>. Andere Bausteine lesen diese Variablen und verwenden sie in
Texten, Bedingungen, Berechnungen, Berichten, Dateinamen und PDF-Feldern. Eine Variable schreiben Sie als <code>{{var:Name}}</code>.</p>
<ul>
  <li>Erzeugt werden Variablen von {ui("Auswahl")}, {ui("Eingabe")} (je Feld), {ui("Code scannen")}, {ui("Prüfliste / Quiz")}, {ui("Positionen")}, {ui("Berechnen")}, {ui("Nachschlagen")} und {ui("Wiederholen")}.</li>
  <li>Verwendet werden sie z.&nbsp;B. in {ui("Wenn/Sonst")}, {ui("Berechnen")}, Titeln und Texten der Bildschirme, {ui("Bericht erzeugen")}, {ui("Vorlage befüllen")} und {ui("Senden")}.</li>
  <li>Tabellen entstehen aus {ui("Wiederholen")}, {ui("Prüfliste / Quiz")}, {ui("Positionen")} und {ui("Nachschlagen")}. Sie gehen z.&nbsp;B. in Berichte, in {ui("Berechnen")} oder als CSV an Ihre Ziele.</li>
  <li>An vielen Variablen-Feldern öffnet ein Listen-Symbol ({ui("Variable wählen")}) die bereits bekannten Variablen zur Auswahl.</li>
</ul>
<p>Eine ausführliche Erklärung, auch zu Platzhaltern in Dateinamen und zur Vorbelegung, steht auf der Seite
<a href="variablen.html">Variablen, Platzhalter und Vorbelegung</a>. Datenlisten beschreibt die Seite <a href="datenlisten.html">Datenlisten</a>.</p>

<h2 id="testlauf">Testlauf</h2>
<p>{ui("Testlauf")} (Play-Symbol oben rechts) spielt den Ablauf durch wie im Kiosk, sendet aber nichts und speichert keinen Vorgang.
Am Ende zeigt die App, was {ui("Würde gesendet")} werden, mit Ziel und Dateiname, die {ui("Entstandene Dokumente")} als Vorschau und
die {ui("Erfasste Werte")}. Danach markiert der Editor die durchlaufenen Bausteine.</p>
{fig("de", "ablauf-testlauf", "Ergebnis eines Testlaufs", "Nach dem Testlauf: was gesendet würde, welche Dokumente entstanden sind und welche Werte erfasst wurden.")}

<h2 id="mehrsprachig">Mehrsprachige Abläufe</h2>
<p>Eine Sprachwahl ist kein eigener Baustein, sondern eine {ui("Auswahl")}:</p>
<ol class="steps">
  <li>Fügen Sie eine {ui("Auswahl")} ein und schalten Sie {ui("Als Sprache des Vorgangs verwenden")} ein.</li>
  <li>Tragen Sie je Antwort einen {ui("Sprachcode, z.B. en")} ein, z.&nbsp;B. <code>de</code>, <code>en</code>, <code>tr</code>. Mit dem Symbol vor der Antwort wählen Sie ein Symbol, eine Flagge oder ein Emoji.</li>
  <li>Im Kiosk zeigt der Ablauf danach alle Texte in der gewählten Sprache.</li>
</ol>
<p>Für jede Sprache hinterlegen Sie die Texte über das Globus-Symbol am jeweiligen Text. Die Sprache, in der Sie die Texte im Editor schreiben, stellen Sie
mit {ui("Texte geschrieben auf")} ein. Ohne Auswahl gilt die erste Antwort der Sprachwahl. Der Editor zeigt, ob {ui("Alle Texte übersetzt")} sind, sonst
die Zahl der Bausteine mit fehlender Übersetzung. Fehlt eine Übersetzung, zeigt der Kiosk den Basistext. Arabisch, Hebräisch, Persisch und Urdu
werden von rechts nach links dargestellt.</p>
<p>Mit {ui("Vorlage je Wert")} kann in {ui("PDF-Formular")} und {ui("Vorlage befüllen")} je Sprache ein übersetztes PDF verwendet werden.</p>

<h2 id="pausieren">Pausieren und fortsetzen</h2>
<p>Ein {ui("Haltepunkt")} unterbricht den Ablauf, zum Beispiel für eine Freigabe oder eine zweite Unterschrift. Der Vorgang wird gespeichert und
der Kiosk kehrt zum Start zurück. Die Vorlage {ui("Übergabe mit zwei Unterschriften")} zeigt das.</p>
<ul>
  <li>Der Vorgang erscheint auf dem Startbildschirm unter {ui("Dokument fortsetzen")}, mit dem Titel aus dem Haltepunkt. Wer ihn öffnet, macht hinter dem Haltepunkt weiter. Hinter einem Haltepunkt gibt es kein „Zurück“.</li>
  <li>Mit {ui("Fortsetzen nur mit Admin-PIN")} kann nur das Personal den Vorgang öffnen.</li>
  <li>Ein offener Vorgang an einem Haltepunkt läuft nicht von selbst ab. Er bleibt, bis er fortgesetzt oder gelöscht wird. Das Personal löscht ihn am Startbildschirm: Kachel gedrückt halten, {ui("Lauf löschen")}, bestätigen.</li>
  <li>Läufe eines deaktivierten Ablaufs erscheinen erst wieder, wenn der Ablauf aktiv ist.</li>
</ul>
<h3>Auf einem anderen iPad fortsetzen</h3>
<p>Mit {ui("Auch auf anderen iPads fortsetzbar")} liegt der Vorgang verschlüsselt im Sync-Ordner. Er erscheint dann auf allen iPads der Flotte
unter {ui("Dokument fortsetzen")} mit dem Namen des Geräts, von dem er stammt. Wer ihn öffnet, übernimmt ihn. Die anderen iPads geben ihre Kopie ab.</p>
<ul>
  <li>Voraussetzung: die Stufe Max, eine Synchronisations-Quelle und der Flotten-Schlüssel (siehe <a href="flotte.html">Flotte</a>). Fehlt etwas, zeigt der Editor am Schalter einen Hinweis.</li>
  <li>Der Abgleich läuft etwa im Minutentakt. Es gibt keine Echtzeit-Sperre. Zwei iPads sollten deshalb nicht gleichzeitig denselben Vorgang öffnen.</li>
</ul>

<h2 id="vorlage-befuellen">PDF-Vorlagen mit erfassten Werten füllen</h2>
<p>Der Baustein {ui("Vorlage befüllen")} füllt ein ausfüllbares PDF ohne eigenen Bildschirm. Heißen Variablen und PDF-Felder gleich,
geht das automatisch; andere Felder ordnen Sie mit <code>{{var:Name}}</code> zu. Unterschriften aus einem Unterschrift-Baustein
können als Bild in ein Feld, Tabellenzeilen füllen nummerierte Felder wie <code>Menge_2</code>. Die Optionen stehen oben unter
<a href="#b-vorlage-befuellen">Vorlage befüllen</a>.</p>

<h2>Gut zu wissen</h2>
<ul>
  <li>Ein laufender Vorgang behält die Fassung des Ablaufs, mit der er begonnen hat. Änderungen im Editor betreffen nur neue Vorgänge.</li>
  <li>Ohne {ui("Senden")}-Baustein mit Ziel lässt sich ein Ablauf nicht aktivieren.</li>
  <li>Einen Vorgang an einem Haltepunkt auf einem <em>anderen</em> iPad fortzusetzen, braucht eine eingerichtete Synchronisation und die Stufe Max.</li>
  <li>Ein Baustein aus einer neueren App-Version bleibt im Ablauf erhalten, wird im Kiosk aber übersprungen.</li>
</ul>
"""

EN = f"""
<h2>What a flow is</h2>
<p>A flow guides people through several screens in sequence: questions, inputs, notices, photos, scans and signatures. Depending on the
answer it continues on its own path, e.g. “Any new damage?” Yes → take photos, No → continue. The paths then merge again. At the end
documents are created and sent to your destinations.</p>
<p>Flows are part of the Pro tier (during the launch phase everyone has Max, see <a href="license.html">License</a>).</p>
{fig("en", "ablauf-kiosk", "Flow in the kiosk: Any new damage selection", "A screen in the kiosk: a selection whose answer decides the next path.")}

<h2 id="create">Create a flow</h2>
<p>There are three ways to get a flow. All three create a new, <strong>inactive</strong> flow and require the Pro tier.</p>
<ol class="steps">
  <li>{ui("Workflows")} › <kbd>+</kbd> › {ui("Flow (with conditions)")} creates an empty flow and opens the editor.</li>
  <li>{ui("Workflows")} › <kbd>+</kbd> › {ui("Flow from template …")} creates a ready-made flow (see <a href="#templates">Templates</a>).
      Afterwards, add your destinations to the {ui("Send")} blocks and adapt the texts.</li>
  <li>An existing classic workflow can be converted into a flow (see <a href="#convert">Convert a classic workflow</a>).</li>
</ol>
<p>In the editor, {ui("Add building block")} adds blocks from the groups {ui("Screens")}, {ui("Logic")} and
{ui("Documents and sending")}. Try the flow with a {ui("Test run")} (see <a href="#test-run">below</a>) and then activate it.</p>
{fig("en", "ablauf-editor", "Flow editor in compact mode", "The flow editor (compact view): top to bottom, the way the kiosk shows the screens.")}

<h2 id="templates">Templates</h2>
<p>{ui("Flow from template …")} offers five ready-made flows. Each template is created as a new, inactive flow and can be changed freely
afterwards.</p>
{fig("en", "ablauf-vorlagen", "“Flow from template” picker", "“Flow from template”: five ready-made flows to adapt. The template is created as a new, inactive flow.", kind="sheet")}
<table>
  <tr><th>Template</th><th>What it shows</th></tr>
  <tr><td>{ui("Visitor registration (multilingual)")}</td><td>Language choice (Deutsch, English, Türkçe), details, safety instructions with confirmation, signature, visitor badge as a report</td></tr>
  <tr><td>{ui("Safety instruction with quiz")}</td><td>Info pages, quiz with a pass mark, repeat when failed, proof with signature</td></tr>
  <tr><td>{ui("Damage and accident report")}</td><td>Type, place, description, photos; a first-aid notice for personal injury; report as PDF</td></tr>
  <tr><td>{ui("Goods receipt with inspection")}</td><td>Scan the delivery note (OCR), visual inspection as a checklist with defect photos, signature, everything in one PDF</td></tr>
  <tr><td>{ui("Handover with two signatures")}</td><td>Partner A signs, pause point, partner B continues later and signs</td></tr>
</table>

<h2 id="convert">Convert a classic workflow</h2>
<p>In the list under {ui("Workflows")}, swipe a classic workflow to the left (or press and hold it) and tap {ui("As flow")}. The app creates a
<strong>copy</strong> as a flow; its name ends with “(Flow)”. The flow is inactive and the original stays unchanged. Scan and PDF form
steps become blocks, the destinations become {ui("Send")} blocks. If something could not be carried over, the app tells you in a note.
{ui("As flow")} is not available for attendance workflows and flows.</p>

<h2 id="blocks">The building blocks</h2>
<p>The catalog has 22 blocks in three groups. The tables give an overview, then each block follows with its options.</p>
{fig("en", "ablauf-bausteine", "“Add building block” dialog", "Tapping “+” between two building blocks opens the list of all building blocks, sorted into groups.", kind="sheet")}

<h3>Group {ui("Screens")}</h3>
<p>These blocks show a screen in the kiosk.</p>
<table>
  <tr><th>Block</th><th>Used for</th></tr>
  <tr><td>{ui("Selection")}</td><td>Question with large buttons, also multiple choice, optionally with a separate path per answer or as a language choice</td></tr>
  <tr><td>{ui("Input")}</td><td>Input fields for text, number, date or choice list</td></tr>
  <tr><td>{ui("About")}</td><td>Notice, warning or emergency, optionally with confirmation, waiting time or hand-over to another person (named “Info” in the German app)</td></tr>
  <tr><td>{ui("PDF form")}</td><td>Fill in and sign a PDF form at the kiosk</td></tr>
  <tr><td>{ui("Scan document")}</td><td>Scan a paper document with the camera, with checks and OCR</td></tr>
  <tr><td>{ui("Photos")}</td><td>Take one or more photos</td></tr>
  <tr><td>{ui("Scan code")}</td><td>Read a barcode or QR code into a variable</td></tr>
  <tr><td>{ui("Signature")}</td><td>Signature with a statement, produces a signature page</td></tr>
  <tr><td>{ui("Checklist / Quiz")}</td><td>Yes/No items, with a comment or photo on “No”; as a quiz with a pass mark</td></tr>
  <tr><td>{ui("Positions")}</td><td>Rows from a table or list with actual quantity or check mark, deviation with a reason</td></tr>
</table>

<h3>Group {ui("Logic")}</h3>
<p>These blocks steer the path. Most of them show no screen of their own.</p>
<table>
  <tr><th>Block</th><th>Used for</th></tr>
  <tr><td>{ui("If/Else")}</td><td>Branch depending on captured values</td></tr>
  <tr><td>{ui("Repeat")}</td><td>Run blocks several times: add more, for each item or n times</td></tr>
  <tr><td>{ui("Calculate")}</td><td>Numbers, sums, dates, text or mapping into a variable</td></tr>
  <tr><td>{ui("Look up")}</td><td>Search a data list (CSV) or SharePoint list by key, with a “not found” path</td></tr>
  <tr><td>{ui("Back to")}</td><td>Jump back to an earlier screen, e.g. to scan again</td></tr>
  <tr><td>{ui("Pause point")}</td><td>Save the process; another person continues it later</td></tr>
  <tr><td>{ui("End")}</td><td>End the flow here: finish or cancel</td></tr>
</table>

<h3>Group {ui("Documents and sending")}</h3>
<p>These blocks create, change and send documents.</p>
<table>
  <tr><th>Block</th><th>Used for</th></tr>
  <tr><td>{ui("Merge")}</td><td>Combine several documents into one PDF</td></tr>
  <tr><td>{ui("Split pages")}</td><td>Distribute the pages of a document over several documents</td></tr>
  <tr><td>{ui("Create report")}</td><td>PDF from values, tables and photos, e.g. attendee list, receipt, defect list</td></tr>
  <tr><td>{ui("Fill template")}</td><td>Fill another PDF form from the values without any input, e.g. archive version or badge</td></tr>
  <tr><td>{ui("Send")}</td><td>Deliver documents or values to your destinations</td></tr>
</table>
<p>Tap a block in the editor to open its options. {ui("Delete building block")} at the end of the screen removes it.</p>

<h3 id="b-selection">{ui("Selection")}</h3>
<p>A question with answers as large buttons, for example for the reason for the visit or the language.</p>
<ul>
  <li>{ui("Title")} and an optional note below the title.</li>
  <li>{ui("Answers")}: per answer a text and a symbol, a flag or your own emoji. {ui("Stored value (empty = answer text)")} sets what ends up in the variable and in conditions, independent of the display language.</li>
  <li>{ui("Result variable")}: name of the variable for the answer.</li>
  <li>{ui("Multiple selection")}: several answers are possible. A separate path per answer is then not possible.</li>
  <li>{ui("Separate path per answer")}: below the selection a path appears for each answer and runs only for that answer. Afterwards all paths merge again.</li>
  <li>{ui("Answer required")}: on by default.</li>
  <li>{ui("Use as language of the process")} and, per answer, {ui("Language code, e.g. en")}: turns the selection into a language choice (see <a href="#multilingual">Multilingual flows</a>).</li>
  <li>{ui("Answers from data list")}: the answers come from one column of a data list, optionally filtered ({ui("Filter by column")} with a filter value such as <code>{{var:Department}}</code>). Fixed answers and separate paths then no longer apply. More on the page <a href="data-lists.html">Data lists</a>.</li>
</ul>

<h3 id="b-input">{ui("Input")}</h3>
<p>A screen with one or more input fields. Besides {ui("Title")} and note you create the fields. Each field has:</p>
<ul>
  <li>A label (shown above the field) and a variable name (usable as <code>{{var:Name}}</code>).</li>
  <li>{ui("Type")}: {ui("Free text")}, {ui("Number")}, {ui("Date")} or {ui("Choice list")}. For the choice list you enter the choices, one per line.</li>
  <li>{ui("Required")}: on by default.</li>
  <li>A format mask that validates the entry: <code>#</code> digit, <code>A</code> uppercase letter, <code>a</code> any letter, <code>?</code> any character, <code>*</code> any run. Example: <code>PO-####</code>.</li>
  <li>A default value (prefilled in the kiosk) and a help text (shown below the field in the kiosk).</li>
</ul>

<h3 id="b-info">{ui("About")}</h3>
<p>A text for notices, instructions, hand-overs or a summary. The block is called “Info” in the German app.</p>
<ul>
  <li>{ui("Title")}, text and {ui("Appearance")}: {ui("Normal")}, {ui("Note")}, {ui("Warning")} or {ui("Emergency")}.</li>
  <li>{ui("Show captured values")}: shows the values captured so far on the screen.</li>
  <li>{ui("Require confirmation")}: the visitor must confirm before continuing. The confirmation text can be changed. An optional variable stores the time.</li>
  <li>Waiting time: “Next” becomes available only after 5 to 300 seconds (default: immediately). With “Continue automatically” the flow moves on by itself after 5 to 600 seconds (default: off).</li>
  <li>{ui("Hand over to another person")}: for texts such as “Please bring the iPad back to reception”. With {ui("Next only with admin PIN")} only staff can tap on.</li>
</ul>

<h3 id="b-pdfform">{ui("PDF form")}</h3>
<p>A PDF form that is filled in and signed at the kiosk. The options correspond to the PDF form step of a workflow
(see <a href="forms.html">Forms</a>). Sending does not happen here but with a {ui("Send")} block. With “Template per value”,
a different PDF can apply per language of the process or per value of a variable. If no value matches, the main template applies.</p>

<h3 id="b-scan">{ui("Scan document")}</h3>
<p>A paper document is scanned with the camera.</p>
<ul>
  <li>{ui("Title")} (empty = document name), instructions and {ui("Required")} (default: on).</li>
  <li>{ui("Document name — for merging, sending and {stepName}")}: under this name the document is available later in the {ui("Merge")} and {ui("Send")} blocks.</li>
  <li>{ui("Pages, checks and OCR zones")}: opens the same settings as a scan step (see <a href="scanning.html">Scanning documents</a>).</li>
  <li>Scan attempts: by default the visitor may rescan as often as needed when a scan is rejected. You can limit this to 1 to 10 attempts. You then name a variable “attempts used up” that contains “Ja” afterwards. Use {ui("If/Else")} to send such cases down another path.</li>
</ul>

<h3 id="b-photos">{ui("Photos")}</h3>
<p>A screen for taking photos. The photos become one PDF.</p>
<ul>
  <li>Document name for the PDF, title, instructions and {ui("Required")}.</li>
  <li>At least (from 1) and at most (up to 30) photos. A new photo block starts with at least 1 and at most 10 photos.</li>
  <li>{ui("Fixed positions — optional, comma-separated")}, e.g. “Front, Rear, Left, Right”. The kiosk then asks for the photos one after the other (“Take photo: Front”).</li>
</ul>

<h3 id="b-code">{ui("Scan code")}</h3>
<p>Reads barcodes and QR codes with the camera into a variable. The code can also be typed in by hand. You set the title, instructions,
{ui("Required")} and the name of the variable.</p>

<h3 id="b-signature">{ui("Signature")}</h3>
<p>A signature page with a statement. You set the title, the statement above the signature field and a role below the signature
(e.g. “Customer”). The result is a page with statement, signature, role and time. The document name of the signature page
(default “Unterschrift”) is used to merge it with other documents. An optional variable stores the time.</p>

<h3 id="b-checklist">{ui("Checklist / Quiz")}</h3>
<p>A list of items answered with “Yes”, “No” or “N/A”. As a quiz, correct answers and a pass mark apply.</p>
<ul>
  <li>{ui("Title")}, note and the items (each a text, optionally its own variable for the answer).</li>
  <li>{ui("Offer “N/A”")}: on by default.</li>
  <li>{ui("Require a comment on “No”")} and {ui("Require a photo on “No”")}: without the comment or photo the screen cannot be completed. The photos become a document with the name you set.</li>
  <li>{ui("Quiz (correct answers, pass mark)")}: per item you set the correct answer “Yes” or “No”. {ui("Passed from n correct answers")} sets the limit.</li>
  <li>Result variables: number of “No” (e.g. defects), score (quiz only), “passed” with Yes/No, and optionally a table of all answers with the columns Punkt, Antwort and Kommentar (item, answer, comment).</li>
</ul>
<p>Without a quiz, “passed” means no item was answered “No”. To repeat a failed quiz, combine {ui("If/Else")} and {ui("Back to")}. The template {ui("Safety instruction with quiz")} shows this.</p>

<h3 id="b-positions">{ui("Positions")}</h3>
<p>Rows from a table or list are captured with an actual quantity or a check mark, for example the items of a delivery note.</p>
<ul>
  <li>{ui("Entry")}: {ui("Enter actual quantity")} or {ui("Check off")}.</li>
  <li>Source: a table variable (e.g. from {ui("Look up")}), with columns for the description and optionally the target quantity. Without a variable you enter fixed positions, one per line.</li>
  <li>Unit (optional). {ui("Prefill actual with target")} (default: on) enters the target quantity as the actual quantity.</li>
  <li>On deviation: {ui("Require a comment")} (default: on) and {ui("Require a photo")} (default: off, with a document name for the photos).</li>
  <li>Result: a table with all columns of the source plus actual, deviation and comment, a variable for the total, one for the total deviation in percent and one for the number of deviating positions.</li>
</ul>
<p>Example: “If DeviationPercent is greater than 5, send a mail to dispatch”.</p>

<h3 id="b-if">{ui("If/Else")}</h3>
<p>Branches depending on captured values. Each case has a label (optional), one or more conditions and its own path. The first matching case runs, otherwise the
{ui("Else")} path.</p>
<ul>
  <li>Condition: a variable, a comparison and a value. Comparisons: {ui("equals")}, {ui("does not equal")}, {ui("contains")}, {ui("does not contain")}, {ui("is empty")}, {ui("is filled in")}, {ui("greater than")}, {ui("greater than or equal to")}, {ui("less than")}, {ui("less than or equal to")}.</li>
  <li>{ui("Compare with another variable")}: the comparison value is then a second variable.</li>
  <li>With several conditions: {ui("All must match")} or {ui("Any one is enough")}.</li>
  <li>Numbers (including decimal commas) and dates are compared as such. For multiple selection, “contains” checks whether the answer was chosen.</li>
</ul>

<h3 id="b-repeat">{ui("Repeat")}</h3>
<p>The blocks in the {ui("Each pass")} path run several times. The kiosk shows e.g. “2 of 5”.</p>
<ul>
  <li>{ui("Add more?")}: after each pass a question appears (e.g. “Add another person?”). At most 1 to 200 passes (default 20).</li>
  <li>{ui("For each item")}: the path runs for each entry of a list or table, e.g. from a multiple selection. A variable holds the current entry (default “Eintrag”).</li>
  <li>{ui("n times")}: a fixed number or <code>{{var:Count}}</code> (default 1).</li>
  <li>A variable for the number of the pass (default “Nr”).</li>
  <li>Optionally a table name: each pass becomes a row with the values of the blocks in the loop. Documents from the loop are collected per name: {ui("Merge")} takes all of them, {ui("Send")} sends each one separately (numbered).</li>
</ul>

<h3 id="b-calculate">{ui("Calculate")}</h3>
<p>An assistant instead of a formula language: you choose a calculation, enter the values and name the result variable. Values may contain
<code>{{var:…}}</code>. Numbers may have a decimal comma, dates are DD.MM.YYYY or YYYY-MM-DD. If a value cannot be calculated, the result stays empty.
Check that with {ui("If/Else")} and “is empty”.</p>
<table>
  <tr><th>Group</th><th>Calculations</th></tr>
  <tr><td>Numbers</td><td>{ui("Add")}, {ui("Subtract")}, {ui("Multiply")}, {ui("Divide")}, {ui("Percent of")}, {ui("Round")}, {ui("Increase counter")}</td></tr>
  <tr><td>Table column</td><td>{ui("Sum of a column")}, {ui("Number of rows")}, {ui("Minimum of a column")}, {ui("Maximum of a column")}, {ui("Average of a column")} (from a table, e.g. from {ui("Repeat")})</td></tr>
  <tr><td>Date</td><td>{ui("Date plus days")} (also negative), {ui("Days between two dates")}, {ui("Working days between two dates")}, {ui("Age in years")} (on a reference date, empty = today)</td></tr>
  <tr><td>Text</td><td>{ui("Compose text")} from placeholders, {ui("Mapping (value table)")} (e.g. rental contract → MV, with a value for {ui("If no match")}; upper/lower case is ignored)</td></tr>
</table>
<p>For “today” use a date token such as <code>{{dd.MM.yyyy}}</code>. For numbers and tables you set the decimal places (0 to 6, default 2).</p>

<h3 id="b-lookup">{ui("Look up")}</h3>
<p>Searches a data list by key and returns the values of the row. There are two paths: {ui("Found")} and {ui("Not found")}.
You add the blocks for “not found” in the flow overview, e.g. a notice with {ui("Back to")}.</p>
<ul>
  <li>{ui("Source")}: {ui("Data list (CSV)")} (works offline) or {ui("SharePoint list (online)")} (Max tier, needs a SharePoint connection; read fresh when reached).</li>
  <li>{ui("Search in column")} and {ui("Value to look up — e.g. {var:ArticleNumber}")}. Upper/lower case and surrounding spaces are ignored.</li>
  <li>{ui("Result")}: {ui("First matching row")} returns one variable per column, <code>{{var:Prefix.Column}}</code>. {ui("All matching rows (table)")} returns a table that e.g. {ui("Positions")} or {ui("Repeat")} can use.</li>
  <li>With an online list and no connection, the visitor can try again or choose “continue without list”, which counts as “not found”.</li>
</ul>
<p>You maintain data lists under {ui("Manage data lists")}, see <a href="data-lists.html">Data lists</a>.</p>

<h3 id="b-back">{ui("Back to")}</h3>
<p>Jumps back to an earlier screen of the flow, e.g. to scan again or to repeat a quiz. You choose the target among the earlier
screens. {ui("At most n×")} limits the attempts (1 to 20, default 3). With 0 it is {ui("Any number of times")}.
When the attempts are used up, the path {ui("When no attempts are left")} runs, e.g. with a notice and a cancellation.</p>

<h3 id="b-pause">{ui("Pause point")}</h3>
<p>Saves the process. Another person continues it later. More under <a href="#pause">Pause and resume</a>.</p>
<ul>
  <li>{ui("Title in “Open processes”")}, e.g. “Waiting for approval”, and a text on the screen.</li>
  <li>{ui("Send previous shipments now as an interim result")}: a later send to the same destination replaces the interim result (setting “Overwrite”).</li>
  <li>{ui("Resume only with admin PIN")}.</li>
  <li>{ui("Can also be continued on other iPads")}: see <a href="#pause">Pause and resume</a>.</li>
</ul>

<h3 id="b-end">{ui("End")}</h3>
<p>Ends the flow at this point.</p>
<ul>
  <li>{ui("Cancel (send nothing)")}: discards all collected shipments. Without this option the flow completes.</li>
  <li>{ui("Text on the completion screen")}.</li>
  <li>“Back to start after n s”: 5 to 120 seconds in steps of 5 (default 5 s).</li>
</ul>
<p>If the flow ends without this block, it counts as completed at the end of the list. Sending happens at “End”.</p>

<h3 id="b-merge">{ui("Merge")}</h3>
<p>Combines several documents into one PDF. You choose the documents with {ui("Add document")} and put them in the order you want.
{ui("Name of the result")} is the name of the new document (default “Complete document”), which e.g. {ui("Send")} then uses.
A document that did not arise in the process (for example because another path ran) is skipped.</p>

<h3 id="b-split">{ui("Split pages")}</h3>
<p>Distributes the pages of a document over several new documents. You choose the document and set per part the pages and the
{ui("Name of the part")}. A new block contains two parts: page 1 and the remaining pages (<code>2-</code>).</p>
<ul>
  <li>A single page: <code>1</code>. A range: <code>2-5</code>.</li>
  <li>To the end: <code>2-</code> or <code>from 2</code>. Up to page 3: <code>to 3</code>.</li>
  <li>Last page: <code>-1</code> or <code>last</code>.</li>
  <li>Several entries with a comma: <code>1,3</code>. Also with variables: <code>1-{{var:Pages}}</code>.</li>
</ul>
<p>Example: page 1 goes to accounting, the rest into the archive.</p>

<h3 id="b-report">{ui("Create report")}</h3>
<p>Creates a PDF from captured values, tables and images, e.g. an attendee list, a receipt, a defect list or a visitor badge.</p>
<ul>
  <li>{ui("Heading — with {var:…}")}, {ui("Introduction — optional")}, {ui("Footer — optional")} and {ui("Document name")} (default “Report”).</li>
  <li>{ui("Values")}: choose which variables appear. Nothing chosen = all captured values in the order of the flow.</li>
  <li>{ui("Tables")}: choose tables, e.g. from {ui("Repeat")}, {ui("Checklist / Quiz")}, {ui("Positions")} or {ui("Look up")} (all matching rows).</li>
  <li>{ui("Images")}: choose documents whose photos or signatures go into the report as images. For documents from a loop, all entries are included.</li>
</ul>

<h3 id="b-fill-template">{ui("Fill template")}</h3>
<p>Fills a fillable PDF in the background, without a screen of its own, from the captured values. The result is a flattened PDF, e.g. an archive version next to the guest version. You pick the PDF file when you insert the block. Then you set the document name.</p>
<ul>
  <li>Fields: if variable and PDF field have the same name, the app fills the field automatically. Map other fields with <code>{{var:Name}}</code>. Checkboxes take “Ja” or “Nein”.</li>
  <li>Signatures from a {ui("Signature")} block can go into a field as an image.</li>
  <li>Table rows (e.g. from {ui("Repeat")} or {ui("Positions")}) fill numbered fields: column “Quantity”, row 2 → field <code>Quantity_2</code> or <code>Quantity2</code>.</li>
  <li>{ui("Template per value")}: with {ui("Choose template by")} you pick a different PDF per {ui("Language of the process")} or per value of a variable. If no value matches, the main template applies.</li>
</ul>

<h3 id="b-send">{ui("Send")}</h3>
<p>Delivers documents or values to your destinations. Sending happens at “End”, at a pause point as an interim result, or immediately with {ui("Send immediately")}. If the block is inside a path, it sends only if that path was run.</p>
<ul>
  <li>Documents: you choose which documents of the flow are sent. Without a document only the values go out: to webhooks the values, to email destinations the subject and text of the destination.</li>
  <li>{ui("As individual images (JPEG per page)")}: sends each page as a JPEG instead of a PDF.</li>
  <li>{ui("Delivery destinations")}: the destinations of this block. <code>{{stepName}}</code> in the file name stands for the document name.</li>
  <li>{ui("Additional recipients as blind copy (BCC) — optional")}, e.g. <code>{{var:Email}}</code>: goes to email destinations as a blind copy.</li>
  <li>{ui("Tables as CSV")}: chosen tables go to the destinations as a CSV file (for Excel, with “;” and UTF-8). <code>{{stepName}}</code> is then the table name.</li>
  <li>{ui("Write SharePoint list row")}: writes a row into a SharePoint list, optionally one per row of a table ({ui("Per row of the table")}). With {ui("Update existing row")} and a key column, the row with the same value is updated, otherwise a new row is created. The column mapping applies to the whole workflow.</li>
  <li>{ui("Send immediately")}: the shipment is queued when the block is reached, not only at “End”. This way other iPads see a status at once, or an alert mail goes out immediately. “Back” and “Cancel” no longer undo such a shipment.</li>
</ul>
<p>A flow cannot be activated without a {ui("Send")} block with at least one destination.</p>

<h2 id="paths">Paths and nesting</h2>
<p>{ui("Selection")}, {ui("If/Else")}, {ui("Repeat")}, {ui("Look up")} and {ui("Back to")} work with paths of their own. Paths merge again
automatically afterwards. Paths can be nested up to three levels deep. Use the {ui("View")} menu to collapse and expand paths
({ui("Collapse all paths")}), show them side by side or stacked ({ui("Paths side by side")}, {ui("Paths stacked")}) and switch to
{ui("Compact")}.</p>

<h2 id="variables">Variables in flows</h2>
<p>Many blocks store what was captured in a <strong>variable</strong>. Other blocks read these variables and use them in texts, conditions,
calculations, reports, file names and PDF fields. You write a variable as <code>{{var:Name}}</code>.</p>
<ul>
  <li>Variables are produced by {ui("Selection")}, {ui("Input")} (one per field), {ui("Scan code")}, {ui("Checklist / Quiz")}, {ui("Positions")}, {ui("Calculate")}, {ui("Look up")} and {ui("Repeat")}.</li>
  <li>They are used e.g. in {ui("If/Else")}, {ui("Calculate")}, titles and texts of the screens, {ui("Create report")}, {ui("Fill template")} and {ui("Send")}.</li>
  <li>Tables come from {ui("Repeat")}, {ui("Checklist / Quiz")}, {ui("Positions")} and {ui("Look up")}. They go e.g. into reports, into {ui("Calculate")} or as CSV to your destinations.</li>
  <li>On many variable fields a list icon ({ui("Choose variable")}) opens the variables already known, for selection.</li>
</ul>
<p>A detailed explanation, including placeholders in file names and prefilling, is on the page
<a href="variables.html">Variables, placeholders and prefilling</a>. Data lists are described on the page <a href="data-lists.html">Data lists</a>.</p>

<h2 id="test-run">Test run</h2>
<p>{ui("Test run")} (play icon at the top right) plays the flow as in the kiosk, but sends nothing and saves no process.
At the end the app shows what {ui("Would be sent")}, with destination and file name, the {ui("Documents created")} as a preview and the
{ui("Captured values")}. Afterwards the editor marks the blocks that were passed.</p>
{fig("en", "ablauf-testlauf", "Result of a test run", "After the test run: what would be sent, which documents were created and which values were captured.")}

<h2 id="multilingual">Multilingual flows</h2>
<p>A language choice is not a block of its own but a {ui("Selection")}:</p>
<ol class="steps">
  <li>Insert a {ui("Selection")} and switch on {ui("Use as language of the process")}.</li>
  <li>Enter a {ui("Language code, e.g. en")} per answer, e.g. <code>de</code>, <code>en</code>, <code>tr</code>. With the symbol in front of the answer you choose a symbol, a flag or an emoji.</li>
  <li>In the kiosk, the flow then shows all texts in the chosen language.</li>
</ol>
<p>For each language you enter the texts via the globe icon on each text. You set the language in which you write the texts in the editor with
{ui("Texts written in")}. Without a choice, the first answer of the language choice applies. The editor shows whether {ui("All texts translated")}, otherwise
the number of blocks with a missing translation. If a translation is missing, the kiosk shows the base text. Arabic, Hebrew, Persian and Urdu
are displayed right to left.</p>
<p>With {ui("Template per value")}, {ui("PDF form")} and {ui("Fill template")} can use a translated PDF per language.</p>

<h2 id="pause">Pause and resume</h2>
<p>A {ui("Pause point")} interrupts the flow, for example for an approval or a second signature. The process is saved and
the kiosk returns to the start. The template {ui("Handover with two signatures")} shows this.</p>
<ul>
  <li>The process appears on the start screen under {ui("Continue document")}, with the title from the pause point. Whoever opens it continues behind the pause point. There is no “Back” across a pause point.</li>
  <li>With {ui("Resume only with admin PIN")} only staff can open the process.</li>
  <li>An open process at a pause point does not expire by itself. It stays until it is continued or deleted. Staff delete it on the start screen: press and hold the tile, {ui("Delete run")}, confirm.</li>
  <li>Runs of a deactivated flow only appear again once the flow is active.</li>
</ul>
<h3>Continue on another iPad</h3>
<p>With {ui("Can also be continued on other iPads")} the process is stored encrypted in the sync folder. It then appears on all iPads of the fleet
under {ui("Continue document")} with the name of the device it came from. Whoever opens it takes it over. The other iPads release their copy.</p>
<ul>
  <li>Requirements: the Max tier, a synchronization source and the fleet key (see <a href="fleet.html">Fleet</a>). If something is missing, the editor shows a note at the switch.</li>
  <li>Synchronization runs about once a minute. There is no real-time lock. Two iPads should therefore not open the same process at the same time.</li>
</ul>

<h2 id="fill-template">Fill PDF templates with captured values</h2>
<p>The {ui("Fill template")} block fills a fillable PDF without a screen of its own. If variables and PDF fields have the same names,
this happens automatically; map other fields with <code>{{var:Name}}</code>. Signatures from a signature block can go into a field as an
image, and table rows fill numbered fields such as <code>Quantity_2</code>. The options are listed above under
<a href="#b-fill-template">Fill template</a>.</p>

<h2>Good to know</h2>
<ul>
  <li>A running process keeps the version of the flow it started with. Changes in the editor only affect new processes.</li>
  <li>A flow cannot be activated without a {ui("Send")} block with a destination.</li>
  <li>Continuing a process from a pause point on a <em>different</em> iPad requires synchronization and the Max tier.</li>
  <li>A block from a newer app version stays in the flow but is skipped in the kiosk.</li>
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
