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

<p>Sechs Abläufe Schritt für Schritt: <a href="beispiele.html">Beispiel-Abläufe</a>.</p>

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

<h3 id="b-bildschirme-gemeinsam">Gemeinsam für alle Bildschirme</h3>
<p>Diese Regeln gelten für alle zehn Bausteine der Gruppe {ui("Bildschirme")}. Danach folgt je Baustein eine Referenz mit allen Einstellungen, ihren Standardwerten und dem, was im Kiosk passiert.</p>

<details id="b-zurueck-verlassen"><summary>Zurück, Verlassen und Abbrechen</summary>
<ul>
  <li>Auf jedem Bildschirm steht oben links {ui("Zurück")}. Es stellt den Stand vor dem aktuellen Bildschirm wieder her: Variablen, Dokumente, die Sprache des Vorgangs und die Position im Ablauf. Was der Bildschirm erfasst hatte, gilt danach nicht mehr.</li>
  <li>Beim Zurückkehren sind {ui("Auswahl")} (Antwort markiert), {ui("Eingabe")} (Werte) und {ui("Code scannen")} (Code) vorbelegt. {ui("Prüfliste / Quiz")}, {ui("Positionen")}, {ui("Unterschrift")}, {ui("Fotos")} und {ui("Dokument scannen")} beginnen wieder leer.</li>
  <li>Am ersten Bildschirm führt {ui("Zurück")} zum Startbildschirm. Ist schon etwas erfasst, fragt die App {ui("Eingaben verwerfen?")} mit {ui("Verwerfen")} und {ui("Abbrechen")}. Ein Vorgang, der an einem Haltepunkt wartet, bleibt beim Verlassen erhalten. Über einen Haltepunkt hinweg gibt es kein {ui("Zurück")}.</li>
  <li>Öffnet der Kiosk den Ablauf automatisch ({ui("Einziges aktives Formular automatisch öffnen")}), fehlt {ui("Zurück")} am ersten Bildschirm.</li>
  <li>Eine Schaltfläche, die den ganzen Ablauf abbricht, gibt es nicht. Ein Vorgang endet durch {ui("Zurück")} bis zum Start, durch die Inaktivität (nächster Abschnitt) oder durch einen Baustein {ui("Ende")} mit Abbruch.</li>
</ul>
</details>

<details id="b-inaktivitaet"><summary>Inaktivität und Zeitlimit</summary>
<ul>
  <li>Nach 3 Minuten ohne Berührung (Standard) blendet die App {ui("Sind Sie noch da?")} mit einem Countdown von 20 Sekunden ein. {ui("Weiter ausfüllen")} setzt den Vorgang fort. Läuft der Countdown ab, geht der Kiosk zum Start zurück.</li>
  <li>Die globale Zeit stellen Sie in den Kiosk-Einstellungen ein: 1 bis 30 Minuten oder {ui("Kein Timeout (nie zurücksetzen)")}. Für einen einzelnen Ablauf überschreiben Sie sie in den {ui("Workflow-Einstellungen")} unter {ui("Kiosk-Verhalten")} mit „Inaktivitäts-Timeout: n Min.“ (1 bis 60 Minuten; 0 = globale Einstellung).</li>
  <li>Als Aktivität zählen Berührungen und Tippen auf der Tastatur. Die Wartezeit und „Automatisch weiter nach n s“ im Baustein {ui("Info")} zählen nicht. Bei langen Wartezeiten (bis 5 Minuten) sollte das Zeitlimit länger sein.</li>
  <li>Hat der Kiosk den Ablauf automatisch geöffnet, läuft das Zeitlimit erst nach der ersten Berührung.</li>
  <li>Ein Vorgang, der nicht an einem Haltepunkt steht und nach dem Zurücksetzen liegen bleibt, wird von der App nach einem Tag aufgeräumt.</li>
</ul>
</details>

<details id="b-texte-platzhalter"><summary>Texte, Platzhalter und Mehrsprachigkeit</summary>
<p>In Titeln, Hinweisen, Antworten, Prüfpunkten, Erklärungen und Feld-Beschriftungen können Sie <code>{{var:Name}}</code> einsetzen (auch <code>{{field:Name}}</code>). Der Kiosk ersetzt den Platzhalter durch den aktuellen Wert. Ist die Variable unbekannt oder leer, steht an dieser Stelle nichts. Andere geschweifte Klammern bleiben als Text stehen.</p>
<p>Welche Texte Sie je Sprache übersetzen können (Globus-Symbol am Text), zeigt die Tabelle. Fehlt eine Übersetzung, zeigt der Kiosk den Basistext.</p>
<table>
  <tr><th>Baustein</th><th>Übersetzbar</th><th>Nicht übersetzbar</th></tr>
  <tr><td>{ui("Auswahl")}</td><td>Titel, Hinweis, Antworten (nicht bei einer Sprachwahl und nicht bei Antworten aus einer Datenliste)</td><td>Gespeicherter Wert, Sprachcode, Werte aus der Datenliste</td></tr>
  <tr><td>{ui("Eingabe")}</td><td>Titel, Hinweis, Bezeichnung und Hilfetext je Feld</td><td>Variablenname, Standardwert, Einträge der Auswahlliste</td></tr>
  <tr><td>{ui("Info")}</td><td>Titel, Text, Text der Bestätigung</td><td>–</td></tr>
  <tr><td>{ui("PDF-Formular")}</td><td>–</td><td>Dokumentname, Anleitung. Je Sprache ein anderes PDF geht über {ui("Vorlage je Wert")}.</td></tr>
  <tr><td>{ui("Dokument scannen")}, {ui("Fotos")}, {ui("Code scannen")}</td><td>Titel, Anleitung</td><td>Dokumentname, feste Fotopositionen</td></tr>
  <tr><td>{ui("Unterschrift")}</td><td>Titel, Erklärung, Rolle</td><td>Dokumentname</td></tr>
  <tr><td>{ui("Prüfliste / Quiz")}</td><td>Titel, Hinweis, Prüfpunkte</td><td>Dokumentname der Fotos</td></tr>
  <tr><td>{ui("Positionen")}</td><td>Titel, Hinweis</td><td>Einheit, feste Positionen, Inhalte der Tabelle</td></tr>
</table>
<p>Die Beschriftungen der App selbst („Weiter“, „Zurück“, „Überspringen“ …) gibt es nur auf Deutsch und Englisch. Wählt der Besucher eine andere Sprache, etwa Türkisch, bleiben sie in der Sprache des Kiosks; nur Ihre eigenen Texte erscheinen übersetzt. Arabisch, Hebräisch, Persisch und Urdu spiegeln die Bildschirme von rechts nach links.</p>
</details>

<details id="b-weiter-bedingungen"><summary>Wann es weitergeht</summary>
<table>
  <tr><th>Baustein</th><th>Weiter erst möglich, wenn …</th><th>Nicht erforderlich</th></tr>
  <tr><td>{ui("Auswahl")}, Einzelauswahl</td><td>Es gibt keinen Weiter-Knopf. Das Tippen auf eine Antwort geht sofort weiter.</td><td>{ui("Überspringen")} erscheint</td></tr>
  <tr><td>{ui("Auswahl")}, Mehrfachauswahl</td><td>mindestens eine Antwort gewählt ist</td><td>{ui("Weiter")} auch ohne Antwort</td></tr>
  <tr><td>{ui("Eingabe")}</td><td>alle erforderlichen Felder gefüllt sind und jeder Wert zu seiner Maske passt</td><td>leere optionale Felder blockieren nicht</td></tr>
  <tr><td>{ui("Info")}</td><td>die Bestätigung gesetzt ist (falls verlangt) und die Wartezeit abgelaufen ist</td><td>–</td></tr>
  <tr><td>{ui("PDF-Formular")}</td><td>im Formular {ui("Fertig")} gelingt: erforderliche Felder gefüllt, Unterschrift gesetzt (falls verlangt)</td><td>–</td></tr>
  <tr><td>{ui("Dokument scannen")}</td><td>ein Scan angenommen wurde</td><td>{ui("Überspringen")} erscheint</td></tr>
  <tr><td>{ui("Fotos")}</td><td>die Mindestzahl erreicht ist</td><td>{ui("Weiter")} auch ohne Foto</td></tr>
  <tr><td>{ui("Code scannen")}</td><td>ein Code gelesen oder von Hand eingetragen wurde</td><td>{ui("Weiter")} auch ohne Code</td></tr>
  <tr><td>{ui("Unterschrift")}</td><td>eine gültige Unterschrift gezeichnet wurde</td><td>immer erforderlich</td></tr>
  <tr><td>{ui("Prüfliste / Quiz")}</td><td>jeder Punkt beantwortet ist und die Pflichtangaben bei „Nein“ vorliegen</td><td>immer erforderlich</td></tr>
  <tr><td>{ui("Positionen")}</td><td>jede Zeile ausgefüllt ist (Mengen-Modus: eine Zahl) und Pflichtangaben bei Abweichung vorliegen</td><td>immer erforderlich</td></tr>
</table>
</details>

<details id="b-ergebnisse-uebersicht"><summary>Welche Variablen und Dokumente entstehen</summary>
<table>
  <tr><th>Baustein</th><th>Variablen</th><th>Dokument</th></tr>
  <tr><td>{ui("Auswahl")}</td><td>eine Variable (Name unter {ui("Ergebnis-Variable")}): Text, bei Mehrfachauswahl eine Liste, die als „A, B“ erscheint</td><td>–</td></tr>
  <tr><td>{ui("Eingabe")}</td><td>je Feld eine Textvariable, auch ein leeres optionales Feld</td><td>–</td></tr>
  <tr><td>{ui("Info")}</td><td>optional der Zeitpunkt der Bestätigung im Format <code>2026-12-10 14:35</code>, nur mit {ui("Bestätigung verlangen")}</td><td>–</td></tr>
  <tr><td>{ui("PDF-Formular")}</td><td>je ausgefülltem PDF-Feld eine Variable mit dem Feldnamen; angehakte Kontrollkästchen „Ja“, nicht angehakte Einzel-Kontrollkästchen „Nein“</td><td>PDF, Name = Dokumentname (Standard „Formular“)</td></tr>
  <tr><td>{ui("Dokument scannen")}</td><td>je gelesener OCR-Zone und je Eingabe nach dem Scan eine Variable; „Versuche aufgebraucht“ wird „Ja“</td><td>PDF im A4-Format, Name = Dokumentname (Standard „Dokument“)</td></tr>
  <tr><td>{ui("Fotos")}</td><td>–</td><td>PDF im A4-Format, Name = Dokumentname (Standard „Fotos“)</td></tr>
  <tr><td>{ui("Code scannen")}</td><td>eine Textvariable mit dem Code</td><td>–</td></tr>
  <tr><td>{ui("Unterschrift")}</td><td>optional der Zeitpunkt im Format <code>2026-12-10 14:35</code></td><td>Signaturseite im A4-Format (Standardname „Unterschrift“). Die Unterschrift liegt zusätzlich als Bild für {ui("Vorlage befüllen")} bereit.</td></tr>
  <tr><td>{ui("Prüfliste / Quiz")}</td><td>je Prüfpunkt optional eine Variable („Ja“, „Nein“, „entfällt“); Anzahl „Nein“, Punktzahl, „bestanden“ und eine Tabelle, jeweils optional</td><td>optional ein PDF mit den Fotos zu „Nein“</td></tr>
  <tr><td>{ui("Positionen")}</td><td>optional Tabelle, Summe, Gesamtabweichung in Prozent, Anzahl abweichender Positionen</td><td>optional ein PDF mit den Fotos zu Abweichungen</td></tr>
</table>
<p>Tragen zwei Bausteine denselben Dokumentnamen, ersetzt das spätere Dokument das frühere. In einer {ui("Wiederholen")}-Schleife entsteht dagegen je Durchlauf ein eigenes Dokument.</p>
</details>

<details id="b-startwerte"><summary>Startwerte neuer Bausteine</summary>
<p>Ein neu eingefügter Baustein bringt diese Werte mit. Die Texte und Namen entstehen in der App-Sprache zum Zeitpunkt des Einfügens. Ist ein Variablenname im Ablauf schon vergeben, hängt die App 2, 3 … an.</p>
<table>
  <tr><th>Baustein</th><th>Startwerte</th></tr>
  <tr><td>{ui("Auswahl")}</td><td>Titel „Bitte wählen Sie“, Variable „Auswahl“, Antworten „Option A“ und „Option B“</td></tr>
  <tr><td>{ui("Eingabe")}</td><td>Titel „Ihre Angaben“, ein Feld „Name“ mit der Variable „Name“</td></tr>
  <tr><td>{ui("Info")}</td><td>Titel „Hinweis“</td></tr>
  <tr><td>{ui("PDF-Formular")}</td><td>Dokumentname „Formular“</td></tr>
  <tr><td>{ui("Dokument scannen")}</td><td>Dokumentname „Dokument“</td></tr>
  <tr><td>{ui("Fotos")}</td><td>Dokumentname „Fotos“, mindestens 1 und höchstens 10 Fotos</td></tr>
  <tr><td>{ui("Code scannen")}</td><td>Variable „Code“</td></tr>
  <tr><td>{ui("Unterschrift")}</td><td>Titel „Unterschrift“, Dokumentname „Unterschrift“</td></tr>
  <tr><td>{ui("Prüfliste / Quiz")}</td><td>Titel „Prüfliste“, ein Prüfpunkt „Prüfpunkt 1“, Variablen „Mängel“ (Anzahl „Nein“) und „Bestanden“</td></tr>
  <tr><td>{ui("Positionen")}</td><td>Titel „Positionen“, Tabelle „Positionen“, Summen-Variable „Summe“</td></tr>
</table>
</details>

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

<details id="b-auswahl-detail"><summary>Auswahl: alle Einstellungen und das Verhalten im Kiosk</summary>
<table>
  <tr><th>Einstellung</th><th>Standard</th><th>Wirkung</th></tr>
  <tr><td>{ui("Titel")}</td><td>leer (neu: „Bitte wählen Sie“)</td><td>Überschrift des Bildschirms. Platzhalter und Übersetzungen möglich.</td></tr>
  <tr><td>{ui("Hinweis — optional, unter dem Titel")}</td><td>leer</td><td>Text unter dem Titel.</td></tr>
  <tr><td>{ui("Antwort")}</td><td>neu: „Option A“, „Option B“</td><td>Beschriftung des Knopfes. Ist sie leer, zeigt der Knopf den gespeicherten Wert.</td></tr>
  <tr><td>Symbol vor der Antwort</td><td>{ui("Kein Symbol")}</td><td>Symbol, Flagge oder ein eigenes Emoji auf dem Knopf. Ein eigenes Symbol ist ein einzelnes Emoji oder ein Name aus den Symbolen des iPads.</td></tr>
  <tr><td>{ui("Gespeicherter Wert (leer = Antworttext)")}</td><td>leer</td><td>Das steht in der Variable und in Bedingungen. Leer gilt der Basistext der Antwort, also in der Sprache, in der Sie die Texte schreiben. Übersetzungen ändern den gespeicherten Wert nie.</td></tr>
  <tr><td>{ui("Sprachcode, z.B. en")}</td><td>leer</td><td>Nur sichtbar mit {ui("Als Sprache des Vorgangs verwenden")}. Setzt bei dieser Antwort die Sprache des Vorgangs.</td></tr>
  <tr><td>{ui("Datenliste")}</td><td>{ui("— (feste Antworten)")}</td><td>Statt fester Antworten kommen die Antworten aus einer Spalte einer Datenliste. Wählen Sie eine Liste, schaltet die App {ui("Eigener Weg je Antwort")} aus.</td></tr>
  <tr><td>{ui("Spalte der Antworten")}</td><td>erste Spalte der Liste</td><td>Spalte, deren Werte zu Knöpfen werden.</td></tr>
  <tr><td>{ui("Filtern nach Spalte")}</td><td>{ui("—")} (kein Filter)</td><td>Zeigt nur Zeilen, deren Wert in dieser Spalte zum Filterwert passt.</td></tr>
  <tr><td>{ui("Filterwert — z.B. {var:Abteilung}")}</td><td>leer</td><td>Fester Text oder Platzhalter. Nur sichtbar, wenn eine Filterspalte gewählt ist. Der Vergleich ignoriert Groß- und Kleinschreibung und Leerzeichen am Rand. Ist der Filterwert leer (auch eine leere Variable), erscheint keine Antwort.</td></tr>
  <tr><td>{ui("Ergebnis-Variable")}</td><td>leer (neu: „Auswahl“)</td><td>Name der Variable für die Antwort. Ohne Namen wird nichts gespeichert; Wege je Antwort funktionieren trotzdem.</td></tr>
  <tr><td>{ui("Mehrfachauswahl")}</td><td>aus</td><td>Mehrere Antworten sind wählbar. Schalten Sie sie ein, schaltet die App {ui("Eigener Weg je Antwort")} aus. Hängen schon Bausteine an den Wegen, fragt sie {ui("Wege entfernen?")} und löscht diese Bausteine bei Bestätigung.</td></tr>
  <tr><td>{ui("Eigener Weg je Antwort")}</td><td>aus</td><td>Je Antwort ein eigener Weg. Bei Mehrfachauswahl ist der Schalter gesperrt. Bei Antworten aus einer Datenliste läuft kein Weg. Liegt der Baustein schon in einem Weg im Weg im Weg, ist der Schalter gesperrt ({ui("Auf dieser Ebene sind keine weiteren Wege möglich.")}).</td></tr>
  <tr><td>{ui("Als Sprache des Vorgangs verwenden")}</td><td>aus</td><td>Die gewählte Antwort legt die Sprache für alle folgenden Texte fest.</td></tr>
  <tr><td>{ui("Antwort erforderlich")}</td><td>an</td><td>Ohne Pflicht lässt sich die Auswahl überspringen.</td></tr>
</table>
<h4>Verhalten im Kiosk</h4>
<ul>
  <li><b>Einzelauswahl:</b> Das Tippen auf einen Knopf speichert die Antwort und geht sofort weiter. Wer sich vertippt hat, nutzt {ui("Zurück")}; die zuvor gewählte Antwort ist dann markiert.</li>
  <li><b>Mehrfachauswahl:</b> Jeder Knopf zeigt rechts oben einen Haken-Kreis. Mit {ui("Weiter")} geht es weiter; bei {ui("Antwort erforderlich")} erst ab einer gewählten Antwort.</li>
  <li><b>Nicht erforderlich:</b> Bei einer Einzelauswahl erscheint {ui("Überspringen")}; die Variable ist dann leer. Bei Mehrfachauswahl ist {ui("Weiter")} auch ohne Antwort möglich.</li>
  <li><b>Ohne Antworten:</b> Der Kiosk zeigt „Für diese Auswahl sind keine Antworten eingerichtet.“ und bei einer Einzelauswahl {ui("Überspringen")}, auch bei erforderlicher Antwort. Eine erforderliche Mehrfachauswahl ohne Antworten lässt sich nicht verlassen; dort hilft nur {ui("Zurück")}.</li>
  <li><b>Format der Variable:</b> Eine Einzelauswahl liefert Text. Eine Mehrfachauswahl liefert eine Liste. In {ui("Wenn/Sonst")} prüft „enthält“, ob eine Antwort dabei ist; „ist gleich“ trifft nur zu, wenn genau eine Antwort gewählt ist. In Texten und Dateinamen erscheint die Liste als „A, B“.</li>
  <li><b>Wege:</b> Mit eigenem Weg je Antwort läuft nur der Weg der gewählten Antwort. Wurde die Auswahl übersprungen, geht es ohne Weg hinter der Auswahl weiter. Löschen Sie eine Antwort, an deren Weg Bausteine hängen, fragt die App {ui("Antwort mit Weg entfernen?")}.</li>
  <li><b>Datenliste:</b> Die Antworten sind die Werte der Spalte, ohne Leerzeichen am Rand, ohne leere Werte und ohne Doppelte, in der Reihenfolge der Liste. Sie erscheinen unübersetzt, und es gibt keine Wege je Antwort. Findet der Kiosk die Liste nicht oder ist keine Spalte gewählt, zeigt er die festen Antworten.</li>
  <li><b>Sprachwahl:</b> Nach dem Tippen erscheinen alle folgenden Texte in der gewählten Sprache. Die Antworten einer Sprachwahl übersetzen Sie nicht; jede Sprache steht in ihrer eigenen. Im Symbol-Dialog steht die zum Sprachcode passende Flagge vorn. {ui("Zurück")} stellt die vorherige Sprache wieder her. Mehr dazu unter <a href="#mehrsprachig">Mehrsprachige Abläufe</a>.</li>
</ul>
<p>Beispiel: Auswahl „Was möchten Sie tun?“ mit den Antworten „Anlieferung“ und „Abholung“, Ergebnis-Variable <code>Anliegen</code>, eigener Weg je Antwort. Auf dem Weg „Anlieferung“ folgt ein Scan, auf dem Weg „Abholung“ eine Eingabe. Danach laufen beide Wege zusammen.</p>
</details>

<h3 id="b-eingabe">{ui("Eingabe")}</h3>
<p>Ein Bildschirm mit einem oder mehreren Eingabefeldern. Neben {ui("Titel")} und Hinweis legen Sie die Felder an. Je Feld gibt es:</p>
<ul>
  <li>Bezeichnung (über dem Feld) und Variablenname (als <code>{{var:Name}}</code> nutzbar).</li>
  <li>{ui("Typ")}: {ui("Freitext")}, {ui("Zahl")}, {ui("Datum (Picker)")} oder {ui("Auswahlliste")}. Bei der Auswahlliste tragen Sie die Auswahlmöglichkeiten ein, eine je Zeile.</li>
  <li>{ui("Erforderlich")}: ist standardmäßig an.</li>
  <li>Format-Maske, die die Eingabe prüft: <code>#</code> Ziffer, <code>A</code> Großbuchstabe, <code>a</code> beliebiger Buchstabe, <code>?</code> beliebiges Zeichen außer Leerzeichen, <code>*</code> beliebige Folge. Beispiel: <code>PO-####</code>.</li>
  <li>Standardwert (im Kiosk vorausgefüllt) und Hilfetext (im Kiosk unter dem Feld).</li>
</ul>

<details id="b-eingabe-detail"><summary>Eingabe: alle Einstellungen und das Verhalten im Kiosk</summary>
<p>Bildschirm und Feld haben getrennte Einstellungen. Tippen Sie im Baustein auf ein Feld, um es zu bearbeiten.</p>
<table>
  <tr><th>Einstellung</th><th>Standard</th><th>Wirkung</th></tr>
  <tr><td>{ui("Titel")}, {ui("Hinweis — optional, unter dem Titel")}</td><td>leer (neu: Titel „Ihre Angaben“)</td><td>Überschrift und Text über den Feldern.</td></tr>
  <tr><td>{ui("Bezeichnung — dem Kiosk-Nutzer über dem Feld angezeigt")}</td><td>leer (neu: „Name“)</td><td>Beschriftung über dem Feld. Ist sie leer, steht dort der Variablenname.</td></tr>
  <tr><td>{ui("Variablenname — in Templates als {var:…} nutzbar")}</td><td>leer (neu: „Name“)</td><td>Name der Variable. <b>Ein Feld ohne Variablenname erscheint im Kiosk nicht.</b></td></tr>
  <tr><td>{ui("Typ")}</td><td>{ui("Freitext")}</td><td>{ui("Freitext")}, {ui("Zahl")}, {ui("Datum (Picker)")} oder {ui("Auswahlliste")}. Verhalten siehe unten.</td></tr>
  <tr><td>{ui("Erforderlich")}</td><td>an</td><td>Ein erforderliches Feld trägt einen roten Stern. {ui("Weiter")} bleibt gesperrt, bis es gefüllt ist.</td></tr>
  <tr><td>{ui("Auswahlmöglichkeiten")}</td><td>leer</td><td>Nur bei {ui("Auswahlliste")}: eine Möglichkeit je Zeile, in dieser Reihenfolge im Menü.</td></tr>
  <tr><td>{ui("Format-Maske — optional, prüft die Eingabe")}</td><td>leer</td><td>Nur bei {ui("Freitext")} und {ui("Zahl")}. Der Wert muss ganz zur Maske passen. Zeichen: <code>#</code> Ziffer, <code>A</code> Großbuchstabe, <code>a</code> beliebiger Buchstabe von A bis Z (ohne Umlaute), <code>?</code> beliebiges Zeichen außer Leerzeichen, <code>*</code> beliebige Folge, <code>\\</code> macht das nächste Zeichen zum normalen Zeichen. Andere Buchstaben und Zeichen müssen genau so stehen (Groß- und Kleinschreibung egal).</td></tr>
  <tr><td>{ui("Standardwert — optional, im Kiosk vorausgefüllt")}</td><td>leer</td><td>Vorgabe im Feld. Gilt nicht für {ui("Datum (Picker)")}.</td></tr>
  <tr><td>{ui("Hilfetext — im Kiosk unter dem Feld angezeigt")}</td><td>leer</td><td>Grauer Text unter dem Feld. Eine Fehlermeldung ersetzt ihn, solange sie angezeigt wird.</td></tr>
</table>
<h4>Verhalten im Kiosk</h4>
<ul>
  <li><b>Pflichtfelder:</b> {ui("Weiter")} wird aktiv, wenn alle erforderlichen Felder einen Wert haben. Leerzeichen am Anfang und Ende zählen nicht.</li>
  <li><b>Maske:</b> Passt der Wert nicht, erscheint unter dem Feld in Rot „Der Wert entspricht nicht dem erwarteten Format (PO-####).“, und {ui("Weiter")} bleibt gesperrt. Ein leeres optionales Feld wird nicht geprüft. Eine Maske aus nur Ziffern und Zeichen ohne Buchstaben öffnet bei {ui("Freitext")} die Zifferntastatur.</li>
  <li><b>{ui("Zahl")}:</b> Das Feld öffnet die Zifferntastatur mit Dezimalzeichen. Die App prüft nicht, ob der Wert eine Zahl ist. Wollen Sie das erzwingen, tragen Sie eine Maske wie <code>###</code> ein.</li>
  <li><b>{ui("Datum (Picker)")}:</b> Das Feld zeigt eine Datumsauswahl, vorbelegt mit dem heutigen Datum. Der Wert wird als <code>2026-12-10</code> gespeichert (Jahr-Monat-Tag); ein anderes Format lässt sich im Editor nicht einstellen. Weil immer ein Datum gesetzt ist, ist das Feld nie leer. Solche Werte vergleicht {ui("Wenn/Sonst")} als Datum.</li>
  <li><b>{ui("Auswahlliste")}:</b> Das Feld ist ein Menü mit einem Strich „—“ für „nichts gewählt“. Eine Auswahlliste, die keine nicht-leere Möglichkeit hat, zeigt der Kiosk nicht und zählt sie nie als Pflichtfeld.</li>
  <li><b>Vorbelegung:</b> Hat die Variable schon einen Wert, etwa aus einem früheren Baustein, aus einer OCR-Zone oder nach {ui("Zurück")}, steht er im Feld. Sonst gilt der Standardwert.</li>
  <li><b>Speichern:</b> Beim {ui("Weiter")} legt die App für jedes Feld mit Variablennamen eine Textvariable an, getrimmt. Auch ein leeres optionales Feld erzeugt die Variable mit leerem Wert; „ist leer“ trifft dann zu.</li>
  <li>Verwenden mehrere Bausteine denselben Variablennamen, gilt der zuletzt gespeicherte Wert.</li>
</ul>
<p>Beispiel: Ein Feld {ui("Bezeichnung — dem Kiosk-Nutzer über dem Feld angezeigt")} „Bestellnummer“, Variablenname <code>Bestellnr</code>, Maske <code>PO-####</code>, Hilfetext „Sie finden sie oben rechts auf dem Lieferschein.“ Der Besucher tippt „PO-12“: Die Fehlermeldung erscheint. Bei „po-1234“ geht es weiter, denn Literale in der Maske ignorieren die Groß- und Kleinschreibung.</p>
</details>

<h3 id="b-info">{ui("Info")}</h3>
<p>Ein Text für Hinweise, Unterweisungen, Übergaben oder eine Zusammenfassung.</p>
<ul>
  <li>{ui("Titel")}, Text und {ui("Darstellung")}: {ui("Normal")}, {ui("Hinweis")}, {ui("Warnung")} oder {ui("Notfall")}.</li>
  <li>{ui("Erfasste Werte anzeigen")}: zeigt die bisher erfassten Werte auf dem Bildschirm.</li>
  <li>{ui("Bestätigung verlangen")}: Der Besucher muss bestätigen, bevor es weitergeht. Der Text der Bestätigung lässt sich ändern. In einer optionalen Variable wird der Zeitpunkt gespeichert.</li>
  <li>Wartezeit: „Weiter“ ist erst nach einer Zeit von 5 bis 300 Sekunden möglich (Standard: sofort). Mit „Automatisch weiter“ geht es nach 5 bis 600 Sekunden von selbst weiter (Standard: aus).</li>
  <li>{ui("Übergabe an eine andere Person")}: für Texte wie „Bitte bringen Sie das iPad zurück zur Rezeption“. Mit {ui("Weiter nur mit Admin-PIN")} kann nur das Personal weitertippen.</li>
</ul>

<details id="b-info-detail"><summary>Info: alle Einstellungen und das Verhalten im Kiosk</summary>
<table>
  <tr><th>Einstellung</th><th>Standard</th><th>Wirkung</th></tr>
  <tr><td>{ui("Titel")}</td><td>leer (neu: „Hinweis“)</td><td>Überschrift.</td></tr>
  <tr><td>{ui("Text")}</td><td>leer</td><td>Haupttext, mehrzeilig. Platzhalter und Übersetzungen möglich.</td></tr>
  <tr><td>{ui("Darstellung")}</td><td>{ui("Normal")}</td><td>{ui("Normal")}: Info-Symbol in der Akzentfarbe. {ui("Hinweis")}: Glühbirne, blau. {ui("Warnung")}: Dreieck, orange. {ui("Notfall")}: Achteck, rot, und der ganze Bildschirm ist rot hinterlegt.</td></tr>
  <tr><td>{ui("Erfasste Werte anzeigen")}</td><td>aus</td><td>Zeigt eine Karte mit den bisher erfassten Werten.</td></tr>
  <tr><td>{ui("Bestätigung verlangen")}</td><td>aus</td><td>Zeigt einen Schalter. {ui("Weiter")} ist erst nach dem Einschalten möglich.</td></tr>
  <tr><td>{ui("Text der Bestätigung — leer = Standardtext")}</td><td>leer</td><td>Nur sichtbar mit {ui("Bestätigung verlangen")}. Leer steht dort „Ich habe die Hinweise gelesen und verstanden.“ Übersetzbar.</td></tr>
  <tr><td>{ui("Variable für den Zeitpunkt — optional")}</td><td>leer</td><td>Nur sichtbar und wirksam mit {ui("Bestätigung verlangen")}. Speichert beim {ui("Weiter")} die Uhrzeit des iPads als <code>2026-12-10 14:35</code>.</td></tr>
  <tr><td>„Weiter“ sofort möglich / „Weiter“ nach n s</td><td>0 (sofort)</td><td>Wartezeit in Sekunden, 0 bis 300 in Schritten von 5. Der Kiosk zählt „Weiter in n s“ herunter.</td></tr>
  <tr><td>Nicht automatisch weiter / Automatisch weiter nach n s</td><td>0 (aus)</td><td>0 bis 600 in Schritten von 5. Der Kiosk zeigt „Geht automatisch weiter in n s“.</td></tr>
  <tr><td>{ui("Übergabe an eine andere Person")}</td><td>aus</td><td>Zeigt ein Personen-Symbol. Im Editor heißt der Baustein dann {ui("Übergabe")}. Ohne PIN ist das nur ein Hinweistext.</td></tr>
  <tr><td>{ui("Weiter nur mit Admin-PIN")}</td><td>aus</td><td>Nur bei Übergabe. {ui("Weiter")} trägt ein Schloss und verlangt die Admin-PIN.</td></tr>
</table>
<h4>Verhalten im Kiosk</h4>
<ul>
  <li><b>Wartezeit:</b> Sie beginnt, sobald der Bildschirm erscheint. Nach {ui("Zurück")} und erneutem Öffnen beginnt sie von vorn.</li>
  <li><b>Automatisch weiter:</b> Der Bildschirm geht nach der eingestellten Zeit von selbst weiter. Ist die Wartezeit länger, gilt die längere von beiden. Mit {ui("Bestätigung verlangen")} oder mit Übergabe und PIN gibt es kein automatisches Weiter.</li>
  <li><b>Bestätigung:</b> Erst der Schalter, dann {ui("Weiter")}. Die Bestätigung gilt nicht als Unterschrift und erzeugt kein Dokument. Mit einer Variable halten Sie den Zeitpunkt fest.</li>
  <li><b>Übergabe mit PIN:</b> {ui("Weiter")} öffnet die PIN-Eingabe. Mit {ui("Abbrechen")} bleibt der Bildschirm stehen. Erst nach richtiger PIN geht es weiter.</li>
  <li><b>Werte anzeigen:</b> Die Karte listet alle Variablen des Ablaufs, die schon einen Wert haben, in der Reihenfolge des Ablaufs. Als Beschriftung dient die Bezeichnung des Eingabefelds bzw. der Titel der Auswahl, sonst der Variablenname. Leere Werte fehlen. Tabellen erscheinen als zusammengefasster Text.</li>
  <li>Der Baustein erzeugt kein Dokument und keine Eingabe. Er eignet sich auch als Zusammenfassung vor dem Senden.</li>
</ul>
<p>Beispiel Sicherheitsunterweisung: Darstellung {ui("Warnung")}, Text „Bitte tragen Sie Ihren Besucherausweis sichtbar.“, {ui("Bestätigung verlangen")} an, Variable <code>Unterwiesen</code>. Beispiel Übergabe: Text „Bitte bringen Sie das iPad zurück zur Rezeption.“, {ui("Übergabe an eine andere Person")} und {ui("Weiter nur mit Admin-PIN")} an.</p>
</details>

<h3 id="b-pdfformular">{ui("PDF-Formular")}</h3>
<p>Ein PDF-Formular, das im Kiosk ausgefüllt und unterschrieben wird. Die Optionen entsprechen dem PDF-Formular-Schritt eines Workflows
(siehe <a href="formulare.html">Formulare</a>). Gesendet wird nicht hier, sondern mit einem {ui("Senden")}-Baustein. Mit „Vorlage je Wert“ kann
je Sprache des Vorgangs oder je Wert einer Variable ein anderes PDF gelten. Passt kein Wert, gilt die Hauptvorlage.</p>

<details id="b-pdfformular-detail"><summary>PDF-Formular: alle Einstellungen und das Verhalten im Kiosk</summary>
<p>Die Maske entspricht dem PDF-Formular-Schritt eines Workflows (siehe <a href="formulare.html">Formulare</a>), mit diesen Unterschieden: Es gibt kein {ui("Erforderlich")} (der Ablauf bestimmt, ob der Bildschirm kommt) und keine Zustellziele (gesendet wird mit {ui("Senden")}).</p>
<table>
  <tr><th>Einstellung</th><th>Standard</th><th>Wirkung</th></tr>
  <tr><td>{ui("Dokumentname — für Zusammenführen, Senden und {stepName}")}</td><td>leer (neu: „Formular“)</td><td>Name des Dokuments im Ablauf und Titel des Bildschirms. Ist er leer, gilt „Formular“.</td></tr>
  <tr><td>{ui("Anleitung — optionaler Hinweis vor dem Ausfüllen")}</td><td>leer</td><td>Text unter dem Titel, bevor das Formular aufgeht. Wird nicht übersetzt.</td></tr>
  <tr><td>{ui("Zoomen im Formular erlauben")}</td><td>an</td><td>Erlaubt dem Besucher das Zoomen.</td></tr>
  <tr><td>{ui("PDF wählen …")} / {ui("PDF ersetzen …")}</td><td>keine PDF</td><td>Die Vorlage. Die App liest die Feldnamen ein.</td></tr>
  <tr><td>{ui("Vorlage wählen nach")}</td><td>{ui("Immer dieselbe Vorlage")}</td><td>Je Sprache des Vorgangs oder je Wert einer Variable eine andere PDF ({ui("Variante hinzufügen …")}). Passt kein Wert, gilt die Hauptvorlage.</td></tr>
  <tr><td>{ui("Unterschrift erforderlich")}</td><td>an</td><td>Ohne Unterschrift gelingt {ui("Fertig")} nicht.</td></tr>
  <tr><td>{ui("Unterschriftsfeld")}</td><td>{ui("Keines")}</td><td>Das PDF-Feld, in das die Unterschrift kommt. Ohne Feld steht sie unten rechts auf der letzten Seite. Eigene Bereiche im PDF ({ui("Bereiche im PDF antippen …")}) ersetzen diese einfache Einstellung.</td></tr>
  <tr><td>{ui("Pflichtfelder")}</td><td>keine</td><td>Felder, die gefüllt sein müssen.</td></tr>
  <tr><td>{ui("Pflichtfelder markieren")}</td><td>an</td><td>Leere Pflichtfelder sind orange hinterlegt, bis sie gefüllt sind.</td></tr>
  <tr><td>{ui("Optionale Felder markieren")}</td><td>aus</td><td>Leere optionale Felder sind blau hinterlegt. Die Markierung kommt nie ins fertige PDF.</td></tr>
  <tr><td>{ui("Feldtypen")}</td><td>{ui("Freitext")}</td><td>Je Textfeld Datum, Zahl oder Auswahlliste. Dazu {ui("Automatisch ausfüllen")} und {ui("Im Kiosk änderbar")}.</td></tr>
  <tr><td>{ui("Foto-Anhänge erlauben")}</td><td>aus</td><td>Mit Fotos als zusätzliche Seiten, höchstens 3 (einstellbar 1 bis 10).</td></tr>
  <tr><td>{ui("Fortsetzung")}</td><td>nicht gesetzt</td><td>Entsteht über das Menü des Bausteins ({ui("Fortsetzung mit Haltepunkt anlegen")}). Das Formular übernimmt dann beim ersten Öffnen Eingaben, Unterschriften und Fotos des früheren Formulars. Das fertige Dokument trägt denselben Namen und ersetzt das frühere.</td></tr>
</table>
<h4>Verhalten im Kiosk</h4>
<ul>
  <li>Der Ablauf zeigt zuerst einen Bildschirm mit dem Dokumentnamen und der Anleitung und öffnet das Formular sofort als Vollbild. Das passiert einmal je Aufruf des Bildschirms.</li>
  <li>Im Formular steht oben links {ui("Abbrechen")}. Es schließt nur das Formular; der Ablauf bleibt auf dem Bildschirm mit der Schaltfläche {ui("Formular ausfüllen")}. Mit {ui("Fertig")} geht es weiter. Fehlen Pflichtfelder oder die Unterschrift, meldet die App das, statt zu sperren.</li>
  <li>Nach {ui("Fertig")} wird das Formular lokal zu einem PDF zusammengesetzt. Die Werte der Felder werden zu Variablen mit dem Namen des PDF-Feldes. Leere Felder erzeugen keine Variable. Angehakte Kontrollkästchen ergeben „Ja“, nicht angehakte Einzel-Kontrollkästchen „Nein“.</li>
  <li>Das Dokument trägt den Dokumentnamen und steht {ui("Zusammenführen")}, {ui("Bericht erzeugen")} und {ui("Senden")} zur Verfügung.</li>
</ul>
</details>

<h3 id="b-scan">{ui("Dokument scannen")}</h3>
<p>Ein Papierdokument wird mit der Kamera gescannt.</p>
<ul>
  <li>{ui("Titel")} (leer = Dokumentname), Anleitung und {ui("Erforderlich")} (Standard: an).</li>
  <li>{ui("Dokumentname — für Zusammenführen, Senden und {stepName}")}: unter diesem Namen steht das Dokument später in den Bausteinen {ui("Zusammenführen")} und {ui("Senden")} bereit.</li>
  <li>{ui("Seiten, Prüfungen und OCR-Zonen")}: öffnet dieselben Einstellungen wie ein Scan-Schritt (siehe <a href="scannen.html">Dokumente scannen</a>).</li>
  <li>Scan-Versuche: Standardmäßig darf der Besucher beliebig oft neu scannen, wenn ein Scan abgelehnt wird. Sie können auf 1 bis 10 Versuche begrenzen. Dann nennen Sie eine Variable „Versuche aufgebraucht“, die danach „Ja“ enthält. Mit {ui("Wenn/Sonst")} leiten Sie solche Fälle auf einen anderen Weg.</li>
</ul>

<details id="b-scan-detail"><summary>Dokument scannen: alle Einstellungen und das Verhalten im Kiosk</summary>
<table>
  <tr><th>Einstellung</th><th>Standard</th><th>Wirkung</th></tr>
  <tr><td>{ui("Art")}</td><td>{ui("Dokument")}</td><td>Wechselt zwischen {ui("Dokument")}, {ui("Fotos")} und {ui("Code")}. Es ist derselbe Baustein mit drei Gesichtern; die Abschnitte dazu stehen hier und unten.</td></tr>
  <tr><td>{ui("Titel — leer = Dokumentname")}</td><td>leer</td><td>Überschrift. Leer steht dort der Dokumentname, sonst „Dokument“.</td></tr>
  <tr><td>{ui("Anleitung — optional")}</td><td>leer</td><td>Text unter dem Titel.</td></tr>
  <tr><td>{ui("Erforderlich")}</td><td>an</td><td>Ohne Pflicht erscheint {ui("Überspringen")}.</td></tr>
  <tr><td>{ui("Dokumentname — für Zusammenführen, Senden und {stepName}")}</td><td>leer (neu: „Dokument“)</td><td>Name des PDF im Ablauf.</td></tr>
  <tr><td>{ui("Seiten, Prüfungen und OCR-Zonen")}</td><td>Mindestanzahl 1, Höchstanzahl unbegrenzt, Seiten drehen an</td><td>Öffnet die {ui("Scan-Einstellungen")}: Seitenzahl, {ui("Seiten automatisch drehen")}, {ui("Dokumenten-Verifikation")}, {ui("Eingaben nach diesem Scan")}, Referenzscan und OCR-Zonen. Erklärt unter <a href="scannen.html">Dokumente scannen</a>. Zustellziele gibt es hier nicht.</td></tr>
  <tr><td>{ui("Bei Ablehnung beliebig oft neu scannen")} / {ui("Höchstens n Scan-Versuche")}</td><td>0 (beliebig oft)</td><td>Begrenzt die abgewiesenen Scans auf 1 bis 10.</td></tr>
  <tr><td>{ui("Variable „Versuche aufgebraucht“ (wird „Ja“)")}</td><td>leer</td><td>Nur bei begrenzten Versuchen sichtbar. Wird „Ja“, wenn die Versuche aufgebraucht sind.</td></tr>
</table>
<h4>Verhalten im Kiosk</h4>
<ul>
  <li><b>Ablauf:</b> Titel, Anleitung und {ui("Scannen starten")}. Ist die Mindestzahl größer als 1, steht „Mindestens n Seiten erwartet.“ auf dem Bildschirm. Die Höchstzahl wird nicht vorab genannt.</li>
  <li><b>Seitenzahl:</b> Zu wenige oder zu viele Seiten führen zu einer roten Meldung („Dieses Dokument benötigt mindestens n Seiten.“ bzw. „… darf höchstens n Seiten haben.“). Der Besucher scannt erneut. Das zählt nicht als Versuch.</li>
  <li><b>Abgewiesener Scan:</b> Erfüllt der Scan die Prüfungen nicht, meldet die App {ui("Das sieht nicht wie das erwartete Dokument aus")} mit den fehlenden Merkmalen und bietet {ui("Erneut scannen")} und {ui("Abbrechen")} an. {ui("Abbrechen")} schließt nur die Meldung. Die Seiten werden nicht gespeichert. Jede Abweisung zählt als Versuch.</li>
  <li><b>Versuche aufgebraucht:</b> Bei der letzten erlaubten Abweisung meldet die App {ui("Das Dokument wurde nicht erkannt")}. Nach {ui("Weiter")} geht der Ablauf ohne dieses Dokument weiter, und die Variable steht auf „Ja“. Sonst bleibt sie ungesetzt; werten Sie sie mit „ist ausgefüllt“ oder „ist gleich Ja“ aus. Der Zähler beginnt neu, sobald der Bildschirm neu aufgerufen wird, etwa nach {ui("Zurück")}.</li>
  <li><b>Werte bestätigen:</b> Gibt es unsichere OCR-Werte oder {ui("Eingaben nach diesem Scan")}, erscheint ein Blatt zum Bestätigen. {ui("Weiter")} übernimmt den Scan. {ui("Scan verwerfen")} verwirft ihn; der Bildschirm bleibt, und der Besucher scannt neu. Das zählt nicht als Versuch.</li>
  <li><b>Ergebnis:</b> Die Seiten werden ein PDF im A4-Format mit dem Dokumentnamen. Die Werte der Zonen und Eingaben werden zu Variablen.</li>
  <li><b>Überspringen:</b> Ohne Pflicht geht es mit {ui("Überspringen")} ohne Dokument weiter.</li>
  <li>Bricht der Scanner selbst ab oder scheitert, meldet die App „Der Scan ist fehlgeschlagen. Bitte versuchen Sie es erneut.“</li>
</ul>
<p>Beispiel Wareneingang: Titel „Lieferschein scannen“, Dokumentname „Lieferschein“, höchstens 3 Scan-Versuche, Variable <code>NichtErkannt</code>. Ein {ui("Wenn/Sonst")} mit „NichtErkannt ist gleich Ja“ schickt solche Fälle auf einen Weg mit einer {ui("Info")} „Bitte wenden Sie sich an das Personal.“ und einem Abbruch.</p>
</details>

<h3 id="b-fotos">{ui("Fotos")}</h3>
<p>Ein Bildschirm zum Aufnehmen von Fotos. Die Fotos werden ein PDF.</p>
<ul>
  <li>Dokumentname für das PDF, Titel, Anleitung und {ui("Erforderlich")}.</li>
  <li>{ui("Mindestens")} (ab 1) und {ui("Höchstens")} (bis zu 30) Fotos. Eine neue Foto-Seite startet mit mindestens 1 und höchstens 10 Fotos.</li>
  <li>{ui("Feste Positionen — optional, durch Komma getrennt")}, z.&nbsp;B. „Front, Heck, Links, Rechts“. Dann fragt der Kiosk die Fotos der Reihe nach ab („Foto aufnehmen: Front“).</li>
</ul>

<details id="b-fotos-detail"><summary>Fotos: alle Einstellungen und das Verhalten im Kiosk</summary>
<p>Fotos ist der Baustein {ui("Dokument scannen")} mit {ui("Art")} = {ui("Fotos")}. Titel, Anleitung und {ui("Erforderlich")} gelten wie dort.</p>
<table>
  <tr><th>Einstellung</th><th>Standard</th><th>Wirkung</th></tr>
  <tr><td>{ui("Dokumentname — die Fotos werden ein PDF")}</td><td>leer (neu: „Fotos“)</td><td>Name des PDF. Leer gilt „Fotos“.</td></tr>
  <tr><td>{ui("Mindestens n Fotos")}</td><td>1</td><td>Von 1 bis zur Höchstzahl.</td></tr>
  <tr><td>{ui("Höchstens n Fotos")}</td><td>10</td><td>Bis zur Mindestzahl hinunter, bis höchstens 30.</td></tr>
  <tr><td>{ui("Feste Positionen — optional, durch Komma getrennt")}</td><td>leer</td><td>Benannte Positionen wie „Front, Heck, Links, Rechts“. Komma trennt die Namen, ein Name kann also kein Komma enthalten.</td></tr>
</table>
<h4>Verhalten im Kiosk</h4>
<ul>
  <li><b>Freie Fotos:</b> {ui("Foto aufnehmen")} öffnet die Kamera. Unter den Fotos steht „n von m Fotos“. {ui("Weiter")} wird aktiv, sobald die Mindestzahl erreicht ist (bei einem nicht erforderlichen Baustein sofort). Ist die Höchstzahl erreicht, verschwindet {ui("Foto aufnehmen")}. Jedes Foto lässt sich über das Kreuz an der Vorschau entfernen.</li>
  <li><b>Feste Positionen:</b> Der Knopf heißt {ui("Foto aufnehmen: Front")}, dann „Heck“ und so weiter. Mindest- und Höchstzahl der Einstellung gelten dann nicht; die Zahl der Positionen ist beides, wenn der Baustein erforderlich ist. Ist er nicht erforderlich, genügt jede Zahl ab 0. Entfernen lässt sich nur das zuletzt aufgenommene Foto, damit die Namen nicht verrutschen. Die Namen erscheinen nur bei der Aufnahme, nicht im PDF.</li>
  <li><b>Ohne Kamera</b> (Simulator, Mac-Verwaltungsstation) öffnet {ui("Foto aufnehmen")} die Fotomediathek, jeweils für ein Bild.</li>
  <li><b>Ergebnis:</b> Jedes Foto wird auf höchstens 1600 Pixel Kantenlänge verkleinert und ist eine Seite im A4-Format. Quer aufgenommene Fotos ergeben eine Querseite. Das PDF liegt unter dem Dokumentnamen im Ablauf. Eine Variable entsteht nicht.</li>
  <li><b>Ohne Foto:</b> Ist der Baustein nicht erforderlich und der Besucher tippt {ui("Weiter")} ohne Foto, entsteht kein Dokument.</li>
</ul>
</details>

<h3 id="b-code">{ui("Code scannen")}</h3>
<p>Liest Barcodes und QR-Codes mit der Kamera in eine Variable. Der Code lässt sich auch von Hand eingeben. Sie legen Titel, Anleitung,
{ui("Erforderlich")} und den Namen der Variable fest.</p>

<details id="b-code-detail"><summary>Code scannen: alle Einstellungen und das Verhalten im Kiosk</summary>
<p>Code scannen ist der Baustein {ui("Dokument scannen")} mit {ui("Art")} = {ui("Code")}. Titel (leer: „Code scannen“), Anleitung und {ui("Erforderlich")} (an) gelten wie dort.</p>
<table>
  <tr><th>Einstellung</th><th>Standard</th><th>Wirkung</th></tr>
  <tr><td>{ui("Variable für den Code")}</td><td>leer (neu: „Code“)</td><td>Hier steht der gelesene Text. Ohne Namen speichert die App nichts; der Bildschirm bleibt trotzdem erforderlich, wenn {ui("Erforderlich")} an ist.</td></tr>
</table>
<h4>Verhalten im Kiosk</h4>
<ul>
  <li>Der Besucher tippt {ui("Code scannen")}. Die Kamera liest den ersten erkannten Code und geht sofort weiter, ohne Bestätigung. Erkannt werden QR-, Aztec-, Data-Matrix- und PDF417-Codes sowie EAN-13, EAN-8, UPC-E, Code 128, Code 39, Code 93, ITF-14 und Interleaved 2 of 5.</li>
  <li>Alternativ tippt der Besucher den Code unter {ui("Oder Code von Hand eingeben")} ein und bestätigt mit {ui("Weiter")} oder der Return-Taste. Ohne Kamera (Simulator, Mac-Verwaltungsstation) heißt das Feld {ui("Code eingeben")}.</li>
  <li>Verweigert der Besucher die Kamera oder fällt sie aus, erscheint „Die Kamera ist nicht verfügbar. Bitte geben Sie den Code von Hand ein.“</li>
  <li>Ein von Hand eingegebener Wert wird ohne Leerzeichen und Zeilenumbrüche am Rand als Text gespeichert; ein von der Kamera gelesener Code wird unverändert übernommen. Es gibt keine Maske und keine weitere Prüfung. Prüfen Sie ihn bei Bedarf mit {ui("Wenn/Sonst")}.</li>
  <li>Ist der Baustein nicht erforderlich, geht {ui("Weiter")} auch ohne Code; die Variable ist dann leer.</li>
  <li>Nach {ui("Zurück")} steht der zuvor gelesene Code wieder im Feld.</li>
</ul>
<p>Beispiel: Variable <code>Seriennummer</code>, danach {ui("Nachschlagen")} in einer Datenliste mit der Spalte „Seriennummer“. Der Weg {ui("Nicht gefunden")} zeigt eine {ui("Info")} „Gerät unbekannt“.</p>
</details>

<h3 id="b-unterschrift">{ui("Unterschrift")}</h3>
<p>Eine Unterschriftsseite mit Erklärung. Sie legen den Titel, die Erklärung über dem Unterschriftsfeld und eine Rolle unter der Unterschrift
fest (z.&nbsp;B. „Kunde“). Das Ergebnis ist eine Seite mit Erklärung, Unterschrift, Rolle und Zeitpunkt. Der Dokumentname der Signaturseite
(Standard: das Wort „Unterschrift“ bzw. „Signature“ in der App-Sprache beim Anlegen) dient dem Zusammenführen mit anderen Dokumenten. In einer optionalen Variable wird der Zeitpunkt gespeichert.</p>

<details id="b-unterschrift-detail"><summary>Unterschrift: alle Einstellungen und das Verhalten im Kiosk</summary>
<table>
  <tr><th>Einstellung</th><th>Standard</th><th>Wirkung</th></tr>
  <tr><td>{ui("Titel")}</td><td>leer (neu: „Unterschrift“)</td><td>Überschrift am Bildschirm und auf der Signaturseite. Am Bildschirm steht bei leerem Titel „Unterschrift“, auf der Signaturseite dann keine Überschrift.</td></tr>
  <tr><td>{ui("Erklärung über dem Unterschriftsfeld")}</td><td>leer</td><td>Text über dem Feld und auf der Signaturseite, z.&nbsp;B. „Ich bestätige den Empfang der Ware.“ Platzhalter möglich.</td></tr>
  <tr><td>{ui("Rolle unter der Unterschrift — optional")}</td><td>leer</td><td>Steht unter dem Feld und auf der Seite, z.&nbsp;B. „Kunde“.</td></tr>
  <tr><td>{ui("Dokumentname der Signaturseite")}</td><td>leer (neu: „Unterschrift“)</td><td>Name des Dokuments. Leer gilt das Wort „Unterschrift“ bzw. „Signature“ in der App-Sprache. Mit diesem Namen wählen Sie die Seite in {ui("Zusammenführen")}, {ui("Senden")} und {ui("Vorlage befüllen")}.</td></tr>
  <tr><td>{ui("Variable für den Zeitpunkt — optional")}</td><td>leer</td><td>Speichert die Uhrzeit des iPads als <code>2026-12-10 14:35</code>.</td></tr>
</table>
<h4>Verhalten im Kiosk</h4>
<ul>
  <li>Der Besucher zeichnet im Feld (320 Punkte hoch). {ui("Löschen")} leert es. {ui("Weiter")} ist erst aktiv, wenn die Unterschrift eine Mindestgröße hat (Diagonale mindestens 24 Punkte). Ein Tippen oder kleiner Strich genügt nicht; dann erscheint „Das ist zu wenig — bitte unterschreiben Sie im Feld.“</li>
  <li>Die Unterschrift ist immer schwarz auf durchsichtigem Grund, auch im Dunkelmodus.</li>
  <li><b>Signaturseite:</b> eine A4-Seite mit Titel (fett), Erklärung, der Unterschrift auf einer Linie und darunter „Rolle · Datum Uhrzeit“. Datum und Uhrzeit folgen der Sprache des Vorgangs, wenn die App sie kennt. Eine zu große Unterschrift wird verkleinert, nie vergrößert.</li>
  <li>Dieselbe Unterschrift steht zusätzlich als Bild unter dem Dokumentnamen bereit; {ui("Vorlage befüllen")} setzt sie in ein PDF-Feld.</li>
  <li>Zwei Unterschrift-Bausteine mit gleichem Dokumentnamen: Die spätere Seite ersetzt die frühere. Geben Sie jedem Unterzeichner einen eigenen Namen (z.&nbsp;B. „Unterschrift A“, „Unterschrift B“).</li>
  <li>Nach {ui("Zurück")} beginnt das Feld leer.</li>
</ul>
</details>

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

<details id="b-pruefliste-detail"><summary>Prüfliste / Quiz: alle Einstellungen und das Verhalten im Kiosk</summary>
<p>Im Editor heißt der Baustein {ui("Prüfliste")}, mit eingeschaltetem Quiz {ui("Quiz")}.</p>
<table>
  <tr><th>Einstellung</th><th>Standard</th><th>Wirkung</th></tr>
  <tr><td>{ui("Titel")}, {ui("Hinweis — optional")}</td><td>leer (neu: „Prüfliste“)</td><td>Überschrift und Text. Platzhalter und Übersetzungen möglich.</td></tr>
  <tr><td>{ui("Quiz (richtige Antworten, Bestehensgrenze)")}</td><td>aus</td><td>Schaltet je Prüfpunkt die richtige Antwort, die Punktzahl und die Bestehensgrenze frei. Das Symbol ist dann ein Fragezeichen statt einer Liste.</td></tr>
  <tr><td>{ui("Prüfpunkt bzw. Frage")}</td><td>neu: „Prüfpunkt 1“</td><td>Text des Punkts. Der Kiosk nummeriert ihn („1. …“).</td></tr>
  <tr><td>{ui("Richtig")}</td><td>{ui("—")}</td><td>Nur im Quiz: {ui("Ja")} oder {ui("Nein")} als richtige Antwort. Mit „—“ zählt der Punkt nicht zur Punktzahl.</td></tr>
  <tr><td>{ui("Variable — optional")}</td><td>leer</td><td>Speichert die Antwort dieses Punkts.</td></tr>
  <tr><td>{ui("„Entfällt“ anbieten")}</td><td>an</td><td>Fügt neben {ui("Ja")} und {ui("Nein")} den Knopf {ui("Entfällt")} hinzu.</td></tr>
  <tr><td>{ui("Bei „Nein“ Kommentar verlangen")}</td><td>aus</td><td>Bei „Nein“ ist der Kommentar Pflicht. Ohne Pflicht bleibt das Feld optional.</td></tr>
  <tr><td>{ui("Bei „Nein“ Foto verlangen")}</td><td>aus</td><td>Bei „Nein“ ist mindestens ein Foto Pflicht.</td></tr>
  <tr><td>{ui("Dokumentname der Fotos")}</td><td>leer</td><td>Nur mit Foto-Pflicht sichtbar. <b>Ohne Namen speichert die App die Fotos nicht.</b></td></tr>
  <tr><td>{ui("Bestanden ab n richtigen Antworten")}</td><td>0</td><td>Nur im Quiz, 0 bis zur Zahl der Punkte.</td></tr>
  <tr><td>{ui("Variable für die Punktzahl")}</td><td>leer</td><td>Nur im Quiz. Anzahl richtiger Antworten.</td></tr>
  <tr><td>{ui("Variable für die Anzahl „Nein“")}</td><td>leer (neu: „Mängel“)</td><td>Zählt alle Antworten „Nein“.</td></tr>
  <tr><td>{ui("Variable „bestanden“ (Ja/Nein)")}</td><td>leer (neu: „Bestanden“)</td><td>„Ja“ oder „Nein“.</td></tr>
  <tr><td>{ui("Tabelle aller Antworten — optional")}</td><td>leer</td><td>Tabelle mit den Spalten <code>Punkt</code>, <code>Antwort</code> und <code>Kommentar</code>, eine Zeile je Prüfpunkt.</td></tr>
</table>
<h4>Verhalten im Kiosk</h4>
<ul>
  <li>Jeder Punkt hat die Knöpfe {ui("Ja")} (grün), {ui("Nein")} (rot) und, wenn angeboten, {ui("Entfällt")} (grau). {ui("Weiter")} wird aktiv, wenn jeder Punkt beantwortet ist. Ein Punkt lässt sich nicht abwählen, nur umstellen.</li>
  <li>Bei „Nein“ erscheint ein Kommentarfeld: „Kommentar (Pflicht)“ bzw. „Kommentar (optional)“. Mit Foto-Pflicht kommt {ui("Foto aufnehmen")} dazu.</li>
  <li>Der Kiosk zeigt keine Auswertung. Auch im Quiz erfährt der Besucher nicht, welche Antworten richtig waren. Das Ergebnis steht nur in den Variablen. Eine Rückmeldung bauen Sie mit {ui("Wenn/Sonst")} und {ui("Info")}.</li>
  <li><b>Gespeicherte Werte:</b> Die Antworten stehen immer als „Ja“, „Nein“ und „entfällt“ in den Variablen, auch in einer englischen App und bei übersetzten Knöpfen. Bedingungen vergleichen mit genau diesen Wörtern (Groß- und Kleinschreibung egal).</li>
  <li><b>Berechnung:</b> Anzahl „Nein“ = alle Punkte mit „Nein“. Punktzahl = Punkte, bei denen die Antwort der richtigen Antwort entspricht; „entfällt“ ist nie richtig. „bestanden“ gilt im Quiz bei Punktzahl ab der Grenze, sonst bei null „Nein“. Liegt die Grenze über der Zahl der Punkte mit richtiger Antwort, ist Bestehen unmöglich.</li>
  <li><b>Tabelle:</b> Die Spaltennamen sind fest deutsch. Die Spalte <code>Punkt</code> enthält den Basistext des Prüfpunkts, nicht die Übersetzung.</li>
  <li><b>Fotos:</b> Die Fotos aller Punkte werden in der Reihenfolge der Punkte ein PDF. Ein aufgenommenes Foto lässt sich auf diesem Bildschirm nicht wieder entfernen. Stellt der Besucher den Punkt danach auf „Ja“, bleibt das Foto trotzdem im PDF. Auch ein Kommentar bleibt erhalten und steht in der Tabelle.</li>
  <li>Eine Prüfliste ohne Punkte lässt sich mit {ui("Weiter")} sofort abschließen.</li>
  <li>Nach {ui("Zurück")} beginnt der Bildschirm ohne Antworten.</li>
</ul>
<p>Beispiel Unterweisung: Quiz mit drei Fragen, richtig sind „Nein“, „Ja“, „Ja“, {ui("„Entfällt“ anbieten")} aus, Bestehensgrenze 3, Variablen <code>Punkte</code> und <code>Bestanden</code>. Danach prüft {ui("Wenn/Sonst")}: <code>Bestanden</code> ist gleich „Nein“ → {ui("Info")} „Leider nicht bestanden“ und {ui("Zurück zu")} der Unterweisung (höchstens 2 Mal), danach {ui("Ende")} mit Abbruch. Beispiel Wareneingang: drei Prüfpunkte, Kommentar und Foto bei „Nein“, Dokumentname „Mängelfotos“, Variable <code>Mängel</code>.</p>
</details>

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

<details id="b-positionen-detail"><summary>Positionen: alle Einstellungen und das Verhalten im Kiosk</summary>
<table>
  <tr><th>Einstellung</th><th>Standard</th><th>Wirkung</th></tr>
  <tr><td>{ui("Titel")}, {ui("Hinweis — optional")}</td><td>leer (neu: „Positionen“)</td><td>Überschrift und Text.</td></tr>
  <tr><td>{ui("Erfassung")}</td><td>{ui("Ist-Menge eingeben")}</td><td>Je Zeile eine Menge ({ui("Ist-Menge eingeben")}) oder ein Schalter ({ui("Abhaken")}).</td></tr>
  <tr><td>{ui("Tabellen-Variable — z.B. aus „Nachschlagen“ (alle passenden Zeilen)")}</td><td>leer</td><td>Name einer Tabelle (oder Liste) aus einem früheren Baustein. Auch <code>{{var:Name}}</code> ist erlaubt. Ist sie gesetzt, entfallen die festen Positionen.</td></tr>
  <tr><td>{ui("Oder feste Positionen — eine je Zeile")}</td><td>leer</td><td>Nur ohne Tabellen-Variable. Leere Zeilen entfallen.</td></tr>
  <tr><td>{ui("Spalte mit der Bezeichnung")}</td><td>leer</td><td>Nur sichtbar mit Tabellen-Variable. Spalte der Tabelle mit dem Zeilentext. Ohne Angabe oder bei fehlender Spalte nimmt die App irgendeinen Wert der Zeile; dessen Reihenfolge ist nicht festgelegt. Tragen Sie deshalb immer eine Spalte ein.</td></tr>
  <tr><td>{ui("Spalte mit der Soll-Menge — optional")}</td><td>leer</td><td>Nur sichtbar mit Tabellen-Variable. Spalte mit der Soll-Menge. Ohne Soll gibt es keine Abweichungen im Mengen-Modus.</td></tr>
  <tr><td>{ui("Einheit — optional")}</td><td>leer</td><td>Steht hinter Soll und Summe im Kiosk (z.&nbsp;B. „Stk“), nicht in der Tabelle.</td></tr>
  <tr><td>{ui("Ist mit Soll vorbelegen")}</td><td>an</td><td>Nur im Mengen-Modus. Trägt die Soll-Menge als Ist-Menge ein; der Besucher ändert nur Abweichungen.</td></tr>
  <tr><td>{ui("Kommentar verlangen")}</td><td>an</td><td>Bei Abweichung ist ein Grund Pflicht („Grund der Abweichung (Pflicht)“). Sonst ist er optional.</td></tr>
  <tr><td>{ui("Foto verlangen")}</td><td>aus</td><td>Bei Abweichung ist mindestens ein Foto Pflicht.</td></tr>
  <tr><td>{ui("Dokumentname der Fotos")}</td><td>leer</td><td>Nur mit Foto-Pflicht sichtbar. <b>Ohne Namen speichert die App die Fotos nicht.</b></td></tr>
  <tr><td>{ui("Tabelle mit allen Positionen — optional")}</td><td>leer (neu: „Positionen“)</td><td>Ergebnis-Tabelle: alle Spalten der Quelle plus <code>Ist</code>, <code>Abweichung</code> und <code>Kommentar</code>. Bei festen Positionen heißt die erste Spalte <code>Position</code>.</td></tr>
  <tr><td>{ui("Variable für die Summe")}</td><td>leer (neu: „Summe“)</td><td>Summe der Ist-Mengen, im Haken-Modus Anzahl der abgehakten Zeilen.</td></tr>
  <tr><td>{ui("Variable für die Gesamtabweichung in %")}</td><td>leer</td><td>Gesamtabweichung in Prozent, eine Nachkommastelle.</td></tr>
  <tr><td>{ui("Variable für die Anzahl abweichender Positionen")}</td><td>leer</td><td>Anzahl der Zeilen mit Abweichung.</td></tr>
</table>
<h4>Verhalten im Kiosk</h4>
<ul>
  <li><b>Zeilen:</b> Jede Zeile zeigt die Bezeichnung, darunter „Soll: n Einheit“, wenn ein Soll bekannt ist, und rechts das Eingabefeld bzw. den Schalter. Ist die Tabelle leer oder die Variable nicht gesetzt, steht „Keine Positionen vorhanden.“ und {ui("Weiter")} ist trotzdem möglich. Es gibt dann keinen Rückgriff auf feste Positionen.</li>
  <li><b>Mengen-Modus:</b> Jede Zeile braucht eine Zahl, auch ohne Soll; sonst bleibt {ui("Weiter")} gesperrt. Das Feld öffnet die Zifferntastatur mit Dezimalzeichen. Die App liest „1,5“ und „1.5“ als 1,5. Mit einem Komma gelten Punkte als Tausenderpunkte („1.234,5“ = 1234,5); „1.234“ ohne Komma gilt als 1,234. Ein Soll, das keine Zahl ist, gibt keine Abweichung.</li>
  <li><b>Abweichung (Mengen-Modus):</b> Die Ist-Menge ist ungleich der Soll-Menge. Die Zeile bekommt einen orangen Rand und das Feld „Grund der Abweichung“, bei Foto-Pflicht auch {ui("Foto aufnehmen")}.</li>
  <li><b>Haken-Modus:</b> Alle Schalter beginnen aus. Eine nicht abgehakte Zeile ist eine Abweichung und verlangt, falls eingestellt, einen Grund. Die Vorbelegung gilt hier nicht. „Ist“ ergibt in der Tabelle „Ja“ oder „Nein“.</li>
  <li><b>Anzeige:</b> Unter den Zeilen steht die laufende Summe („Summe: 17 Stk“, im Haken-Modus „Abgehakt: 3 von 5“) und, wenn ein Soll bekannt ist, „Abweichung: x %“.</li>
  <li><b>Gesamtabweichung:</b> Summe der Beträge |Ist − Soll| geteilt durch die Summe der Soll-Mengen mal 100, nur über Zeilen mit Soll. Mehr als erwartet zählt also wie weniger. Ohne Soll bleibt die Variable leer. Im Haken-Modus gilt eine abgehakte Zeile als Ist = Soll, eine nicht abgehakte als 0.</li>
  <li><b>Zahlenformat der Ergebnisse:</b> Ganze Zahlen ohne Nachkommastellen, sonst bis zu zwei (Summe) bzw. eine (Prozent). Enthält ein Soll oder eine Eingabe ein Komma, schreibt die App das Ergebnis mit Komma, sonst mit Punkt.</li>
  <li><b>Fotos:</b> Wie bei der Prüfliste: nicht entfernbar, auch bei später aufgehobener Abweichung im PDF.</li>
  <li>Nach {ui("Zurück")} beginnt der Bildschirm neu, mit der Vorbelegung.</li>
</ul>
<p>Beispiel Lieferung prüfen: {ui("Nachschlagen")} liefert alle Zeilen einer Lieferung als Tabelle <code>Lieferung</code> mit den Spalten „Bezeichnung“ und „Menge“. Positionen: Tabellen-Variable <code>Lieferung</code>, Bezeichnung „Bezeichnung“, Soll „Menge“, Einheit „Stk“, Variablen <code>Summe</code> und <code>AbweichungProzent</code>. Danach schickt {ui("Wenn/Sonst")} bei „AbweichungProzent größer als 5“ eine Mail an die Disposition.</p>
</details>

<h3 id="b-wenn">{ui("Wenn/Sonst")}</h3>
<p>Verzweigt je nach erfassten Werten. Jeder Fall hat eine Bezeichnung (optional), eine oder mehrere Bedingungen und einen eigenen Weg. Der erste
zutreffende Fall läuft, sonst der Weg {ui("Sonst")}.</p>
<ul>
  <li>Bedingung: eine Variable, ein Vergleich und ein Wert. Vergleiche: {ui("ist gleich")}, {ui("ist ungleich")}, {ui("enthält")}, {ui("enthält nicht")}, {ui("ist leer")}, {ui("ist ausgefüllt")}, {ui("größer als")}, {ui("größer oder gleich")}, {ui("kleiner als")}, {ui("kleiner oder gleich")}.</li>
  <li>{ui("Mit anderer Variable vergleichen")}: Der Vergleichswert ist dann eine zweite Variable.</li>
  <li>Bei mehreren Bedingungen: {ui("Alle müssen zutreffen")} oder {ui("Eine genügt")}.</li>
  <li>Zahlen (auch mit Komma) und Daten werden als solche verglichen. Bei Mehrfachauswahl prüft „enthält“, ob die Antwort gewählt wurde.</li>
</ul>

<details id="d-wenn"><summary>Wenn/Sonst: alle Einstellungen und Sonderfälle</summary>
<table>
  <tr><th>Einstellung</th><th>Standard</th><th>Wirkung</th></tr>
  <tr><td>Bezeichnung — optional</td><td>leer</td><td>Nur Anzeige im Editor.</td></tr>
  <tr><td>Fall</td><td>ein Fall bei neuen Bausteinen</td><td>Jeder Fall hat Bedingungen und einen eigenen Weg. {ui("Fall hinzufügen")} und {ui("Fall entfernen")} ändern die Anzahl. Der erste zutreffende Fall läuft, alle weiteren werden nicht geprüft.</td></tr>
  <tr><td>Verknüpfung</td><td>Alle müssen zutreffen</td><td>{ui("Alle müssen zutreffen")} oder {ui("Eine genügt")}. Die Auswahl erscheint erst, wenn ein Fall mehr als eine Bedingung hat.</td></tr>
  <tr><td>Bedingung</td><td>Variable, Vergleich, Wert</td><td>Den Vergleich (zum Beispiel {ui("ist gleich")}) wählen Sie aus einer Liste. Mit {ui("Mit anderer Variable vergleichen")} steht rechts der Wert einer zweiten Variable. {ui("ist leer")} und {ui("ist ausgefüllt")} brauchen keinen Wert.</td></tr>
  <tr><td>Sonst</td><td>immer vorhanden</td><td>Läuft, wenn kein Fall zutrifft.</td></tr>
</table>
<p>So werden Werte verglichen:</p>
<ul>
  <li><b>ist gleich / ist ungleich:</b> Vergleich als Text, ohne Leerzeichen am Rand und ohne Beachtung der Groß-/Kleinschreibung. „5“ und „5,0“ sind also <b>nicht</b> gleich.</li>
  <li><b>Leere und fehlende Variablen:</b> Eine Variable, die (noch) nicht existiert, gilt als leer. {ui("ist gleich")} mit leerem Wert trifft dann zu. Bedingungen ohne gewählte Variable werden ignoriert. Hat ein Fall keine einzige Bedingung mit Variable, trifft er nie zu.</li>
  <li><b>Listen:</b> Eine Mehrfachauswahl ist nur dann {ui("gleich")}, wenn genau ein Eintrag gewählt ist. Mit {ui("enthält")} prüfen Sie, ob ein Eintrag gewählt wurde.</li>
  <li><b>enthält / enthält nicht:</b> Bei Text eine Teiltext-Suche ohne Beachtung der Groß-/Kleinschreibung. Bei einer Liste muss ein Eintrag genau übereinstimmen, bei einer Tabelle ein Wert in irgendeiner Spalte einer Zeile. Ist der gesuchte Wert leer, ist {ui("enthält")} bei Text und Tabelle falsch und {ui("enthält nicht")} wahr. Eine nicht vorhandene Variable enthält nichts.</li>
  <li><b>größer / kleiner (auch {ui("oder gleich")}):</b> Funktioniert nur mit Zahlen oder Daten. Sonst ist die Bedingung falsch, es gibt keine Fehlermeldung. Zahlen: Kommt ein Komma vor, sind Punkte Tausendertrenner; ohne Komma ist der Punkt ein Dezimalpunkt. Daten: <code>dd.MM.yyyy</code>, <code>yyyy-MM-dd</code> oder ISO mit Uhrzeit.</li>
  <li><b>ist leer / ist ausgefüllt:</b> Bei Text zählt, ob nach dem Entfernen von Leerzeichen etwas übrig bleibt. Eine Liste oder Tabelle ohne Einträge ist leer.</li>
</ul>
<p>Die Wege laufen nach dem Baustein automatisch wieder zusammen. Wege in Wegen sind bis zu drei Ebenen tief möglich. Ältere oder importierte Abläufe können tiefer sein.</p>
</details>

<h3 id="b-wiederholen">{ui("Wiederholen")}</h3>
<p>Die Bausteine im Weg {ui("Je Durchlauf")} laufen mehrmals. Der Kiosk zeigt dabei z.&nbsp;B. „2 von 5“.</p>
<ul>
  <li>{ui("Weitere hinzufügen?")}: Nach jedem Durchlauf erscheint eine Frage (z.&nbsp;B. „Weitere Person hinzufügen?“). Höchstens 1 bis 200 Durchläufe (Standard 20).</li>
  <li>{ui("Für jedes Element")}: Der Weg läuft für jeden Eintrag einer Liste oder Tabelle, z.&nbsp;B. aus einer Mehrfachauswahl. Eine Variable enthält den aktuellen Eintrag (Standard „Eintrag“).</li>
  <li>{ui("n-mal")}: feste Anzahl oder <code>{{var:Anzahl}}</code> (Standard 1).</li>
  <li>Eine Variable für die Nummer des Durchlaufs (Standard „Nr“).</li>
  <li>Optional ein Tabellenname: Jeder Durchlauf wird eine Zeile mit den Werten der Bausteine in der Schleife. Dokumente aus der Schleife werden je Name gesammelt: {ui("Zusammenführen")} nimmt alle, {ui("Senden")} schickt jedes einzeln (nummeriert).</li>
</ul>

<details id="d-wiederholen"><summary>Wiederholen: alle Einstellungen und Sonderfälle</summary>
<table>
  <tr><th>Einstellung</th><th>Standard</th><th>Wirkung</th></tr>
  <tr><td>Durchläufe</td><td>Weitere hinzufügen?</td><td>Drei Arten: <b>Weitere hinzufügen?</b>, <b>Für jedes Element</b>, <b>n-mal</b>.</td></tr>
  <tr><td>Höchstens … Durchläufe</td><td>20 (einstellbar 1 bis 200)</td><td>Obergrenze bei {ui("Weitere hinzufügen?")}.</td></tr>
  <tr><td>Frage nach jedem Durchlauf</td><td>{ui("Weitere hinzufügen?")} bei neuen Bausteinen</td><td>Nur bei {ui("Weitere hinzufügen?")}. Erscheint nach jedem Durchlauf mit {ui("Ja, weitere hinzufügen")} und {ui("Nein, weiter")} und zeigt {ui("Bisher erfasst: n")}. Bleibt das Feld leer, fragt der Kiosk {ui("Weitere hinzufügen?")}.</td></tr>
  <tr><td>Liste oder Tabelle</td><td>leer</td><td>Nur bei {ui("Für jedes Element")}: die Variable, deren Einträge oder Zeilen durchlaufen werden.</td></tr>
  <tr><td>Anzahl</td><td>1</td><td>Nur bei {ui("n-mal")}: eine Zahl oder zum Beispiel <code>{{var:Anzahl}}</code>.</td></tr>
  <tr><td>Variable für das aktuelle Element</td><td>Eintrag</td><td>Nur bei {ui("Für jedes Element")}. Der Vorgabename bleibt „Eintrag“, auch bei englischer Bedienung. Sie können ihn ändern.</td></tr>
  <tr><td>Variable für die Nummer des Durchlaufs</td><td>Nr</td><td>Wird zu Beginn jedes Durchlaufs neu gesetzt.</td></tr>
  <tr><td>Tabelle mit den Werten aller Durchläufe — optional</td><td>„Einträge“ bei neuen Bausteinen (englische Bedienung: „Entries“)</td><td>Name der Tabellenvariable. Leer lassen, wenn Sie keine Tabelle brauchen.</td></tr>
</table>
<p>Verhalten:</p>
<ul>
  <li><b>Der erste Durchlauf läuft immer</b> (bei {ui("Weitere hinzufügen?")}). Erst danach kommt die Frage. Ist die Obergrenze erreicht, endet die Schleife ohne Frage.</li>
  <li><b>n-mal:</b> Die Zahl kommt aus einem Wert oder einer Variable. Dezimalzahlen werden abgeschnitten (2,7 ergibt 2). Negative oder nicht numerische Werte ergeben 0 Durchläufe.</li>
  <li><b>Für jedes Element:</b> Bei einer Tabelle ist ein Element eine Zeile (ihre Werte, nach Spaltenname sortiert und durch Komma getrennt), bei einem Text werden die Teile am Komma getrennt. Bei 0 Durchläufen oder leerer Liste wird die Schleife übersprungen. Die Tabelle ist dann leer.</li>
  <li><b>Fortschritt:</b> Der Kiosk zeigt „2 von 5“ oder bei offener Länge „Eintrag 3“.</li>
  <li><b>Variablen im Schleifenrumpf</b> werden zu Beginn jedes Durchlaufs geleert (Ausnahmen: die Tabelle und das Ergebnis von {ui("Zähler erhöhen")}). Nach der Schleife bleiben die Werte des <b>letzten</b> Durchlaufs stehen.</li>
  <li><b>Tabelle:</b> Sie wird beim Eintritt neu angelegt. Jede Zeile enthält die Nummer, bei {ui("Für jedes Element")} das Element und alle Variablen des Rumpfs, die einen Wert haben.</li>
  <li><b>Dokumente aus dem Rumpf</b> werden je Durchlauf gesammelt und beim Senden nummeriert („Name 1“, „Name 2“ …). Gibt es nur ein Dokument, bleibt der Name ohne Nummer.</li>
</ul>
</details>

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

<details id="d-berechnen"><summary>Berechnen: alle Operationen und Sonderfälle</summary>
<p>Jeder Baustein hat eine <b>Ergebnis-Variable</b>. Ohne sie passiert nichts. Das Ergebnis ist immer Text. Nicht berechenbare Fälle (Division durch 0, kein gültiges Datum) ergeben ein <b>leeres</b> Ergebnis, keine Fehlermeldung.</p>
<table>
  <tr><th>Operation</th><th>Eingaben A / B</th><th>Ergebnis</th></tr>
  <tr><td>Addieren, Subtrahieren, Multiplizieren, Dividieren</td><td>zwei Zahlen</td><td>Zahl, auf die Nachkommastellen gerundet (ohne Nullen am Ende).</td></tr>
  <tr><td>Prozent von</td><td>A = Grundwert, B = Prozentsatz</td><td>Zahl (Grundwert × Prozentsatz ÷ 100).</td></tr>
  <tr><td>Runden</td><td>A</td><td>Zahl mit <b>genau</b> der eingestellten Stellenzahl.</td></tr>
  <tr><td>Zähler erhöhen</td><td>A = Name der Variable, B = Schrittweite (leer = 1)</td><td>Variable plus Schritt. Ist die Schrittweite keine Zahl, gilt 1. Fehlt die Variable, beginnt sie bei 0. Steht der Baustein in einer Schleife, läuft der Zähler über die Durchläufe hinweg weiter.</td></tr>
  <tr><td>Summe / Minimum / Maximum / Durchschnitt einer Spalte</td><td>Tabelle und Spalte</td><td>Nicht-Zahlen werden ignoriert. Summe ohne Zahlen = „0“, Minimum, Maximum und Durchschnitt ohne Zahlen = leer.</td></tr>
  <tr><td>Anzahl Zeilen</td><td>Tabelle</td><td>Zeilenanzahl.</td></tr>
  <tr><td>Datum plus Tage</td><td>Datum, Tage (auch negativ)</td><td>Das neue Datum, als TT.MM.JJJJ, wenn die Eingabe so geschrieben war, sonst als JJJJ-MM-TT. Dezimale Tage werden abgeschnitten.</td></tr>
  <tr><td>Tage zwischen zwei Daten</td><td>A, B</td><td>B minus A, kann negativ sein.</td></tr>
  <tr><td>Arbeitstage zwischen zwei Daten</td><td>A, B</td><td>Montag bis Freitag, Startdatum nicht mitgezählt, Enddatum mitgezählt, <b>ohne</b> Feiertage.</td></tr>
  <tr><td>Alter in Jahren</td><td>Geburtsdatum, Stichtag</td><td>Volle Jahre, nie negativ. Leerer oder ungültiger Stichtag = heute.</td></tr>
  <tr><td>Text zusammensetzen</td><td>Text A mit Platzhaltern</td><td>Der aufgelöste Text.</td></tr>
  <tr><td>Zuordnung (Wertetabelle)</td><td>Wert</td><td>Erste passende Zeile, ohne Groß-/Kleinschreibung. Kein Treffer: Wert aus {ui("Ohne Treffer")}. Der Zuordnungswert wird nicht als Platzhalter aufgelöst.</td></tr>
</table>
<p>Einstellungen: <b>Nachkommastellen</b> 0 bis 6, Standard 2. Das Feld erscheint nur bei Zahlen- und Tabellen-Berechnungen. Enthält A oder B ein Komma (bei Tabellen: ein Wert der Spalte), schreibt das Ergebnis auch mit Komma. Datumsformate: <code>dd.MM.yyyy</code>, <code>yyyy-MM-dd</code>, <code>d.M.yyyy</code>, ISO und <code>yyyy-MM-dd HH:mm</code>. Eine Liste dient als Spalte, ein einzelner Text als eine Zeile.</p>
</details>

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

<details id="d-nachschlagen"><summary>Nachschlagen: Sonderfälle</summary>
<p>Alle Einstellungen stehen unter <a href="datenlisten.html">Datenlisten</a>. Zusätzlich gilt:</p>
<ul>
  <li>Der <b>Suchwert</b> unterstützt Platzhalter. Ein leerer Suchwert findet nichts. Eine Zeile passt, wenn die Spalte genau den Suchwert enthält, ohne Beachtung der Groß-/Kleinschreibung und ohne Leerzeichen am Rand. Teiltreffer gibt es nicht.</li>
  <li>Eine nicht vorhandene Liste zählt als {ui("Nicht gefunden")}.</li>
  <li><b>Erste passende Zeile:</b> Für jede Spalte entsteht eine Variable <code>Präfix.Spalte</code>. Ohne eigenen Namen ist der Präfix der Name der Liste. Bei {ui("Nicht gefunden")} werden diese Variablen gelöscht.</li>
  <li><b>Alle passenden Zeilen (Tabelle):</b> Das Ergebnis ist eine Tabellenvariable mit dem gewählten Namen (ohne Namen: dem der Liste).</li>
  <li><b>SharePoint-Liste (online):</b> Der Server filtert nach Spalte und Wert. Es kommt 1 Zeile (Einzelmodus) oder höchstens 500 Zeilen (Tabellenmodus). Ist die Liste nicht erreichbar, erscheint {ui("Liste nicht erreichbar")} mit {ui("Erneut versuchen")} und {ui("Ohne Liste weiter")}. {ui("Ohne Liste weiter")} wirkt wie {ui("Nicht gefunden")}.</li>
  <li><b>Online-Listen:</b> Ein bereits geladenes Ergebnis wird bei <b>demselben</b> Suchwert wiederverwendet. Nach einem Neustart wird frisch geladen.</li>
</ul>
</details>

<h3 id="b-zurueck">{ui("Zurück zu")}</h3>
<p>Springt zu einem früheren Bildschirm des Ablaufs, z.&nbsp;B. um erneut zu scannen oder ein Quiz zu wiederholen. Sie wählen das Ziel unter den
früheren Bildschirmen. {ui("Höchstens n×")} begrenzt die Versuche (1 bis 20, Standard 3). Mit 0 gilt {ui("Beliebig oft")}.
Sind die Versuche aufgebraucht, läuft der Weg {ui("Wenn keine Versuche mehr übrig sind")}, z.&nbsp;B. mit einem Hinweis und einem Abbruch.</p>

<details id="d-zurueck"><summary>Zurück zu: Versuche, Variablen und Ausweichweg</summary>
<table>
  <tr><th>Einstellung</th><th>Standard</th><th>Wirkung</th></tr>
  <tr><td>Ziel</td><td>keins (Pflicht)</td><td>Ein Bildschirm-Baustein <b>vor</b> dem Rücksprung.</td></tr>
  <tr><td>Beliebig oft / Höchstens n×</td><td>Höchstens 3×</td><td>Einstellbar von 0 bis 20. Der Zähler gilt je Baustein. 0 bzw. {ui("Beliebig oft")} heißt unbegrenzt.</td></tr>
  <tr><td>Wenn keine Versuche mehr übrig sind</td><td>weiter hinter dem Baustein</td><td>Ausweichweg, wenn die Versuche verbraucht sind oder das Ziel fehlt.</td></tr>
</table>
<ul>
  <li>Variablen bleiben beim Rücksprung erhalten und sind auf dem Ziel-Bildschirm <b>vorbelegt</b>.</li>
  <li>Wird ein Dokument erneut aufgenommen, ersetzt es das gleichnamige alte Dokument.</li>
  <li>Erreicht der Vorgang {ui("Senden")} ein zweites Mal, entsteht eine weitere Sendung. Planen Sie {ui("Zurück zu")} daher <b>vor</b> {ui("Senden")}.</li>
  <li>Der Versuchszähler gehört zum {ui("Zurück")}-Verlauf: Geht eine Person im Kiosk mit {ui("Zurück")} über den Baustein hinaus, wird der Zähler mit zurückgesetzt.</li>
  <li>Liegt zwischen Ziel und {ui("Zurück zu")} kein Bildschirm und gibt es unbegrenzt viele Versuche, bricht die App nach 10 000 Schritten ab und zeigt die Meldung {ui("Der Ablauf kommt nicht weiter (Endlosschleife). Bitte wenden Sie sich an das Personal.")}</li>
</ul>
</details>

<h3 id="b-haltepunkt">{ui("Haltepunkt")}</h3>
<p>Speichert den Vorgang. Eine andere Person setzt ihn später fort. Mehr dazu unter <a href="#pausieren">Pausieren und fortsetzen</a>.</p>
<ul>
  <li>{ui("Titel in „Offene Vorgänge“")}, z.&nbsp;B. „Wartet auf Freigabe“, und ein Text auf dem Bildschirm.</li>
  <li>{ui("Bisherige Sendungen jetzt als Zwischenstand senden")}: Ein späteres Senden an dasselbe Ziel ersetzt den Zwischenstand (Einstellung „Überschreiben“).</li>
  <li>{ui("Fortsetzen nur mit Admin-PIN")}.</li>
  <li>{ui("Auch auf anderen iPads fortsetzbar")}: siehe <a href="#pausieren">Pausieren und fortsetzen</a>.</li>
</ul>

<details id="d-haltepunkt"><summary>Haltepunkt: Einstellungen, Zwischenstand und Fortsetzen</summary>
<table>
  <tr><th>Einstellung</th><th>Standard</th><th>Wirkung</th></tr>
  <tr><td>Titel in {ui("Offene Vorgänge")}</td><td>{ui("Wartet auf Fortsetzung")} bei neuen Bausteinen</td><td>Unterstützt Variablen. Der offene Vorgang erscheint auf dem Startbildschirm unter {ui("Dokument fortsetzen")}. Die Kachel heißt {ui("Wert der ersten gesetzten Variable – Titel")}.</td></tr>
  <tr><td>Text auf dem Bildschirm</td><td>leer</td><td>Erscheint auf dem Bildschirm {ui("Gespeichert")}.</td></tr>
  <tr><td>Bisherige Sendungen jetzt als Zwischenstand senden</td><td>aus</td><td>Siehe unten.</td></tr>
  <tr><td>Fortsetzen nur mit Admin-PIN</td><td>aus</td><td>Beim Öffnen des Vorgangs fragt der Kiosk nach der PIN. {ui("Abbrechen")} führt zum Start.</td></tr>
  <tr><td>Auch auf anderen iPads fortsetzbar</td><td>aus</td><td>Nur mit Max-Stufe. Das Gerät braucht außerdem eine Synchronisations-Quelle und den Flotten-Schlüssel. Der Vorgang wird verschlüsselt im Sync-Ordner abgelegt. Der Abgleich läuft etwa im Minutentakt.</td></tr>
</table>
<p>Verhalten:</p>
<ul>
  <li>Nach dem Haltepunkt gibt es <b>kein {ui("Zurück")}</b> mehr über ihn hinweg.</li>
  <li><b>Mit Zwischenstand</b> gehen die bisher gesammelten Sendungen sofort in die Warteschlange und werden am Ende nicht erneut gesendet. <b>Ohne</b> den Schalter bleiben sie im Vorgang und gehen erst bei {ui("Ende")} hinaus. Schlägt das Einreihen fehl, erscheint {ui("Der Zwischenstand konnte nicht gesendet werden: …")} mit der Fehlerursache, der Vorgang wird trotzdem gespeichert. Noch nicht eingereihte Sendungen bleiben im Vorgang und gehen bei {ui("Ende")} hinaus.</li>
  <li><b>Ablauf:</b> Der Bildschirm {ui("Gespeichert")} zeigt den Status der Weitergabe an andere iPads und kehrt nach 8 Sekunden zum Start zurück. Ein Tipp bringt Sie sofort zurück.</li>
  <li><b>Fortsetzen auf einem anderen iPad:</b> Wer den Vorgang öffnet, übernimmt ihn. Bei Gleichzeitigkeit erscheint die Meldung {ui("Dieser Vorgang wird bereits auf")} mit dem Gerätenamen und {ui("fortgesetzt")}. Verlassen Sie den Vorgang, ohne einen neuen Haltepunkt zu erreichen, wird er wieder freigegeben. {ui("Ende")} schließt ihn für alle Geräte. Eine Echtzeit-Sperre gibt es nicht.</li>
  <li>Ein gespeicherter Vorgang <b>läuft nie ab</b>. Läufe deaktivierter Abläufe sind ausgeblendet, Läufe gelöschter Abläufe werden entfernt.</li>
  <li>{ui("Lauf löschen")} auf dem Startbildschirm verwirft auch noch nicht zugestellte Zwischenstand-Sendungen dieses Vorgangs. Eine Zustellung, die gerade läuft, bleibt davon unberührt.</li>
  <li>Solange offene Vorgänge dieses Ablaufs vorhanden sind, öffnet der Kiosk den Ablauf nicht automatisch, sondern zeigt den Startbildschirm. Das gilt auch ohne offenen Vorgang, wenn der Haltepunkt auf anderen iPads fortsetzbar ist und Max aktiv ist.</li>
</ul>
</details>

<h3 id="b-ende">{ui("Ende")}</h3>
<p>Beendet den Ablauf an dieser Stelle.</p>
<ul>
  <li>{ui("Abbrechen (nichts senden)")}: verwirft alle gesammelten Sendungen. Ohne diese Option schließt der Ablauf ab.</li>
  <li>{ui("Text auf dem Abschluss-Bildschirm")}.</li>
  <li>„Zurück zum Start nach n s“: 5 bis 120 Sekunden in Schritten von 5 (Standard 5 s).</li>
</ul>
<p>Endet der Ablauf ohne diesen Baustein, gilt er am Ende der Liste als abgeschlossen. Gesendet wird bei „Ende“.</p>

<details id="d-ende"><summary>Ende: Abbrechen, Meldung und Zeit</summary>
<table>
  <tr><th>Einstellung</th><th>Standard</th><th>Wirkung</th></tr>
  <tr><td>Text auf dem Abschluss-Bildschirm</td><td>leer</td><td>Unterstützt <code>{{var:…}}</code>.</td></tr>
  <tr><td>Abbrechen (nichts senden)</td><td>aus</td><td>Verwirft die gesammelten Sendungen. Der Bildschirm zeigt {ui("Vorgang beendet")} statt {ui("Vielen Dank!")}.</td></tr>
  <tr><td>Zurück zum Start nach … s</td><td>5 s (0 bis 120 in 5er-Schritten)</td><td>0 wirkt wie 5 Sekunden.</td></tr>
</table>
<ul>
  <li>{ui("Abbrechen")} nimmt Sendungen <b>nicht</b> zurück, die {ui("Sofort senden")} schon eingereiht hat.</li>
  <li>Ein {ui("Ende")} in einem Weg beendet den <b>gesamten</b> Vorgang. Folgende Bausteine in derselben Liste markiert der Editor mit {ui("Baustein wird nie erreicht")}.</li>
  <li>Ohne {ui("Ende")} gilt der Vorgang am Listenende als abgeschlossen.</li>
  <li>Beim Abschluss werden die Sendungen lokal eingereiht, das funktioniert auch offline. Auf dem Abschluss-Bildschirm steht dann {ui("Ihre Dokumente werden übermittelt.")} (online) bzw. {ui("Ihre Dokumente wurden gespeichert und werden übertragen, sobald der Server wieder erreichbar ist.")} (offline), sofern etwas gesendet wurde. Schlägt das Einreihen fehl, erscheint {ui("Übermittlung fehlgeschlagen: …")} mit der Fehlerursache und {ui("Erneut versuchen")}. Danach wird der Vorgangs-Ordner gelöscht.</li>
</ul>
</details>

<h3 id="b-zusammenfuehren">{ui("Zusammenführen")}</h3>
<p>Fügt mehrere Dokumente zu einem PDF zusammen. Sie wählen die Dokumente mit {ui("Dokument hinzufügen")} und bringen sie in die gewünschte
Reihenfolge. {ui("Name des Ergebnisses")} ist der Name des neuen Dokuments (Vorgabe „Gesamtdokument“), das dann z.&nbsp;B. {ui("Senden")} verwendet.
Ein Dokument, das im Vorgang nicht entstanden ist (etwa weil ein anderer Weg lief), wird übersprungen.</p>

<details id="d-zusammenfuehren"><summary>Zusammenführen: Sonderfälle</summary>
<ul>
  <li>Bei einem neuen Baustein ist der Name des Ergebnisses {ui("Gesamtdokument")} vorgegeben.</li>
  <li>Fehlende Quellen werden übersprungen. Quellen aus einer Schleife kommen vollständig und in Reihenfolge hinein.</li>
  <li>Ohne Ergebnisname oder ohne Teile passiert nichts.</li>
  <li>Ein vorhandenes Dokument mit gleichem Namen wird ersetzt.</li>
</ul>
</details>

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

<details id="d-trennen"><summary>Seiten trennen: Seitenangaben und Sonderfälle</summary>
<p>Jeder Teil hat eine <b>Seitenangabe</b> (Feld {ui("Seiten")}) und einen <b>Namen</b> (Feld {ui("Name des Teils")}). Beim Anlegen sind zwei Teile vorbelegt: {ui("Seite 1")} mit Seite <code>1</code> und {ui("Restliche Seiten")} mit <code>2-</code>. Ein neuer Teil beginnt mit Seite <code>1</code> und ohne Namen.</p>
<ul>
  <li>Teile ohne Namen werden übersprungen. Trifft eine Angabe keine Seite, entsteht <b>kein</b> Dokument, ohne Fehlermeldung.</li>
  <li>Aus einer Schleifenliste wird nur das <b>erste</b> Dokument getrennt.</li>
  <li>Die Reihenfolge der Angabe bleibt erhalten („3,1“ ergibt erst Seite 3, dann 1). Doppelte Seiten entfallen, Seiten außerhalb des Dokuments werden ignoriert, „5-2“ wird übersprungen.</li>
  <li>Weitere Schreibweisen: <code>2-</code> oder „ab 2“ (bis zum Ende), <code>-1</code> oder „letzte“, <code>-2</code> oder „vorletzte“, „alle“, „bis 3“. Variablen sind in der Angabe erlaubt.</li>
</ul>
</details>

<h3 id="b-bericht">{ui("Bericht erzeugen")}</h3>
<p>Erzeugt ein PDF aus erfassten Werten, Tabellen und Bildern, z.&nbsp;B. eine Teilnehmerliste, eine Quittung, eine Mängelliste oder einen Besucherausweis.</p>
<ul>
  <li>{ui("Überschrift — mit {var:…}")}, {ui("Einleitung — optional")}, {ui("Fußzeile — optional")} und {ui("Dokumentname")} (Vorgabe „Bericht“).</li>
  <li>{ui("Werte")}: Wählen Sie, welche Variablen erscheinen. Nichts gewählt = alle erfassten Werte in der Reihenfolge des Ablaufs.</li>
  <li>{ui("Tabellen")}: Wählen Sie Tabellen, z.&nbsp;B. aus {ui("Wiederholen")}, {ui("Prüfliste / Quiz")}, {ui("Positionen")} oder {ui("Nachschlagen")} (alle passenden Zeilen).</li>
  <li>{ui("Bilder")}: Wählen Sie Dokumente, deren Fotos oder Unterschriften als Bilder in den Bericht kommen. Bei Dokumenten aus einer Schleife kommen alle Einträge.</li>
</ul>

<details id="d-bericht"><summary>Bericht erzeugen: Aufbau und Sonderfälle</summary>
<p>Der Bericht ist ein A4-Hochformat-PDF in dieser Reihenfolge. Bei einem neuen Baustein sind Überschrift und Dokumentname {ui("Bericht")} vorgegeben. Ist der Dokumentname leer, heißt das Dokument {ui("Bericht")} (englische Bedienung: {ui("Report")}).</p>
<ol>
  <li>Überschrift (fett), Datum und Uhrzeit (in der Sprache des Vorgangs, sonst der App-Sprache)</li>
  <li>Einleitung (optional)</li>
  <li><b>Werte</b> als zweispaltige Liste (Beschriftung, Wert)</li>
  <li><b>Tabellen</b> als Raster (Titel = Beschriftung, Spalten alphabetisch nach Schlüssel)</li>
  <li><b>Bilder</b>, zwei je Zeile, höchstens 200 pt hoch, Beschriftung = Dokumentname (bei Schleifen {ui("Name n")})</li>
  <li>Fußzeile (optional)</li>
</ol>
<ul>
  <li>Überschrift, Einleitung und Fußzeile sind übersetzbar und unterstützen <code>{{var:…}}</code>.</li>
  <li><b>Ohne eigene Auswahl</b> erscheinen alle erfassten Werte in Ablauf-Reihenfolge, auch Felder aus PDF-Formularen, aber keine Tabellen. Tabellen und Bilder wählen Sie immer einzeln. Beschriftungen kommen aus der Feldbezeichnung oder dem Auswahl-Titel, sonst ist es der Variablenname.</li>
  <li>Leere Werte erscheinen nicht. Tabellen ohne Zeilen werden ausgelassen.</li>
  <li>Der eigene Dokumentname steht in der Bildauswahl nicht zur Verfügung.</li>
</ul>
</details>

<h3 id="b-vorlage-befuellen">{ui("Vorlage befüllen")}</h3>
<p>Füllt ein ausfüllbares PDF im Hintergrund, ohne eigenen Bildschirm, aus den erfassten Werten. Das Ergebnis ist ein flaches PDF, z.&nbsp;B. eine Archivfassung neben der Gast-Fassung. Sie wählen beim Einfügen die PDF-Datei. Dann legen Sie den Dokumentnamen fest.</p>
<ul>
  <li>Felder: Heißen Variable und PDF-Feld gleich, füllt die App das Feld automatisch. Andere Felder ordnen Sie mit <code>{{var:Name}}</code> zu. Ankreuzfelder nehmen „Ja“ oder „Nein“.</li>
  <li>Unterschriften aus einem {ui("Unterschrift")}-Baustein können als Bild in ein Feld.</li>
  <li>Tabellenzeilen (z.&nbsp;B. aus {ui("Wiederholen")} oder {ui("Positionen")}) füllen nummerierte Felder: Spalte „Menge“, Zeile 2 → Feld <code>Menge_2</code> oder <code>Menge2</code>.</li>
  <li>{ui("Vorlage je Wert")}: Mit {ui("Vorlage wählen nach")} wählen Sie je {ui("Sprache des Vorgangs")} oder je Wert einer Variable ein anderes PDF. Passt kein Wert, gilt die Hauptvorlage.</li>
</ul>

<details id="d-vorlage"><summary>Vorlage befüllen: Quellen, Varianten, Sonderfälle</summary>
<ul>
  <li><b>Dokumentname:</b> Beim Wählen des PDFs wird sein Dateiname ohne {ui(".pdf")} eingetragen. Sie können ihn ändern. Bleibt das Feld leer, heißt das Dokument {ui("Vorlage")}.</li>
  <li>Ohne lesbare Vorlage entsteht kein Dokument. {ui("Senden")} überspringt es.</li>
  <li><b>Vorlage je Wert:</b> Der Wert (eine Variable oder die Sprache des Vorgangs) wird ohne Leerzeichen am Rand und ohne Groß-/Kleinschreibung verglichen. Nur Varianten mit hinterlegtem PDF zählen, sonst gilt die Hauptvorlage.</li>
  <li><b>Reihenfolge der Quellen</b> (spätere überschreiben frühere): Tabellenzeilen, gleichnamige Variable (exakter Feldname), eigene Zuordnung (ein leeres Ergebnis leert das Feld). Für Textfelder, die danach noch leer sind, setzt die App Vorbelegungen, die beim Wählen des PDFs aus der Vorlage übernommen wurden (zum Beispiel „heute“ bei Datumsfeldern). Details: <a href="variablen.html">Variablen</a>.</li>
  <li>Das Ergebnis ist ein <b>flaches</b> PDF, die Felder sind nicht mehr bearbeitbar.</li>
  <li><b>Unterschrift:</b> Wird nur eingesetzt, wenn das Feld existiert und eine gespeicherte Unterschrift vorliegt.</li>
  <li><b>Tabellenzeilen:</b> Wählen Sie unter {ui("Tabellenzeilen")} eine Tabelle. Nummerierte Felder heißen <code>Spalte_n</code>, <code>Spalte</code> direkt gefolgt von n (zum Beispiel <code>Menge2</code>) oder <code>Spalte n</code> (n = Zeilennummer, ab 1), zum Beispiel <code>Menge_2</code>.</li>
</ul>
</details>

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

<details id="d-senden"><summary>Senden: Einstellungen und Sonderfälle</summary>
<table>
  <tr><th>Einstellung</th><th>Standard</th><th>Wirkung</th></tr>
  <tr><td>Dokumente</td><td>keins gewählt</td><td>Auswahl der zu sendenden Dokumente. Ohne Dokument gehen nur die Werte hinaus (siehe unten). Legt die App den Baustein selbst an, ist das zuletzt entstandene Dokument vorgewählt.</td></tr>
  <tr><td>Zustellziele</td><td>keins bei neuem Baustein</td><td>Die Ziele legen Sie in diesem Baustein an. Ohne Ziel lässt sich der Ablauf nicht aktivieren (außer es gibt einen anderen Zustellweg). Alle Ziele eines Bausteins gelten für alle seine Dokumente.</td></tr>
  <tr><td>Als Einzelbilder (JPEG je Seite)</td><td>aus</td><td>Erscheint erst, wenn ein Dokument gewählt ist. Jede Seite wird ein JPEG (Qualität 0,85, höchstens 2000 Pixel), die Dateien werden nummeriert.</td></tr>
  <tr><td>Tabellen als CSV</td><td>aus</td><td>Jede angehakte Tabellenvariable wird eine CSV-Datei an alle Ziele. <code>{{stepName}}</code> steht dann für den Tabellennamen, die Endung wird auf {ui(".csv")} korrigiert. Excel-Format mit Semikolon und UTF-8-BOM. Nicht vorhandene oder keine Tabellen werden übersprungen.</td></tr>
  <tr><td>Zusätzliche Empfänger als Blindkopie (BCC) — optional</td><td>leer</td><td>Unterstützt Platzhalter wie <code>{{var:E-Mail}}</code>. Trennzeichen sind Komma, Semikolon oder Leerraum. Nur Einträge mit {ui("@")} und {ui(".")} zählen. Wirkt nur bei SMTP und Graph-Mail.</td></tr>
  <tr><td>SharePoint-Listenzeile schreiben</td><td>aus</td><td>Setzt einen Listen-Export mit Spaltenzuordnung im Workflow voraus. Je Zeile ein eigener Auftrag {ui("Listeneintrag")}.</td></tr>
  <tr><td>Je Zeile der Tabelle</td><td>{ui("— (eine Zeile)")}</td><td>Mit Tabelle: eine Listenzeile je Tabellenzeile, Tabellenwerte überlagern gleichnamige Variablen, leere Zeilen entfallen. Ist die gewählte Variable keine Tabelle, entsteht keine Listenzeile.</td></tr>
  <tr><td>Vorhandene Zeile aktualisieren</td><td>{ui("— (immer neue Zeile)")}</td><td>Erscheint, sobald Liste und Spalten festgelegt sind. Mit Schlüsselspalte wird die Zeile mit gleichem Wert aktualisiert statt angehängt.</td></tr>
  <tr><td>Sofort senden</td><td>aus</td><td>Siehe Abschnitt {ui("Senden, offline und Warteschlange")}.</td></tr>
</table>
<p>Verhalten:</p>
<ul>
  <li><b>Jedes Erreichen</b> des Bausteins legt eine eigene Sendung an. Fehlt ein gewähltes Dokument, entsteht für dieses keine Lieferung. Gibt es weder Lieferungen noch Listenzeilen, entsteht nichts.</li>
  <li><b>Ohne Dokument:</b> Webhook-Ziele senden ein Ereignis (<code>flow.send</code> mit Workflow, Vorgangs-ID, Zeitstempel und Werten), E-Mail-Ziele eine Mail ohne Anhang. Andere Ziele bleiben ohne Dokument wirkungslos.</li>
  <li>Gibt es unter einem Dokumentnamen mehrere Dokumente (zum Beispiel aus einer Schleife), werden sie nummeriert („Name 1“, „Name 2“). Ist eine Variable im Pfad oder im Dateinamen leer, hängt die App einen eindeutigen Zusatz an den Dateinamen. {ui(".pdf")} wird ergänzt. Ein leerer Dateiname nimmt den Workflow-Namen. Mehr dazu: <a href="verbindungen.html">Verbindungen</a>.</li>
  <li>Mit {ui("Überschreiben")} werden die Namen beim Erreichen des Bausteins festgehalten, je Verbindung, Dokument, Pfad- und Dateinamen-Vorlage, Endung und Schleifendurchlauf. Ein späteres Senden desselben Dokuments an dieselbe Verbindung nimmt dann denselben Pfad und Dateinamen. So ersetzt der Abschluss einen Zwischenstand.</li>
  <li>Ein neuer Auftrag ersetzt ältere Aufträge desselben Vorgangs, die <b>noch nicht zugestellt</b> sind, wenn alle ihre offenen Teile an dieselbe Verbindung mit demselben Pfad und Dateinamen gehen. Ein bereits laufender Auftrag wird nicht abgebrochen. Sendungen ohne Dokument (Werte, Mail ohne Anhang) und Listenzeilen ersetzen nichts.</li>
</ul>
</details>

<h2 id="beispiele-bildschirme">Bildschirme in Beispielen</h2>
<p>Die fertigen Vorlagen ({ui("Ablauf aus Vorlage …")}) zeigen, wie sich die Bildschirme kombinieren lassen. Die Tabellen nennen die Bausteine in der Reihenfolge des Kiosks.</p>

<h3>Besucheranmeldung (mehrsprachig)</h3>
<table>
  <tr><th>Schritt</th><th>Baustein</th><th>Einstellungen</th><th>Ergebnis</th></tr>
  <tr><td>1</td><td>{ui("Auswahl")}</td><td>Sprachwahl mit „Deutsch“, „English“, „Türkçe“ und Flaggen, {ui("Als Sprache des Vorgangs verwenden")} an, Sprachcodes <code>de</code>, <code>en</code>, <code>tr</code></td><td>Variable <code>Sprache</code>, alle folgenden Texte in der gewählten Sprache</td></tr>
  <tr><td>2</td><td>{ui("Eingabe")}</td><td>Name (Pflicht), Firma (optional), Gastgeber (Pflicht)</td><td>Variablen <code>Name</code>, <code>Firma</code>, <code>Gastgeber</code></td></tr>
  <tr><td>3</td><td>{ui("Info")}</td><td>Darstellung {ui("Warnung")}, {ui("Bestätigung verlangen")} an</td><td>Der Besucher bestätigt die Sicherheitshinweise</td></tr>
  <tr><td>4</td><td>{ui("Unterschrift")}</td><td>Rolle „Besucher“, Variable <code>Unterschrieben</code></td><td>Signaturseite „Unterschrift“</td></tr>
</table>
<p>Danach erzeugen {ui("Bericht erzeugen")} den Besucherausweis und {ui("Zusammenführen")} ein PDF, das {ui("Senden")} verschickt. Das {ui("Ende")} zeigt ein Willkommen und geht nach 10 Sekunden zum Start.</p>

<h3>Wareneingang mit Prüfung</h3>
<table>
  <tr><th>Schritt</th><th>Baustein</th><th>Einstellungen</th><th>Ergebnis</th></tr>
  <tr><td>1</td><td>{ui("Dokument scannen")}</td><td>Dokumentname „Lieferschein“, höchstens 3 Scan-Versuche, Variable <code>NichtErkannt</code></td><td>PDF „Lieferschein“; nach 3 Abweisungen weiter ohne Dokument und <code>NichtErkannt</code> = „Ja“</td></tr>
  <tr><td>2</td><td>{ui("Prüfliste / Quiz")}</td><td>„Verpackung unbeschädigt“, „Menge stimmt“, „Etiketten lesbar“; Kommentar und Foto bei „Nein“; Dokumentname „Mängelfotos“</td><td>Variable <code>Mängel</code>, PDF „Mängelfotos“</td></tr>
  <tr><td>3</td><td>{ui("Unterschrift")}</td><td>Erklärung „Ware angenommen.“, Rolle „Fahrer“</td><td>Signaturseite</td></tr>
</table>
<p>{ui("Zusammenführen")} fügt Lieferschein, Mängelfotos und Unterschrift zu einem PDF „Wareneingang“ zusammen, {ui("Senden")} stellt es zu.</p>

<h3>Unterweisung mit Quiz</h3>
<table>
  <tr><th>Schritt</th><th>Baustein</th><th>Einstellungen</th><th>Ergebnis</th></tr>
  <tr><td>1</td><td>{ui("Eingabe")}</td><td>Feld „Name“</td><td>Variable <code>Name</code></td></tr>
  <tr><td>2</td><td>{ui("Info")}</td><td>Darstellung {ui("Hinweis")}, {ui("Bestätigung verlangen")} an</td><td>Der Besucher bestätigt die Unterweisung</td></tr>
  <tr><td>3</td><td>{ui("Prüfliste / Quiz")}</td><td>Quiz mit 3 Fragen, „Entfällt“ aus, Bestehensgrenze 3</td><td>Variablen <code>Punkte</code>, <code>Bestanden</code></td></tr>
  <tr><td>4</td><td>{ui("Unterschrift")}</td><td>Erklärung „Ich habe an der Unterweisung teilgenommen.“, Rolle „Teilnehmer“</td><td>Signaturseite</td></tr>
</table>
<p>Zwischen Quiz und Unterschrift prüft {ui("Wenn/Sonst")} die Variable <code>Bestanden</code>. Bei „Nein“ zeigt eine {ui("Info")} „Leider nicht bestanden“, {ui("Zurück zu")} springt höchstens zweimal zur Unterweisung zurück, danach beendet ein {ui("Ende")} den Vorgang mit Abbruch.</p>

<h3>Schadens- und Unfallmeldung</h3>
<table>
  <tr><th>Schritt</th><th>Baustein</th><th>Einstellungen</th><th>Ergebnis</th></tr>
  <tr><td>1</td><td>{ui("Auswahl")}</td><td>„Sachschaden“, „Personenschaden“, „Beinaheunfall“ mit Symbolen, eigener Weg je Antwort; auf dem Weg „Personenschaden“ eine {ui("Info")} mit Darstellung {ui("Notfall")} und Bestätigung</td><td>Variable <code>Art</code></td></tr>
  <tr><td>2</td><td>{ui("Eingabe")}</td><td>Ort (Pflicht), Beschreibung (Pflicht), Ihr Name (optional)</td><td>Variablen <code>Ort</code>, <code>Beschreibung</code>, <code>Name</code></td></tr>
  <tr><td>3</td><td>{ui("Fotos")}</td><td>Dokumentname „Fotos“, 1 bis 10 Fotos</td><td>PDF „Fotos“</td></tr>
</table>
<p>{ui("Bericht erzeugen")} setzt Werte und Fotos zu einer Meldung zusammen; {ui("Senden")} stellt sie zu.</p>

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

<h2 id="reihenfolge">Reihenfolge und Wege prüfen</h2>
<p>Beim Bearbeiten prüft der Editor die Reihenfolge und zeigt <b>Hinweise</b> an den Bausteinen. Sie warnen, sperren aber nicht (nur wenn jeder {ui("Senden")} mit Ziel zu früh steht, lässt sich der Ablauf nicht aktivieren, siehe unten):</p>
<ul>
  <li>{ui("Zurück zu")} springt zu einem Baustein, der nicht mehr davor steht.</li>
  <li>Ein Dokument oder eine Unterschrift entsteht erst weiter unten, als sie benutzt wird.</li>
  <li>Eine Variable wird benutzt, bevor sie definiert ist.</li>
  <li>Auf einem Weg wird nichts gesendet.</li>
  <li>{ui("Baustein wird nie erreicht: Davor beendet ‚Ende‘ den Ablauf.")}</li>
</ul>
<p>Aktivieren lässt sich ein Ablauf nicht, wenn: er keine Bausteine hat, kein {ui("Senden")}-Baustein existiert, kein {ui("Senden")}-Baustein ein Zustellziel hat, jeder {ui("Senden")} mit Ziel so früh liegt, dass er nichts senden kann, ein E-Mail-Ziel keinen oder einen ungültigen Empfänger hat oder ein Mail-Ersatzziel keinen Standardempfänger hat. Ein anderer Zustellweg (lokale Kopie, Ziele an Schritten, Listen-Export mit Spaltenzuordnung) hebt die Prüfungen zu {ui("Senden")} auf, nicht die zu E-Mail-Zielen.</p>
<p>Variablen gelten <b>pro Vorgang</b> und sind für alle Wege sichtbar (kein Gültigkeitsbereich). Groß-/Kleinschreibung zählt. Ein Wert ist Text, Liste oder Tabelle. Details: <a href="variablen.html">Variablen</a>.</p>

<h2 id="kiosk-verhalten">Zurück, Abbrechen und Inaktivität im Kiosk</h2>
<ul>
  <li><b>Zurück</b> geht Schritt für Schritt: Variablen, Sprache, Dokumente, gesammelte Sendungen, Zähler und Schleifenstand werden auf den früheren Stand zurückgesetzt.</li>
  <li><b>Ohne Verlauf (erster Bildschirm):</b> Wurde schon etwas erfasst, fragt der Kiosk {ui("Eingaben verwerfen?")} (Verwerfen oder Abbrechen). Wurde nichts erfasst, wird sofort verworfen. Ein fortgesetzter offener Vorgang bleibt dagegen gespeichert, ohne Rückfrage.</li>
  <li>Ist der Ablauf automatisch geöffnet (einziger aktiver Workflow) und gibt es keinen Schritt zurück, ist {ui("Zurück")} ausgeblendet.</li>
  <li><b>Inaktivität:</b> Es gilt die globale Einstellung (Standard 3 Minuten, wählbar 1 bis 30, oder {ui("Kein Timeout (nie zurücksetzen)")}). Wenn die Zeit abgelaufen ist, fragt der Kiosk {ui("Sind Sie noch da?")} mit {ui("Weiter ausfüllen")} und setzt nach 20 Sekunden zurück.</li>
  <li><b>Nach dem Timeout:</b> Ein frischer, noch nicht gehaltener Vorgang wird <b>nicht</b> wieder aufgenommen und nach 24 Stunden aufgeräumt. Ein Vorgang nach einem Haltepunkt bleibt erhalten und öffnet auf dem zuletzt erreichten Bildschirm. Eine noch nicht bestätigte Eingabe dieses Bildschirms geht verloren.</li>
  <li>Je Ablauf lässt sich in den Workflow-Einstellungen unter {ui("Kiosk-Verhalten")} ein eigener {ui("Inaktivitäts-Timeout")} von 1 bis 60 Minuten einstellen. Bei 0 gilt die globale Einstellung. {ui("Kein Timeout")} lässt sich nur global wählen.</li>
</ul>

<h2 id="senden-offline">Senden, offline und Warteschlange</h2>
<ul>
  <li>Alle Sendungen werden zuerst <b>lokal</b> in die Warteschlange gestellt. Das funktioniert auch ohne Netz. Die Abschlussseite sagt je nach Online-Status {ui("Ihre Dokumente werden übermittelt.")} oder {ui("Ihre Dokumente wurden gespeichert und werden übertragen, sobald der Server wieder erreichbar ist.")} Wiederholungstakt: <a href="verbindungen.html">Verbindungen</a>.</li>
  <li><b>Sofort senden:</b> Der Baustein reiht seine Sendung gleich beim Erreichen ein, nicht erst am Ende. Schlägt das fehl, bleibt die Sendung für {ui("Ende")} in der Sammlung. {ui("Zurück")} und {ui("Abbrechen")} nehmen eine schon eingereihte Sendung <b>nicht</b> zurück. Im Testlauf wird nur gesammelt.</li>
  <li><b>Haltepunkt mit Zwischenstand:</b> Sendungen bis dahin gehen sofort hinaus, der Rest bei {ui("Ende")}.</li>
</ul>

<h2 id="aenderung-offen">Ablauf ändern, während ein Vorgang offen ist</h2>
<ul>
  <li>Beim Start eines Vorgangs wird der aktuelle Ablauf-Stand im Vorgang gesichert. Ein <b>offener Vorgang läuft auf seiner alten Fassung weiter</b>, neue Vorgänge nutzen die neue.</li>
  <li>Deaktivieren Sie den Workflow oder löschen ihn, kehrt der Kiosk beim Schließen des Admin-Bereichs zum Start zurück. Offene Vorgänge deaktivierter Abläufe sind ausgeblendet, die gelöschter Abläufe werden entfernt.</li>
  <li>Verbindungen werden beim Einreihen <b>aktuell</b> gelesen. Eine gelöschte Verbindung erscheint als {ui("Unbekannter Konnektor")} (englische Bedienung: {ui("Unknown connector")}).</li>
</ul>

<h2 id="beispiele">Kurze Beispiele</h2>
<p>Alle Namen und Werte sind erfunden. Sechs Abläufe ausführlich und Schritt für Schritt finden Sie unter <a href="beispiele.html">Beispiel-Abläufe</a>.</p>
<p><b>1. Reklamation mit Eskalation (Wenn/Sonst, Senden)</b><br>
Formular „Reklamation“ mit Auswahl „Dringlichkeit“. <b>Wenn</b> Dringlichkeit ist gleich „Hoch“: <b>Senden</b> an das Ziel „Teamleitung“ (E-Mail). <b>Sonst</b>: <b>Senden</b> an „Sammelordner“. Danach <b>Ende</b>. Beide Wege laufen nach dem Wenn/Sonst zusammen, daher gibt es nur ein Ende.</p>
<p><b>2. Wareneingang mit mehreren Positionen (Wiederholen, Bericht)</b><br>
<b>Wiederholen</b> mit Frage „Weitere Position erfassen?“ und Tabelle „Positionen“. Im Rumpf: Formular mit „Artikel“ und „Menge“. Danach <b>Berechnen</b> „Summe einer Spalte“ (Tabelle „Positionen“, Spalte „Menge“) in „Gesamt“. <b>Bericht erzeugen</b> mit Tabelle „Positionen“ und Wert „Gesamt“. <b>Senden</b>.</p>
<p><b>3. Reparaturauftrag in zwei Phasen (Haltepunkt)</b><br>
Annahme: Formular, Foto-Scan, <b>Senden</b> der Annahme an die Ablage, <b>Haltepunkt</b> mit Titel „Reparatur {{var:Kennzeichen}}“, Zwischenstand an, „Auch auf anderen iPads fortsetzbar“ an. Später öffnet die Werkstatt den Vorgang unter „Dokument fortsetzen“, trägt das Ergebnis ein, <b>Vorlage befüllen</b> und <b>Senden</b>. Die Annahme ging beim Haltepunkt schon hinaus, weil der Zwischenstand an ist.</p>
<p><b>4. Kundennummer prüfen (Nachschlagen, Zurück zu)</b><br>
<b>Nachschlagen</b> der Kundennummer in der Datenliste „Kunden“. Weg <b>Gefunden</b>: weiter. Weg <b>Nicht gefunden</b>: <b>Zurück zu</b> dem Formular mit „Höchstens 3×“. Wenn die Versuche aufgebraucht sind: Ausweichweg mit <b>Ende</b> und Text „Bitte wenden Sie sich an das Personal“.</p>
<p><b>5. Sammelscan teilen (Seiten trennen)</b><br>
Ein Mehrseiter wird gescannt. <b>Seiten trennen</b> mit Teil „Deckblatt“ (Seite <code>1</code>) und Teil „Anhang“ (Seiten <code>2-</code>). Zwei <b>Senden</b>-Bausteine: Der erste schickt „Deckblatt“ an ein E-Mail-Ziel, der zweite „Anhang“ an das Ziel „Ablage“. Ein Baustein sendet alle seine Dokumente an alle seine Ziele.</p>

<h2 id="testlauf">Testlauf</h2>
<p>{ui("Testlauf")} (Play-Symbol oben rechts) spielt den Ablauf durch wie im Kiosk, sendet aber nichts und speichert keinen Vorgang.
Am Ende zeigt die App, was {ui("Würde gesendet")} werden, mit Ziel und Dateiname, die {ui("Entstandene Dokumente")} als Vorschau und
die {ui("Erfasste Werte")}. Danach markiert der Editor die durchlaufenen Bausteine.</p>
{fig("de", "ablauf-testlauf", "Ergebnis eines Testlaufs", "Nach dem Testlauf: was gesendet würde, welche Dokumente entstanden sind und welche Werte erfasst wurden.")}

<details id="d-testlauf"><summary>Testlauf: was genau passiert</summary>
<ul>
  <li>Der Testlauf nutzt einen eigenen Speicher im Arbeitsspeicher. <b>Nichts</b> wird gesendet und kein offener Vorgang gespeichert. Oben steht {ui("Testlauf — es wird nichts gesendet")}, {ui("Beenden")} bricht ab. Der Editor markiert den durchlaufenen Pfad.</li>
  <li>Das Ergebnis zeigt {ui("Würde gesendet")} (Ziel, Pfad bzw. Dateiname, E-Mail-Empfänger, Ersatzziel, BCC, Anzahl Listenzeilen), {ui("Entstandene Dokumente")} als Vorschau und {ui("Erfasste Werte")}. Ohne durchlaufenen {ui("Senden")}-Baustein steht dort „Nichts — kein {ui("Senden")}-Baustein durchlaufen.“</li>
  <li>Am Haltepunkt erscheint {ui("Nach dem Haltepunkt weiter")}.</li>
</ul>
</details>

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

<details id="d-mehrsprachig"><summary>Mehrsprachige Abläufe: was übersetzt wird</summary>
<ul>
  <li>Die Sprache wird nur gesetzt, wenn die Auswahl als Sprachwahl dient und die Option einen Sprachcode hat.</li>
  <li>Bildschirmtexte, Berichte (Texte und Datumsformat), {ui("Vorlage je Wert")} und Variablenbeschriftungen folgen der Sprache des Vorgangs. App-Texte nur, wenn die App die Sprache kennt, sonst gilt die Kiosk-Sprache. Rechts-nach-links-Sprachen spiegeln das Layout.</li>
  <li><b>Nicht übersetzbar:</b> die Antworten einer Sprachwahl und Antworten aus Datenlisten.</li>
  <li>Fehlt eine Übersetzung, gilt der Basistext. Am Baustein erscheint im Editor {ui("Übersetzung fehlt: Sprache (Code).")}</li>
</ul>
</details>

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

<p>Six flows step by step: <a href="examples.html">Example flows</a>.</p>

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

<h3 id="b-screens-common">Common to all screens</h3>
<p>These rules apply to all ten blocks of the group {ui("Screens")}. A reference per block follows, with every setting, its default and what happens in the kiosk.</p>

<details id="b-back-leaving"><summary>Back, leaving and cancelling</summary>
<ul>
  <li>Every screen has {ui("Back")} at the top left. It restores the state before the current screen: variables, documents, the language of the process and the position in the flow. Whatever the screen had captured no longer counts.</li>
  <li>When the visitor returns, {ui("Selection")} (answer marked), {ui("Input")} (values) and {ui("Scan code")} (code) are prefilled. {ui("Checklist / Quiz")}, {ui("Positions")}, {ui("Signature")}, {ui("Photos")} and {ui("Scan document")} start empty again.</li>
  <li>On the first screen, {ui("Back")} leads to the start screen. If something has been captured, the app asks {ui("Discard entries?")} with {ui("Discard")} and {ui("Cancel")}. A process waiting at a pause point is kept when the visitor leaves. There is no {ui("Back")} across a pause point.</li>
  <li>If the kiosk opens the flow automatically ({ui("Automatically open the only active form")}), the first screen has no {ui("Back")}.</li>
  <li>There is no button that cancels the whole flow. A process ends through {ui("Back")} all the way to the start, through inactivity (next section) or through an {ui("End")} block set to abort.</li>
</ul>
</details>

<details id="b-inactivity"><summary>Inactivity and time limit</summary>
<ul>
  <li>After 3 minutes without a touch (default), the app shows {ui("Are you still there?")} with a 20-second countdown. {ui("Continue filling in")} continues the process. When the countdown runs out, the kiosk returns to the start.</li>
  <li>You set the global time in the kiosk settings: 1 to 30 minutes or {ui("No timeout (never reset)")}. For a single flow you override it in the {ui("Workflow settings")} under {ui("Kiosk behavior")} with “Inactivity timeout: n min” (1 to 60 minutes; 0 = global setting).</li>
  <li>Touches and typing on the keyboard count as activity. The waiting time and “Continue automatically after n s” in the block {ui("About")} do not. With long waiting times (up to 5 minutes), the time limit should be longer.</li>
  <li>If the kiosk has opened the flow automatically, the time limit only starts after the first touch.</li>
  <li>A process that is not at a pause point and stays behind after the reset is cleaned up by the app after one day.</li>
</ul>
</details>

<details id="b-texts-placeholders"><summary>Texts, placeholders and multilingual use</summary>
<p>In titles, notes, answers, checklist items, statements and field labels you can use <code>{{var:Name}}</code> (also <code>{{field:Name}}</code>). The kiosk replaces the placeholder with the current value. If the variable is unknown or empty, nothing appears in its place. Other curly braces stay as text.</p>
<p>The table shows which texts you can translate per language (globe icon at the text). If a translation is missing, the kiosk shows the base text.</p>
<table>
  <tr><th>Block</th><th>Translatable</th><th>Not translatable</th></tr>
  <tr><td>{ui("Selection")}</td><td>Title, note, answers (not for a language choice and not for answers from a data list)</td><td>Stored value, language code, values from the data list</td></tr>
  <tr><td>{ui("Input")}</td><td>Title, note, label and help text per field</td><td>Variable name, default value, entries of the choice list</td></tr>
  <tr><td>{ui("About")}</td><td>Title, text, confirmation text</td><td>–</td></tr>
  <tr><td>{ui("PDF form")}</td><td>–</td><td>Document name, instructions. A different PDF per language goes through {ui("Template per value")}.</td></tr>
  <tr><td>{ui("Scan document")}, {ui("Photos")}, {ui("Scan code")}</td><td>Title, instructions</td><td>Document name, fixed photo positions</td></tr>
  <tr><td>{ui("Signature")}</td><td>Title, statement, role</td><td>Document name</td></tr>
  <tr><td>{ui("Checklist / Quiz")}</td><td>Title, note, items</td><td>Document name of the photos</td></tr>
  <tr><td>{ui("Positions")}</td><td>Title, note</td><td>Unit, fixed positions, contents of the table</td></tr>
</table>
<p>The labels of the app itself (“Next”, “Back”, “Skip” …) exist only in German and English. If the visitor chooses another language, for example Turkish, they stay in the language of the kiosk; only your own texts appear translated. Arabic, Hebrew, Persian and Urdu mirror the screens from right to left.</p>
</details>

<details id="b-next-conditions"><summary>When the flow can continue</summary>
<table>
  <tr><th>Block</th><th>The visitor can continue once …</th><th>Not required</th></tr>
  <tr><td>{ui("Selection")}, single choice</td><td>There is no Next button. Tapping an answer continues at once.</td><td>{ui("Skip")} appears</td></tr>
  <tr><td>{ui("Selection")}, multiple selection</td><td>at least one answer is chosen</td><td>{ui("Next")} also without an answer</td></tr>
  <tr><td>{ui("Input")}</td><td>all required fields are filled and every value matches its mask</td><td>empty optional fields do not block</td></tr>
  <tr><td>{ui("About")}</td><td>the confirmation is set (if required) and the waiting time has passed</td><td>–</td></tr>
  <tr><td>{ui("PDF form")}</td><td>{ui("Done")} succeeds in the form: required fields filled, signature placed (if required)</td><td>–</td></tr>
  <tr><td>{ui("Scan document")}</td><td>a scan has been accepted</td><td>{ui("Skip")} appears</td></tr>
  <tr><td>{ui("Photos")}</td><td>the minimum number is reached</td><td>{ui("Next")} also without a photo</td></tr>
  <tr><td>{ui("Scan code")}</td><td>a code has been read or typed in</td><td>{ui("Next")} also without a code</td></tr>
  <tr><td>{ui("Signature")}</td><td>a valid signature has been drawn</td><td>always required</td></tr>
  <tr><td>{ui("Checklist / Quiz")}</td><td>every item is answered and the mandatory entries for “No” are present</td><td>always required</td></tr>
  <tr><td>{ui("Positions")}</td><td>every row is filled in (quantity mode: a number) and the mandatory entries for a deviation are present</td><td>always required</td></tr>
</table>
</details>

<details id="b-results-overview"><summary>Which variables and documents are created</summary>
<table>
  <tr><th>Block</th><th>Variables</th><th>Document</th></tr>
  <tr><td>{ui("Selection")}</td><td>one variable (name under {ui("Result variable")}): text, for multiple selection a list that appears as “A, B”</td><td>–</td></tr>
  <tr><td>{ui("Input")}</td><td>one text variable per field, also an empty optional field</td><td>–</td></tr>
  <tr><td>{ui("About")}</td><td>optionally the time of the confirmation in the format <code>2026-12-10 14:35</code>, only with {ui("Require confirmation")}</td><td>–</td></tr>
  <tr><td>{ui("PDF form")}</td><td>one variable per filled PDF field, named like the field; ticked check boxes give “Ja”, unticked single check boxes “Nein”</td><td>PDF, name = document name (default “Form”)</td></tr>
  <tr><td>{ui("Scan document")}</td><td>one variable per OCR zone that was read and per input after the scan; “attempts used up” becomes “Ja”</td><td>A4 PDF, name = document name (default “Document”)</td></tr>
  <tr><td>{ui("Photos")}</td><td>–</td><td>A4 PDF, name = document name (default “Photos”)</td></tr>
  <tr><td>{ui("Scan code")}</td><td>one text variable with the code</td><td>–</td></tr>
  <tr><td>{ui("Signature")}</td><td>optionally the time in the format <code>2026-12-10 14:35</code></td><td>A4 signature page (default name “Signature”). The signature is also available as an image for {ui("Fill template")}.</td></tr>
  <tr><td>{ui("Checklist / Quiz")}</td><td>optionally one variable per item (“Ja”, “Nein”, “entfällt”); number of “No”, score, “passed” and a table, each optional</td><td>optionally a PDF with the photos for “No”</td></tr>
  <tr><td>{ui("Positions")}</td><td>optionally table, total, total deviation in percent, number of deviating positions</td><td>optionally a PDF with the photos for deviations</td></tr>
</table>
<p>If two blocks carry the same document name, the later document replaces the earlier one. In a {ui("Repeat")} loop, each pass creates its own document instead.</p>
</details>

<details id="b-start-values"><summary>Starting values of new blocks</summary>
<p>A newly inserted block comes with these values. The texts and names are created in the app language at the time of insertion. If a variable name is already taken in the flow, the app appends 2, 3 …</p>
<table>
  <tr><th>Block</th><th>Starting values</th></tr>
  <tr><td>{ui("Selection")}</td><td>Title “Please choose”, variable “Selection”, answers “Option A” and “Option B”</td></tr>
  <tr><td>{ui("Input")}</td><td>Title “Your details”, one field “Name” with the variable “Name”</td></tr>
  <tr><td>{ui("About")}</td><td>Title “Note”</td></tr>
  <tr><td>{ui("PDF form")}</td><td>Document name “Form”</td></tr>
  <tr><td>{ui("Scan document")}</td><td>Document name “Document”</td></tr>
  <tr><td>{ui("Photos")}</td><td>Document name “Photos”, at least 1 and at most 10 photos</td></tr>
  <tr><td>{ui("Scan code")}</td><td>Variable “Code”</td></tr>
  <tr><td>{ui("Signature")}</td><td>Title “Signature”, document name “Signature”</td></tr>
  <tr><td>{ui("Checklist / Quiz")}</td><td>Title “Checklist”, one item “Item 1”, variables “Defects” (number of “No”) and “Passed”</td></tr>
  <tr><td>{ui("Positions")}</td><td>Title “Positions”, table “Positions”, total variable “Total”</td></tr>
</table>
</details>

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

<details id="b-selection-detail"><summary>Selection: all settings and behavior in the kiosk</summary>
<table>
  <tr><th>Setting</th><th>Default</th><th>Effect</th></tr>
  <tr><td>{ui("Title")}</td><td>empty (new: “Please choose”)</td><td>Heading of the screen. Placeholders and translations possible.</td></tr>
  <tr><td>{ui("Note — optional, below the title")}</td><td>empty</td><td>Text below the title.</td></tr>
  <tr><td>{ui("Answer")}</td><td>new: “Option A”, “Option B”</td><td>Label of the button. If it is empty, the button shows the stored value.</td></tr>
  <tr><td>Icon before the answer</td><td>{ui("No icon")}</td><td>Icon, flag or your own emoji on the button. A custom icon is a single emoji or a name from the iPad symbols.</td></tr>
  <tr><td>{ui("Stored value (empty = answer text)")}</td><td>empty</td><td>This is what goes into the variable and into conditions. If empty, the base text of the answer applies, that is, in the language in which you write the texts. Translations never change the stored value.</td></tr>
  <tr><td>{ui("Language code, e.g. en")}</td><td>empty</td><td>Only visible with {ui("Use as language of the process")}. Sets the language of the process for this answer.</td></tr>
  <tr><td>{ui("Data list")}</td><td>{ui("— (fixed answers)")}</td><td>Instead of fixed answers, the answers come from a column of a data list. If you choose a list, the app turns {ui("Separate path per answer")} off.</td></tr>
  <tr><td>{ui("Column of the answers")}</td><td>first column of the list</td><td>Column whose values become buttons.</td></tr>
  <tr><td>{ui("Filter by column")}</td><td>{ui("—")} (no filter)</td><td>Shows only rows whose value in this column matches the filter value.</td></tr>
  <tr><td>{ui("Filter value — e.g. {var:Department}")}</td><td>empty</td><td>Fixed text or placeholder. Only visible when a filter column is chosen. The comparison ignores upper and lower case and spaces at the edges. If the filter value is empty (also an empty variable), no answer appears.</td></tr>
  <tr><td>{ui("Result variable")}</td><td>empty (new: “Selection”)</td><td>Name of the variable for the answer. Without a name nothing is stored; separate paths still work.</td></tr>
  <tr><td>{ui("Multiple selection")}</td><td>off</td><td>Several answers can be chosen. If you turn it on, the app turns {ui("Separate path per answer")} off. If blocks already hang on the paths, it asks {ui("Remove paths?")} and deletes those blocks when you confirm.</td></tr>
  <tr><td>{ui("Separate path per answer")}</td><td>off</td><td>A separate path per answer. With multiple selection the switch is locked. With answers from a data list, no path runs. If the block already lies in a path within a path within a path, the switch is locked ({ui("No further paths are possible at this level.")}).</td></tr>
  <tr><td>{ui("Use as language of the process")}</td><td>off</td><td>The chosen answer sets the language for all following texts.</td></tr>
  <tr><td>{ui("Answer required")}</td><td>on</td><td>Without the requirement, the selection can be skipped.</td></tr>
</table>
<h4>Behavior in the kiosk</h4>
<ul>
  <li><b>Single choice:</b> Tapping a button stores the answer and continues at once. A visitor who tapped the wrong one uses {ui("Back")}; the previously chosen answer is then marked.</li>
  <li><b>Multiple selection:</b> Every button shows a check circle at the top right. {ui("Next")} continues; with {ui("Answer required")} only once an answer is chosen.</li>
  <li><b>Not required:</b> A single choice shows {ui("Skip")}; the variable is then empty. With multiple selection, {ui("Next")} works even without an answer.</li>
  <li><b>No answers:</b> The kiosk shows “No answers have been set up for this choice.” and, for a single choice, {ui("Skip")}, even if an answer is required. A required multiple selection without answers cannot be completed; only {ui("Back")} helps there.</li>
  <li><b>Format of the variable:</b> A single choice returns text. A multiple selection returns a list. In {ui("If/Else")}, “contains” checks whether an answer is among them; “is equal to” only matches when exactly one answer is chosen. In texts and file names the list appears as “A, B”.</li>
  <li><b>Paths:</b> With a separate path per answer, only the path of the chosen answer runs. If the selection was skipped, the flow continues behind the selection without a path. If you delete an answer that has blocks on its path, the app asks {ui("Remove answer with its path?")}.</li>
  <li><b>Data list:</b> The answers are the values of the column, without spaces at the edges, without empty values and without duplicates, in the order of the list. They appear untranslated, and there are no paths per answer. If the kiosk does not find the list or no column is chosen, it shows the fixed answers.</li>
  <li><b>Language choice:</b> After the tap, all following texts appear in the chosen language. You do not translate the answers of a language choice; each language appears in its own. In the icon dialog the flag matching the language code comes first. {ui("Back")} restores the previous language. More under <a href="#multilingual">Multilingual flows</a>.</li>
</ul>
<p>Example: Selection “What would you like to do?” with the answers “Delivery” and “Pick-up”, result variable <code>Reason</code>, separate path per answer. On the path “Delivery” a scan follows, on the path “Pick-up” an input. Afterwards both paths merge.</p>
</details>

<h3 id="b-input">{ui("Input")}</h3>
<p>A screen with one or more input fields. Besides {ui("Title")} and note you create the fields. Each field has:</p>
<ul>
  <li>A label (shown above the field) and a variable name (usable as <code>{{var:Name}}</code>).</li>
  <li>{ui("Type")}: {ui("Free text")}, {ui("Number")}, {ui("Date (picker)")} or {ui("Choice list")}. For the choice list you enter the choices, one per line.</li>
  <li>{ui("Required")}: on by default.</li>
  <li>A format mask that validates the entry: <code>#</code> digit, <code>A</code> uppercase letter, <code>a</code> any letter, <code>?</code> any character except a space, <code>*</code> any run. Example: <code>PO-####</code>.</li>
  <li>A default value (prefilled in the kiosk) and a help text (shown below the field in the kiosk).</li>
</ul>

<details id="b-input-detail"><summary>Input: all settings and behavior in the kiosk</summary>
<p>The screen and each field have separate settings. Tap a field in the block to edit it.</p>
<table>
  <tr><th>Setting</th><th>Default</th><th>Effect</th></tr>
  <tr><td>{ui("Title")}, {ui("Note — optional, below the title")}</td><td>empty (new: title “Your details”)</td><td>Heading and text above the fields.</td></tr>
  <tr><td>{ui("Label — shown to the kiosk user above the field")}</td><td>empty (new: “Name”)</td><td>Label above the field. If it is empty, the variable name appears there.</td></tr>
  <tr><td>{ui("Variable name — used in templates as {var:…}")}</td><td>empty (new: “Name”)</td><td>Name of the variable. <b>A field without a variable name does not appear in the kiosk.</b></td></tr>
  <tr><td>{ui("Type")}</td><td>{ui("Free text")}</td><td>{ui("Free text")}, {ui("Number")}, {ui("Date (picker)")} or {ui("Choice list")}. Behavior see below.</td></tr>
  <tr><td>{ui("Required")}</td><td>on</td><td>A required field carries a red star. {ui("Next")} stays locked until it is filled.</td></tr>
  <tr><td>{ui("Choices")}</td><td>empty</td><td>Only for {ui("Choice list")}: one choice per line, in this order in the menu.</td></tr>
  <tr><td>{ui("Format mask — optional, validates the entry")}</td><td>empty</td><td>Only for {ui("Free text")} and {ui("Number")}. The value must match the mask completely. Characters: <code>#</code> digit, <code>A</code> uppercase letter, <code>a</code> any letter from A to Z (no umlauts), <code>?</code> any character except a space, <code>*</code> any run, <code>\\</code> makes the next character an ordinary character. Other letters and characters must appear exactly (upper and lower case do not matter).</td></tr>
  <tr><td>{ui("Default value — optional, prefilled in the kiosk")}</td><td>empty</td><td>Preset in the field. Does not apply to {ui("Date (picker)")}.</td></tr>
  <tr><td>{ui("Help text — shown below the field in the kiosk")}</td><td>empty</td><td>Grey text below the field. An error message replaces it while it is shown.</td></tr>
</table>
<h4>Behavior in the kiosk</h4>
<ul>
  <li><b>Required fields:</b> {ui("Next")} becomes active when all required fields have a value. Spaces at the start and end do not count.</li>
  <li><b>Mask:</b> If the value does not match, a red message appears below the field, “The value does not match the expected format (PO-####).”, and {ui("Next")} stays locked. An empty optional field is not checked. A mask made only of digits and characters without letters opens the numeric keyboard for {ui("Free text")}.</li>
  <li><b>{ui("Number")}:</b> The field opens the numeric keyboard with a decimal sign. The app does not check whether the value is a number. If you want to enforce that, enter a mask such as <code>###</code>.</li>
  <li><b>{ui("Date (picker)")}:</b> The field shows a date picker, prefilled with today’s date. The value is stored as <code>2026-12-10</code> (year-month-day); another format cannot be set in the editor. Because a date is always set, the field is never empty. {ui("If/Else")} compares such values as dates.</li>
  <li><b>{ui("Choice list")}:</b> The field is a menu with a dash “—” for “nothing chosen”. A choice list without a single non-empty choice is not shown by the kiosk and never counts as required.</li>
  <li><b>Prefilling:</b> If the variable already has a value, for example from an earlier block, from an OCR zone or after {ui("Back")}, it appears in the field. Otherwise the default value applies.</li>
  <li><b>Storing:</b> On {ui("Next")}, the app creates a trimmed text variable for every field with a variable name. An empty optional field also creates the variable with an empty value; “is empty” then matches.</li>
  <li>If several blocks use the same variable name, the value stored last applies.</li>
</ul>
<p>Example: A field with the label “Order number”, variable name <code>OrderNo</code>, mask <code>PO-####</code>, help text “You will find it at the top right of the delivery note.” The visitor types “PO-12”: the error message appears. “po-1234” continues, because literals in the mask ignore upper and lower case.</p>
</details>

<h3 id="b-info">{ui("About")}</h3>
<p>A text for notices, instructions, hand-overs or a summary. The block is called “Info” in the German app.</p>
<ul>
  <li>{ui("Title")}, text and {ui("Appearance")}: {ui("Normal")}, {ui("Note")}, {ui("Warning")} or {ui("Emergency")}.</li>
  <li>{ui("Show captured values")}: shows the values captured so far on the screen.</li>
  <li>{ui("Require confirmation")}: the visitor must confirm before continuing. The confirmation text can be changed. An optional variable stores the time.</li>
  <li>Waiting time: “Next” becomes available only after 5 to 300 seconds (default: immediately). With “Continue automatically” the flow moves on by itself after 5 to 600 seconds (default: off).</li>
  <li>{ui("Hand over to another person")}: for texts such as “Please bring the iPad back to reception”. With {ui("Next only with admin PIN")} only staff can tap on.</li>
</ul>

<details id="b-info-detail"><summary>About: all settings and behavior in the kiosk</summary>
<table>
  <tr><th>Setting</th><th>Default</th><th>Effect</th></tr>
  <tr><td>{ui("Title")}</td><td>empty (new: “Note”)</td><td>Heading.</td></tr>
  <tr><td>{ui("Text")}</td><td>empty</td><td>Main text, multi-line. Placeholders and translations possible.</td></tr>
  <tr><td>{ui("Appearance")}</td><td>{ui("Normal")}</td><td>{ui("Normal")}: info icon in the accent color. {ui("Note")}: light bulb, blue. {ui("Warning")}: triangle, orange. {ui("Emergency")}: octagon, red, and the whole screen has a red tint.</td></tr>
  <tr><td>{ui("Show captured values")}</td><td>off</td><td>Shows a card with the values captured so far.</td></tr>
  <tr><td>{ui("Require confirmation")}</td><td>off</td><td>Shows a switch. {ui("Next")} is only possible after switching it on.</td></tr>
  <tr><td>{ui("Confirmation text — empty = default text")}</td><td>empty</td><td>Only visible with {ui("Require confirmation")}. If empty, it reads “I have read and understood the information.” Translatable.</td></tr>
  <tr><td>{ui("Variable for the time — optional")}</td><td>empty</td><td>Only visible and effective with {ui("Require confirmation")}. On {ui("Next")} stores the time of the iPad as <code>2026-12-10 14:35</code>.</td></tr>
  <tr><td>“Next” available immediately / “Next” after n s</td><td>0 (immediately)</td><td>Waiting time in seconds, 0 to 300 in steps of 5. The kiosk counts down “Continue in n s”.</td></tr>
  <tr><td>Do not continue automatically / Continue automatically after n s</td><td>0 (off)</td><td>0 to 600 in steps of 5. The kiosk shows “Continues automatically in n s”.</td></tr>
  <tr><td>{ui("Hand over to another person")}</td><td>off</td><td>Shows a people icon. In the editor the block is then called {ui("Handover")}. Without a PIN this is only a notice text.</td></tr>
  <tr><td>{ui("Next only with admin PIN")}</td><td>off</td><td>Only with handover. {ui("Next")} carries a lock and asks for the admin PIN.</td></tr>
</table>
<h4>Behavior in the kiosk</h4>
<ul>
  <li><b>Waiting time:</b> It starts as soon as the screen appears. After {ui("Back")} and reopening, it starts again from the beginning.</li>
  <li><b>Continue automatically:</b> The screen continues by itself after the set time. If the waiting time is longer, the longer of the two applies. With {ui("Require confirmation")}, or with handover and PIN, there is no automatic continuation.</li>
  <li><b>Confirmation:</b> First the switch, then {ui("Next")}. The confirmation does not count as a signature and creates no document. A variable records the time.</li>
  <li><b>Handover with PIN:</b> {ui("Next")} opens the PIN entry. With {ui("Cancel")} the screen stays. Only after the correct PIN does the flow continue.</li>
  <li><b>Show values:</b> The card lists all variables of the flow that already have a value, in the order of the flow. The label is the label of the input field or the title of the selection, otherwise the variable name. Empty values are left out. Tables appear as condensed text.</li>
  <li>The block creates no document and no input. It also works as a summary before sending.</li>
</ul>
<p>Example safety instruction: appearance {ui("Warning")}, text “Please wear your visitor badge visibly.”, {ui("Require confirmation")} on, variable <code>Instructed</code>. Example handover: text “Please bring the iPad back to reception.”, {ui("Hand over to another person")} and {ui("Next only with admin PIN")} on.</p>
</details>

<h3 id="b-pdfform">{ui("PDF form")}</h3>
<p>A PDF form that is filled in and signed at the kiosk. The options correspond to the PDF form step of a workflow
(see <a href="forms.html">Forms</a>). Sending does not happen here but with a {ui("Send")} block. With “Template per value”,
a different PDF can apply per language of the process or per value of a variable. If no value matches, the main template applies.</p>

<details id="b-pdfform-detail"><summary>PDF form: all settings and behavior in the kiosk</summary>
<p>The screen corresponds to the PDF form step of a workflow (see <a href="forms.html">Forms</a>), with these differences: there is no {ui("Required")} (the flow decides whether the screen appears) and there are no delivery targets (sending is done with {ui("Send")}).</p>
<table>
  <tr><th>Setting</th><th>Default</th><th>Effect</th></tr>
  <tr><td>{ui("Document name — for merging, sending and {stepName}")}</td><td>empty (new: “Form”)</td><td>Name of the document in the flow and title of the screen. If empty, “Form” applies.</td></tr>
  <tr><td>{ui("Instructions — optional note before filling in")}</td><td>empty</td><td>Text below the title before the form opens. Not translated.</td></tr>
  <tr><td>{ui("Allow zooming in the form")}</td><td>on</td><td>Lets the visitor zoom.</td></tr>
  <tr><td>{ui("Choose PDF…")} / {ui("Replace PDF…")}</td><td>no PDF</td><td>The template. The app reads in the field names.</td></tr>
  <tr><td>{ui("Choose template by")}</td><td>{ui("Always the same template")}</td><td>A different PDF per language of the process or per value of a variable ({ui("Add variant …")}). If no value matches, the main template applies.</td></tr>
  <tr><td>{ui("Signature required")}</td><td>on</td><td>Without a signature, {ui("Done")} does not succeed.</td></tr>
  <tr><td>{ui("Signature field")}</td><td>{ui("None")}</td><td>The PDF field that receives the signature. Without a field, it sits at the bottom right of the last page. Custom areas in the PDF override this simple setting.</td></tr>
  <tr><td>{ui("Required fields")}</td><td>none</td><td>Fields that must be filled.</td></tr>
  <tr><td>{ui("Highlight required fields")}</td><td>on</td><td>Empty required fields are tinted orange until they are filled.</td></tr>
  <tr><td>{ui("Highlight optional fields")}</td><td>off</td><td>Empty optional fields are tinted blue. The highlighting never ends up in the finished PDF.</td></tr>
  <tr><td>{ui("Field types")}</td><td>{ui("Free text")}</td><td>Per text field date, number or choice list. Plus “Fill in automatically” and “Editable in the kiosk”.</td></tr>
  <tr><td>{ui("Allow photo attachments")}</td><td>off</td><td>With photos as additional pages, at most 3 (adjustable 1 to 10).</td></tr>
  <tr><td>{ui("Continuation")}</td><td>not set</td><td>Created through the menu of the block ({ui("Add continuation with pause point")}). On first opening, the form then takes over inputs, signatures and photos of the earlier form. The finished document has the same name and replaces the earlier one.</td></tr>
</table>
<h4>Behavior in the kiosk</h4>
<ul>
  <li>The flow first shows a screen with the document name and the instructions and opens the form immediately in full screen. This happens once each time the screen is shown.</li>
  <li>In the form, {ui("Cancel")} is at the top left. It closes only the form; the flow stays on the screen with the button {ui("Fill in form")}. {ui("Done")} continues. If required fields or the signature are missing, the app says so instead of locking the button.</li>
  <li>After {ui("Done")}, the form is assembled into a PDF locally. The field values become variables named like the PDF field. Empty fields create no variable. Ticked check boxes give “Ja”, unticked single check boxes “Nein”.</li>
  <li>The document carries the document name and is available to {ui("Merge")}, {ui("Create report")} and {ui("Send")}.</li>
</ul>
</details>

<h3 id="b-scan">{ui("Scan document")}</h3>
<p>A paper document is scanned with the camera.</p>
<ul>
  <li>{ui("Title")} (empty = document name), instructions and {ui("Required")} (default: on).</li>
  <li>{ui("Document name — for merging, sending and {stepName}")}: under this name the document is available later in the {ui("Merge")} and {ui("Send")} blocks.</li>
  <li>{ui("Pages, checks and OCR zones")}: opens the same settings as a scan step (see <a href="scanning.html">Scanning documents</a>).</li>
  <li>Scan attempts: by default the visitor may rescan as often as needed when a scan is rejected. You can limit this to 1 to 10 attempts. You then name a variable “attempts used up” that contains “Ja” afterwards. Use {ui("If/Else")} to send such cases down another path.</li>
</ul>

<details id="b-scan-detail"><summary>Scan document: all settings and behavior in the kiosk</summary>
<table>
  <tr><th>Setting</th><th>Default</th><th>Effect</th></tr>
  <tr><td>{ui("Type")}</td><td>{ui("Document")}</td><td>Switches between {ui("Document")}, {ui("Photos")} and {ui("Code")}. It is the same block with three faces; the sections for them are here and below.</td></tr>
  <tr><td>{ui("Title — empty = document name")}</td><td>empty</td><td>Heading. If empty, the document name appears, otherwise “Document”.</td></tr>
  <tr><td>{ui("Instructions — optional")}</td><td>empty</td><td>Text below the title.</td></tr>
  <tr><td>{ui("Required")}</td><td>on</td><td>Without the requirement, {ui("Skip")} appears.</td></tr>
  <tr><td>{ui("Document name — for merging, sending and {stepName}")}</td><td>empty (new: “Document”)</td><td>Name of the PDF in the flow.</td></tr>
  <tr><td>{ui("Pages, checks and OCR zones")}</td><td>minimum 1, maximum unlimited, auto-rotate on</td><td>Opens the {ui("Scan settings")}: page count, {ui("Auto-rotate pages")}, {ui("Document verification")}, {ui("Inputs after this scan")}, reference scan and OCR zones. Explained under <a href="scanning.html">Scanning documents</a>. There are no delivery targets here.</td></tr>
  <tr><td>{ui("Rescan as often as needed when rejected")} / {ui("At most n scan attempts")}</td><td>0 (as often as needed)</td><td>Limits the rejected scans to 1 to 10.</td></tr>
  <tr><td>{ui("Variable “attempts used up” (becomes “Ja”)")}</td><td>empty</td><td>Only visible with limited attempts. Becomes “Ja” when the attempts are used up.</td></tr>
</table>
<h4>Behavior in the kiosk</h4>
<ul>
  <li><b>Sequence:</b> Title, instructions and {ui("Start scanning")}. If the minimum is greater than 1, the screen says “At least n pages expected.” The maximum is not announced in advance.</li>
  <li><b>Page count:</b> Too few or too many pages lead to a red message (“This document needs at least n pages.” or “This document must not exceed n pages.”). The visitor scans again. This does not count as an attempt.</li>
  <li><b>Rejected scan:</b> If the scan does not meet the checks, the app reports {ui("This does not look like the expected document")} with the missing features and offers {ui("Scan again")} and {ui("Cancel")}. {ui("Cancel")} only closes the message. The pages are not saved. Every rejection counts as an attempt.</li>
  <li><b>Attempts used up:</b> At the last permitted rejection, the app reports {ui("The document was not recognized")}. After {ui("Next")}, the flow continues without this document, and the variable is “Ja”. Otherwise it stays unset; evaluate it with “is filled in” or “is equal to Ja”. The counter starts again as soon as the screen is shown again, for example after {ui("Back")}.</li>
  <li><b>Confirming values:</b> If there are uncertain OCR values or {ui("Inputs after this scan")}, a sheet for confirming appears. {ui("Next")} accepts the scan. {ui("Discard scan")} discards it; the screen stays, and the visitor scans again. This does not count as an attempt.</li>
  <li><b>Result:</b> The pages become an A4 PDF with the document name. The values of the zones and inputs become variables.</li>
  <li><b>Skipping:</b> Without the requirement, {ui("Skip")} continues without a document.</li>
  <li>If the scanner itself aborts or fails, the app reports “The scan failed. Please try again.”</li>
</ul>
<p>Example goods receipt: title “Scan delivery note”, document name “Delivery note”, at most 3 scan attempts, variable <code>NotRecognized</code>. An {ui("If/Else")} with “NotRecognized is equal to Ja” sends such cases down a path with an {ui("About")} block “Please contact the staff.” and an abort.</p>
</details>

<h3 id="b-photos">{ui("Photos")}</h3>
<p>A screen for taking photos. The photos become one PDF.</p>
<ul>
  <li>Document name for the PDF, title, instructions and {ui("Required")}.</li>
  <li>At least (from 1) and at most (up to 30) photos. A new photo block starts with at least 1 and at most 10 photos.</li>
  <li>{ui("Fixed positions — optional, comma-separated")}, e.g. “Front, Rear, Left, Right”. The kiosk then asks for the photos one after the other (“Take photo: Front”).</li>
</ul>

<details id="b-photos-detail"><summary>Photos: all settings and behavior in the kiosk</summary>
<p>Photos is the block {ui("Scan document")} with {ui("Type")} = {ui("Photos")}. Title, instructions and {ui("Required")} apply as there.</p>
<table>
  <tr><th>Setting</th><th>Default</th><th>Effect</th></tr>
  <tr><td>{ui("Document name — the photos become one PDF")}</td><td>empty (new: “Photos”)</td><td>Name of the PDF. If empty, “Photos” applies.</td></tr>
  <tr><td>{ui("At least n photos")}</td><td>1</td><td>From 1 up to the maximum.</td></tr>
  <tr><td>{ui("At most n photos")}</td><td>10</td><td>Down to the minimum, up to 30 at most.</td></tr>
  <tr><td>{ui("Fixed positions — optional, comma-separated")}</td><td>empty</td><td>Named positions such as “Front, Rear, Left, Right”. A comma separates the names, so a name cannot contain a comma.</td></tr>
</table>
<h4>Behavior in the kiosk</h4>
<ul>
  <li><b>Free photos:</b> {ui("Take photo")} opens the camera. Below the photos it says “n of m photos”. {ui("Next")} becomes active as soon as the minimum is reached (immediately for a block that is not required). When the maximum is reached, {ui("Take photo")} disappears. Every photo can be removed with the cross on its preview.</li>
  <li><b>Fixed positions:</b> The button reads {ui("Take photo: Front")}, then “Rear” and so on. The minimum and maximum of the setting then do not apply; the number of positions is both if the block is required. If it is not required, any number from 0 is enough. Only the last photo taken can be removed, so the names do not shift. The names appear only during capture, not in the PDF.</li>
  <li><b>Without a camera</b> (simulator, Mac management station), {ui("Take photo")} opens the photo library, one image at a time.</li>
  <li><b>Result:</b> Each photo is scaled down to at most 1600 pixels on the long side and becomes one A4 page. Photos taken in landscape give a landscape page. The PDF sits in the flow under the document name. No variable is created.</li>
  <li><b>Without a photo:</b> If the block is not required and the visitor taps {ui("Next")} without a photo, no document is created.</li>
</ul>
</details>

<h3 id="b-code">{ui("Scan code")}</h3>
<p>Reads barcodes and QR codes with the camera into a variable. The code can also be typed in by hand. You set the title, instructions,
{ui("Required")} and the name of the variable.</p>

<details id="b-code-detail"><summary>Scan code: all settings and behavior in the kiosk</summary>
<p>Scan code is the block {ui("Scan document")} with {ui("Type")} = {ui("Code")}. Title (empty: “Scan code”), instructions and {ui("Required")} (on) apply as there.</p>
<table>
  <tr><th>Setting</th><th>Default</th><th>Effect</th></tr>
  <tr><td>{ui("Variable for the code")}</td><td>empty (new: “Code”)</td><td>The text that was read is stored here. Without a name the app stores nothing; the screen is still required if {ui("Required")} is on.</td></tr>
</table>
<h4>Behavior in the kiosk</h4>
<ul>
  <li>The visitor taps {ui("Scan code")}. The camera reads the first code it recognizes and continues immediately, without confirmation. Recognized are QR, Aztec, Data Matrix and PDF417 codes as well as EAN-13, EAN-8, UPC-E, Code 128, Code 39, Code 93, ITF-14 and Interleaved 2 of 5.</li>
  <li>Alternatively, the visitor types the code under {ui("Or enter the code manually")} and confirms with {ui("Next")} or the Return key. Without a camera (simulator, Mac management station) the field is called {ui("Enter code")}.</li>
  <li>If the visitor denies the camera or it fails, the message “The camera is not available. Please enter the code manually.” appears.</li>
  <li>A value typed in by hand is stored as text without spaces and line breaks at the edges; a code read by the camera is taken over unchanged. There is no mask and no further check. If needed, check it with {ui("If/Else")}.</li>
  <li>If the block is not required, {ui("Next")} also works without a code; the variable is then empty.</li>
  <li>After {ui("Back")}, the code read earlier is in the field again.</li>
</ul>
<p>Example: variable <code>SerialNo</code>, followed by {ui("Look up")} in a data list with the column “SerialNo”. The path {ui("Not found")} shows an {ui("About")} block “Device unknown”.</p>
</details>

<h3 id="b-signature">{ui("Signature")}</h3>
<p>A signature page with a statement. You set the title, the statement above the signature field and a role below the signature
(e.g. “Customer”). The result is a page with statement, signature, role and time. The document name of the signature page
(default: the word “Unterschrift” or “Signature” in the app language when the block is created) is used to merge it with other documents. An optional variable stores the time.</p>

<details id="b-signature-detail"><summary>Signature: all settings and behavior in the kiosk</summary>
<table>
  <tr><th>Setting</th><th>Default</th><th>Effect</th></tr>
  <tr><td>{ui("Title")}</td><td>empty (new: “Signature”)</td><td>Heading on the screen and on the signature page. With an empty title the screen says “Signature”, and the signature page has no heading.</td></tr>
  <tr><td>{ui("Statement above the signature field")}</td><td>empty</td><td>Text above the field and on the signature page, for example “I confirm receipt of the goods.” Placeholders possible.</td></tr>
  <tr><td>{ui("Role below the signature — optional")}</td><td>empty</td><td>Appears below the field and on the page, for example “Customer”.</td></tr>
  <tr><td>{ui("Document name of the signature page")}</td><td>empty (new: “Signature”)</td><td>Name of the document. If empty, the word “Unterschrift” or “Signature” in the app language applies. You pick the page by this name in {ui("Merge")}, {ui("Send")} and {ui("Fill template")}.</td></tr>
  <tr><td>{ui("Variable for the time — optional")}</td><td>empty</td><td>Stores the time of the iPad as <code>2026-12-10 14:35</code>.</td></tr>
</table>
<h4>Behavior in the kiosk</h4>
<ul>
  <li>The visitor draws in the field (320 points high). {ui("Delete")} clears it. {ui("Next")} is only active once the signature has a minimum size (diagonal of at least 24 points). A tap or a tiny stroke is not enough; the message “That is too little — please sign within the field.” appears.</li>
  <li>The signature is always black on a transparent background, also in dark mode.</li>
  <li><b>Signature page:</b> an A4 page with the title (bold), the statement, the signature on a line and below it “Role · date time”. Date and time follow the language of the process if the app knows it. A signature that is too large is scaled down, never enlarged.</li>
  <li>The same signature is also available as an image under the document name; {ui("Fill template")} places it in a PDF field.</li>
  <li>Two Signature blocks with the same document name: the later page replaces the earlier one. Give each signer a name of their own (for example “Signature A”, “Signature B”).</li>
  <li>After {ui("Back")}, the field starts empty.</li>
</ul>
</details>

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

<details id="b-checklist-detail"><summary>Checklist / Quiz: all settings and behavior in the kiosk</summary>
<p>In the editor the block is called {ui("Checklist")}, and {ui("Quiz")} when the quiz is switched on.</p>
<table>
  <tr><th>Setting</th><th>Default</th><th>Effect</th></tr>
  <tr><td>{ui("Title")}, {ui("Note — optional")}</td><td>empty (new: “Checklist”)</td><td>Heading and text. Placeholders and translations possible.</td></tr>
  <tr><td>{ui("Quiz (correct answers, pass mark)")}</td><td>off</td><td>Unlocks the correct answer per item, the score and the pass mark. The icon is then a question mark instead of a list.</td></tr>
  <tr><td>{ui("Item or question")}</td><td>new: “Item 1”</td><td>Text of the item. The kiosk numbers it (“1. …”).</td></tr>
  <tr><td>{ui("Correct")}</td><td>{ui("—")}</td><td>Quiz only: {ui("Yes")} or {ui("No")} as the correct answer. With “—” the item does not count toward the score.</td></tr>
  <tr><td>{ui("Variable — optional")}</td><td>empty</td><td>Stores the answer of this item.</td></tr>
  <tr><td>{ui("Offer “N/A”")}</td><td>on</td><td>Adds the button {ui("N/A")} next to {ui("Yes")} and {ui("No")}.</td></tr>
  <tr><td>{ui("Require a comment on “No”")}</td><td>off</td><td>On “No” the comment is mandatory. Without the requirement the field stays optional.</td></tr>
  <tr><td>{ui("Require a photo on “No”")}</td><td>off</td><td>On “No” at least one photo is mandatory.</td></tr>
  <tr><td>{ui("Document name of the photos")}</td><td>empty</td><td>Only visible with the photo requirement. <b>Without a name the app does not save the photos.</b></td></tr>
  <tr><td>{ui("Passed from n correct answers")}</td><td>0</td><td>Quiz only, 0 up to the number of items.</td></tr>
  <tr><td>{ui("Variable for the score")}</td><td>empty</td><td>Quiz only. Number of correct answers.</td></tr>
  <tr><td>{ui("Variable for the number of “No”")}</td><td>empty (new: “Defects”)</td><td>Counts all answers “No”.</td></tr>
  <tr><td>{ui("Variable “passed” (Yes/No)")}</td><td>empty (new: “Passed”)</td><td>“Ja” or “Nein”.</td></tr>
  <tr><td>{ui("Table of all answers — optional")}</td><td>empty</td><td>Table with the columns <code>Punkt</code>, <code>Antwort</code> and <code>Kommentar</code>, one row per item.</td></tr>
</table>
<h4>Behavior in the kiosk</h4>
<ul>
  <li>Every item has the buttons {ui("Yes")} (green), {ui("No")} (red) and, if offered, {ui("N/A")} (grey). {ui("Next")} becomes active once every item is answered. An item cannot be deselected, only switched.</li>
  <li>On “No” a comment field appears: “Comment (required)” or “Comment (optional)”. With the photo requirement, {ui("Take photo")} is added.</li>
  <li>The kiosk shows no evaluation. Even in the quiz, the visitor does not learn which answers were correct. The result is only in the variables. Build feedback with {ui("If/Else")} and {ui("About")}.</li>
  <li><b>Stored values:</b> The answers are always stored as “Ja”, “Nein” and “entfällt” in the variables, even in an English app and with translated buttons. Conditions compare with exactly these words (upper and lower case do not matter).</li>
  <li><b>Calculation:</b> Number of “No” = all items with “No”. Score = items whose answer equals the correct answer; “entfällt” is never correct. In a quiz, “passed” applies when the score reaches the limit, otherwise when there is no “No”. If the limit is above the number of items with a correct answer, passing is impossible.</li>
  <li><b>Table:</b> The column names are fixed German. The column <code>Punkt</code> contains the base text of the item, not the translation.</li>
  <li><b>Photos:</b> The photos of all items become one PDF in the order of the items. A photo that has been taken cannot be removed on this screen. If the visitor then switches the item to “Yes”, the photo stays in the PDF anyway. A comment also stays and appears in the table.</li>
  <li>A checklist without items can be completed at once with {ui("Next")}.</li>
  <li>After {ui("Back")}, the screen starts without answers.</li>
</ul>
<p>Example safety instruction: quiz with three questions, correct answers “No”, “Yes”, “Yes”, {ui("Offer “N/A”")} off, pass mark 3, variables <code>Score</code> and <code>Passed</code>. Then {ui("If/Else")} checks: <code>Passed</code> is equal to “Nein” → {ui("About")} “Unfortunately not passed” and {ui("Back to")} the instruction (at most 2 times), then {ui("End")} with abort. Example goods receipt: three items, comment and photo on “No”, document name “Defect photos”, variable <code>Defects</code>.</p>
</details>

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

<details id="b-positions-detail"><summary>Positions: all settings and behavior in the kiosk</summary>
<table>
  <tr><th>Setting</th><th>Default</th><th>Effect</th></tr>
  <tr><td>{ui("Title")}, {ui("Note — optional")}</td><td>empty (new: “Positions”)</td><td>Heading and text.</td></tr>
  <tr><td>{ui("Entry")}</td><td>{ui("Enter actual quantity")}</td><td>One quantity per row ({ui("Enter actual quantity")}) or one switch ({ui("Check off")}).</td></tr>
  <tr><td>{ui("Table variable — e.g. from “Look up” (all matching rows)")}</td><td>empty</td><td>Name of a table (or list) from an earlier block. <code>{{var:Name}}</code> is also allowed. If set, the fixed positions no longer apply.</td></tr>
  <tr><td>{ui("Or fixed positions — one per line")}</td><td>empty</td><td>Only without a table variable. Empty lines are dropped.</td></tr>
  <tr><td>{ui("Column with the description")}</td><td>empty</td><td>Only visible with a table variable. Column of the table with the row text. Without an entry, or if the column is missing, the app takes some value of the row; its order is not defined. Always enter a column.</td></tr>
  <tr><td>{ui("Column with the target quantity — optional")}</td><td>empty</td><td>Only visible with a table variable. Column with the target quantity. Without a target there are no deviations in quantity mode.</td></tr>
  <tr><td>{ui("Unit — optional")}</td><td>empty</td><td>Appears after target and total in the kiosk (for example “pcs”), not in the table.</td></tr>
  <tr><td>{ui("Prefill actual with target")}</td><td>on</td><td>Quantity mode only. Enters the target quantity as the actual quantity; the visitor only changes deviations.</td></tr>
  <tr><td>{ui("Require a comment")}</td><td>on</td><td>On a deviation a reason is mandatory (“Reason for the deviation (required)”). Otherwise it is optional.</td></tr>
  <tr><td>{ui("Require a photo")}</td><td>off</td><td>On a deviation at least one photo is mandatory.</td></tr>
  <tr><td>{ui("Document name of the photos")}</td><td>empty</td><td>Only visible with the photo requirement. <b>Without a name the app does not save the photos.</b></td></tr>
  <tr><td>{ui("Table with all positions — optional")}</td><td>empty (new: “Positions”)</td><td>Result table: all columns of the source plus <code>Ist</code>, <code>Abweichung</code> and <code>Kommentar</code>. With fixed positions the first column is called <code>Position</code>.</td></tr>
  <tr><td>{ui("Variable for the total")}</td><td>empty (new: “Total”)</td><td>Sum of the actual quantities; in check mode the number of checked rows.</td></tr>
  <tr><td>{ui("Variable for the total deviation in %")}</td><td>empty</td><td>Total deviation in percent, one decimal place.</td></tr>
  <tr><td>{ui("Variable for the number of deviating positions")}</td><td>empty</td><td>Number of rows with a deviation.</td></tr>
</table>
<h4>Behavior in the kiosk</h4>
<ul>
  <li><b>Rows:</b> Each row shows the description, below it “Target: n unit” if a target is known, and on the right the input field or the switch. If the table is empty or the variable is not set, “No positions available.” appears and {ui("Next")} is still possible. There is no fallback to fixed positions.</li>
  <li><b>Quantity mode:</b> Every row needs a number, even without a target; otherwise {ui("Next")} stays locked. The field opens the numeric keyboard with a decimal sign. The app reads “1,5” and “1.5” as 1.5. With a comma, dots count as thousands separators (“1.234,5” = 1234.5); “1.234” without a comma counts as 1.234. A target that is not a number gives no deviation.</li>
  <li><b>Deviation (quantity mode):</b> The actual quantity differs from the target quantity. The row gets an orange border and the field “Reason for the deviation”, with the photo requirement also {ui("Take photo")}.</li>
  <li><b>Check mode:</b> All switches start off. An unchecked row is a deviation and, if set, requires a reason. Prefilling does not apply here. “Ist” becomes “Ja” or “Nein” in the table.</li>
  <li><b>Display:</b> Below the rows is the running total (“Total: 17 pcs”, in check mode “Checked: 3 of 5”) and, if a target is known, “Deviation: x %”.</li>
  <li><b>Total deviation:</b> The sum of the amounts |actual − target| divided by the sum of the target quantities times 100, only over rows with a target. More than expected therefore counts like less. Without a target the variable stays empty. In check mode a checked row counts as actual = target, an unchecked one as 0.</li>
  <li><b>Number format of the results:</b> Whole numbers without decimals, otherwise up to two (total) or one (percent). If a target or an entry contains a comma, the app writes the result with a comma, otherwise with a dot.</li>
  <li><b>Photos:</b> As with the checklist: not removable, and in the PDF even if the deviation is later cancelled.</li>
  <li>After {ui("Back")}, the screen starts over, with the prefilling.</li>
</ul>
<p>Example check a delivery: {ui("Look up")} returns all rows of a delivery as the table <code>Delivery</code> with the columns “Description” and “Quantity”. Positions: table variable <code>Delivery</code>, description “Description”, target “Quantity”, unit “pcs”, variables <code>Total</code> and <code>DeviationPercent</code>. Then {ui("If/Else")} sends a mail to dispatch for “DeviationPercent greater than 5”.</p>
</details>

<h3 id="b-if">{ui("If/Else")}</h3>
<p>Branches depending on captured values. Each case has a label (optional), one or more conditions and its own path. The first matching case runs, otherwise the
{ui("Else")} path.</p>
<ul>
  <li>Condition: a variable, a comparison and a value. Comparisons: {ui("equals")}, {ui("does not equal")}, {ui("contains")}, {ui("does not contain")}, {ui("is empty")}, {ui("is filled in")}, {ui("greater than")}, {ui("greater than or equal to")}, {ui("less than")}, {ui("less than or equal to")}.</li>
  <li>{ui("Compare with another variable")}: the comparison value is then a second variable.</li>
  <li>With several conditions: {ui("All must match")} or {ui("Any one is enough")}.</li>
  <li>Numbers (including decimal commas) and dates are compared as such. For multiple selection, “contains” checks whether the answer was chosen.</li>
</ul>

<details id="d-if"><summary>If/Else: all settings and edge cases</summary>
<table>
  <tr><th>Setting</th><th>Default</th><th>Effect</th></tr>
  <tr><td>Label — optional</td><td>empty</td><td>Display only, in the editor.</td></tr>
  <tr><td>Case</td><td>one case for new blocks</td><td>Each case has conditions and its own path. {ui("Add case")} and {ui("Remove case")} change the number. The first matching case runs, the others are not checked.</td></tr>
  <tr><td>Combination</td><td>All must match</td><td>{ui("All must match")} or {ui("Any one is enough")}. The choice appears only when a case has more than one condition.</td></tr>
  <tr><td>Condition</td><td>variable, comparison, value</td><td>You pick the comparison (for example {ui("equals")}) from a list. With {ui("Compare with another variable")} the right-hand side is the value of a second variable. {ui("is empty")} and {ui("is filled in")} need no value.</td></tr>
  <tr><td>Else</td><td>always present</td><td>Runs if no case matches.</td></tr>
</table>
<p>How values are compared:</p>
<ul>
  <li><b>equals / does not equal:</b> Compared as text, ignoring spaces at the edges and upper/lower case. “5” and “5.0” are therefore <b>not</b> equal.</li>
  <li><b>Empty and missing variables:</b> A variable that does not exist (yet) counts as empty. {ui("equals")} with an empty value then matches. Conditions with no variable chosen are ignored. A case with no condition that has a variable never matches.</li>
  <li><b>Lists:</b> A multi-select is {ui("equal")} only if exactly one entry is selected. Use {ui("contains")} to check whether an entry was selected.</li>
  <li><b>contains / does not contain:</b> For text, a case-insensitive search for part of the text. For a list, one entry must match exactly; for a table, one value in any column of a row. If the search value is empty, {ui("contains")} is false for text and tables and {ui("does not contain")} is true. A variable that does not exist contains nothing.</li>
  <li><b>greater / less (also {ui("or equal")}):</b> Works only with numbers or dates, otherwise the condition is false, with no error message. Numbers: if a comma appears, dots are thousands separators; without a comma the dot is a decimal point. Dates: <code>dd.MM.yyyy</code>, <code>yyyy-MM-dd</code> or ISO with time.</li>
  <li><b>is empty / is filled in:</b> For text, checks whether anything is left after trimming spaces. A list or table with no entries is empty.</li>
</ul>
<p>The paths merge again automatically after the block. Paths inside paths are possible up to three levels deep. Older or imported flows can be deeper.</p>
</details>

<h3 id="b-repeat">{ui("Repeat")}</h3>
<p>The blocks in the {ui("Each pass")} path run several times. The kiosk shows e.g. “2 of 5”.</p>
<ul>
  <li>{ui("Add more?")}: after each pass a question appears (e.g. “Add another person?”). At most 1 to 200 passes (default 20).</li>
  <li>{ui("For each item")}: the path runs for each entry of a list or table, e.g. from a multiple selection. A variable holds the current entry (default “Eintrag”).</li>
  <li>{ui("n times")}: a fixed number or <code>{{var:Count}}</code> (default 1).</li>
  <li>A variable for the number of the pass (default “Nr”).</li>
  <li>Optionally a table name: each pass becomes a row with the values of the blocks in the loop. Documents from the loop are collected per name: {ui("Merge")} takes all of them, {ui("Send")} sends each one separately (numbered).</li>
</ul>

<details id="d-repeat"><summary>Repeat: all settings and edge cases</summary>
<table>
  <tr><th>Setting</th><th>Default</th><th>Effect</th></tr>
  <tr><td>Passes</td><td>Add more?</td><td>Three kinds: <b>Add more?</b>, <b>For each item</b>, <b>n times</b>.</td></tr>
  <tr><td>At most … passes</td><td>20 (adjustable 1 to 200)</td><td>Upper limit for {ui("Add more?")}.</td></tr>
  <tr><td>Question after each pass</td><td>{ui("Add more?")} for new blocks</td><td>Only for {ui("Add more?")}. Appears after each pass with {ui("Yes, add more")} and {ui("No, continue")} and shows {ui("Recorded so far: n")}. If the field is empty, the kiosk asks {ui("Add more?")}.</td></tr>
  <tr><td>List or table</td><td>empty</td><td>Only for {ui("For each item")}: the variable whose entries or rows are looped over.</td></tr>
  <tr><td>Count</td><td>1</td><td>Only for {ui("n times")}: a number or, for example, <code>{{var:Anzahl}}</code>.</td></tr>
  <tr><td>Variable for the current item</td><td>Eintrag</td><td>Only for {ui("For each item")}. The default name stays “Eintrag”, also in the English interface. You can change it.</td></tr>
  <tr><td>Variable for the pass number</td><td>Nr</td><td>Set again at the start of every pass. The default name stays “Nr”.</td></tr>
  <tr><td>Table with the values of all passes — optional</td><td>“Entries” for new blocks</td><td>Name of the table variable. Leave empty if you need no table.</td></tr>
</table>
<p>Behavior:</p>
<ul>
  <li><b>The first pass always runs</b> (for {ui("Add more?")}). The question comes only afterwards. At the upper limit the loop ends without a question.</li>
  <li><b>n times:</b> The number comes from a value or a variable. Decimals are truncated (2.7 gives 2). Negative or non-numeric values give 0 passes.</li>
  <li><b>For each item:</b> For a table, an item is a row (its values, sorted by column name and separated by commas); a text is split at commas. With 0 passes or an empty list the loop is skipped. The table is then empty.</li>
  <li><b>Progress:</b> The kiosk shows “2 of 5”, or {ui("Entry 3")} when the length is open.</li>
  <li><b>Variables inside the loop body</b> are cleared at the start of every pass (exceptions: the table and the result of {ui("Increase counter")}). After the loop, the values of the <b>last</b> pass remain.</li>
  <li><b>Table:</b> Created fresh on entry. Each row holds the number, for {ui("For each item")} the item, and all body variables that have a value.</li>
  <li><b>Documents from the body</b> are collected per pass and numbered when sent (“Name 1”, “Name 2” …). With only one document the name stays without a number.</li>
</ul>
</details>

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

<details id="d-calculate"><summary>Calculate: all operations and edge cases</summary>
<p>Every block has a <b>result variable</b>. Without it nothing happens. The result is always text. Cases that cannot be computed (division by 0, no valid date) give an <b>empty</b> result, not an error.</p>
<table>
  <tr><th>Operation</th><th>Inputs A / B</th><th>Result</th></tr>
  <tr><td>Add, Subtract, Multiply, Divide</td><td>two numbers</td><td>Number, rounded to the decimal places (no trailing zeros).</td></tr>
  <tr><td>Percent of</td><td>A = base value, B = percentage</td><td>Number (base × percentage ÷ 100).</td></tr>
  <tr><td>Round</td><td>A</td><td>Number with <b>exactly</b> the set number of decimal places.</td></tr>
  <tr><td>Increase counter</td><td>A = variable name, B = step (empty = 1)</td><td>Variable plus step. If the step is not a number, 1 is used. A missing variable starts at 0. If the block is inside a loop, the counter keeps going across the passes.</td></tr>
  <tr><td>Sum / Minimum / Maximum / Average of a column</td><td>table and column</td><td>Non-numbers are ignored. Sum with no numbers = “0”; minimum, maximum and average with no numbers = empty.</td></tr>
  <tr><td>Number of rows</td><td>table</td><td>Row count.</td></tr>
  <tr><td>Date plus days</td><td>date, days (may be negative)</td><td>The new date, as DD.MM.YYYY if the input was written that way, otherwise as YYYY-MM-DD. Decimal days are truncated.</td></tr>
  <tr><td>Days between two dates</td><td>A, B</td><td>B minus A, can be negative.</td></tr>
  <tr><td>Working days between two dates</td><td>A, B</td><td>Monday to Friday, start date not counted, end date counted, <b>no</b> public holidays.</td></tr>
  <tr><td>Age in years</td><td>birth date, reference date</td><td>Full years, never negative. Empty or invalid reference date = today.</td></tr>
  <tr><td>Compose text</td><td>text A with placeholders</td><td>The resolved text.</td></tr>
  <tr><td>Mapping (value table)</td><td>value</td><td>First matching row, case-insensitive. No match: value from {ui("If no match")}. The mapped value is not resolved as a placeholder.</td></tr>
</table>
<p>Settings: <b>Decimal places</b> 0 to 6, default 2. The field appears only for number and table calculations. If A or B contains a comma (for tables: one value of the column), the result is written with a comma too. Date formats: <code>dd.MM.yyyy</code>, <code>yyyy-MM-dd</code>, <code>d.M.yyyy</code>, ISO and <code>yyyy-MM-dd HH:mm</code>. A list acts as a column, a single text as one row.</p>
</details>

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

<details id="d-lookup"><summary>Look up: edge cases</summary>
<p>All settings are on the <a href="data-lists.html">data lists</a> page. In addition:</p>
<ul>
  <li>The <b>search value</b> supports placeholders. An empty search value finds nothing. A row matches if the column contains exactly the search value, ignoring upper/lower case and spaces at the edges. There are no partial matches.</li>
  <li>A list that does not exist counts as {ui("Not found")}.</li>
  <li><b>First matching row:</b> one variable <code>Prefix.Column</code> is created per column. Without a name of your own, the prefix is the name of the list. On {ui("Not found")} these variables are deleted.</li>
  <li><b>All matching rows (table):</b> The result is a table variable with the chosen name (without a name: the name of the list).</li>
  <li><b>SharePoint list (online):</b> The server filters by column and value. You get 1 row (single mode) or at most 500 rows (table mode). If the list cannot be reached, {ui("List not reachable")} appears with {ui("Try again")} and {ui("Continue without list")}. {ui("Continue without list")} acts like {ui("Not found")}.</li>
  <li><b>Online lists:</b> A result that is already loaded is reused for the <b>same</b> search value. After a restart it is loaded afresh.</li>
</ul>
</details>

<h3 id="b-back">{ui("Back to")}</h3>
<p>Jumps back to an earlier screen of the flow, e.g. to scan again or to repeat a quiz. You choose the target among the earlier
screens. {ui("At most n×")} limits the attempts (1 to 20, default 3). With 0 it is {ui("Any number of times")}.
When the attempts are used up, the path {ui("When no attempts are left")} runs, e.g. with a notice and a cancellation.</p>

<details id="d-back"><summary>Back to: attempts, variables and fallback path</summary>
<table>
  <tr><th>Setting</th><th>Default</th><th>Effect</th></tr>
  <tr><td>Target</td><td>none (required)</td><td>A screen block <b>before</b> the jump.</td></tr>
  <tr><td>Any number of times / At most n×</td><td>At most 3×</td><td>Adjustable from 0 to 20. The counter is per block. 0 or {ui("Any number of times")} means unlimited.</td></tr>
  <tr><td>When no attempts are left</td><td>continue after the block</td><td>Fallback path if the attempts are used up or the target is missing.</td></tr>
</table>
<ul>
  <li>Variables are kept on the jump and are <b>prefilled</b> on the target screen.</li>
  <li>If a document is captured again, it replaces the old document of the same name.</li>
  <li>If the process reaches {ui("Send")} a second time, a further shipment is created. Place {ui("Back to")} <b>before</b> {ui("Send")}.</li>
  <li>The attempt counter belongs to the {ui("Back")} history: if someone goes back past the block in the kiosk, the counter is reset with it.</li>
  <li>If there is no screen between the target and {ui("Back to")} and the attempts are unlimited, the app stops after 10,000 steps and shows the message {ui("The flow cannot continue (endless loop). Please contact the staff.")}</li>
</ul>
</details>

<h3 id="b-pause">{ui("Pause point")}</h3>
<p>Saves the process. Another person continues it later. More under <a href="#pause">Pause and resume</a>.</p>
<ul>
  <li>{ui("Title in “Open processes”")}, e.g. “Waiting for approval”, and a text on the screen.</li>
  <li>{ui("Send previous shipments now as an interim result")}: a later send to the same destination replaces the interim result (setting “Overwrite”).</li>
  <li>{ui("Resume only with admin PIN")}.</li>
  <li>{ui("Can also be continued on other iPads")}: see <a href="#pause">Pause and resume</a>.</li>
</ul>

<details id="d-pause"><summary>Pause point: settings, interim result and resuming</summary>
<table>
  <tr><th>Setting</th><th>Default</th><th>Effect</th></tr>
  <tr><td>Title in {ui("Open processes")}</td><td>{ui("Waiting to resume")} for new blocks</td><td>Supports variables. The open process appears on the start screen under {ui("Continue document")}. The tile is called {ui("value of the first set variable – title")}.</td></tr>
  <tr><td>Text on the screen</td><td>empty</td><td>Shown on the {ui("Saved")} screen.</td></tr>
  <tr><td>Send previous shipments now as an interim result</td><td>off</td><td>See below.</td></tr>
  <tr><td>Resume only with admin PIN</td><td>off</td><td>The kiosk asks for the PIN when the process is opened. {ui("Cancel")} returns to the start.</td></tr>
  <tr><td>Can also be continued on other iPads</td><td>off</td><td>Max tier only. The device also needs a synchronization source and the fleet key. The process is stored encrypted in the sync folder. The sync runs roughly once a minute.</td></tr>
</table>
<p>Behavior:</p>
<ul>
  <li>After the pause point there is <b>no {ui("Back")}</b> across it.</li>
  <li><b>With interim result</b>, the shipments collected so far go into the queue immediately and are not sent again at the end. <b>Without</b> the switch they stay in the process and go out at {ui("End")}. If queuing fails, {ui("The interim version could not be sent: …")} appears with the cause, and the process is saved anyway. Shipments not yet queued stay in the process and go out at {ui("End")}.</li>
  <li><b>Flow:</b> The {ui("Saved")} screen shows the status of the hand-over to other iPads and returns to the start after 8 seconds. A tap returns at once.</li>
  <li><b>Continuing on another iPad:</b> Whoever opens the process takes it over. If two people collide, the message {ui("This process is already being continued on")} with the device name appears. If you leave without reaching a new pause point, it is released again. {ui("End")} closes it for all devices. There is no real-time lock.</li>
  <li>A saved process <b>never expires</b>. Processes of deactivated flows are hidden, those of deleted flows are removed.</li>
  <li>{ui("Delete run")} on the start screen also discards interim shipments of this process that have not been delivered yet. A delivery that is already running is not affected.</li>
  <li>As long as open processes of this flow exist, the kiosk does not open the flow automatically but shows the start screen. This also applies without an open process if the pause point can be continued on other iPads and Max is active.</li>
</ul>
</details>

<h3 id="b-end">{ui("End")}</h3>
<p>Ends the flow at this point.</p>
<ul>
  <li>{ui("Cancel (send nothing)")}: discards all collected shipments. Without this option the flow completes.</li>
  <li>{ui("Text on the completion screen")}.</li>
  <li>“Back to start after n s”: 5 to 120 seconds in steps of 5 (default 5 s).</li>
</ul>
<p>If the flow ends without this block, it counts as completed at the end of the list. Sending happens at “End”.</p>

<details id="d-end"><summary>End: cancel, message and time</summary>
<table>
  <tr><th>Setting</th><th>Default</th><th>Effect</th></tr>
  <tr><td>Text on the completion screen</td><td>empty</td><td>Supports <code>{{var:…}}</code>.</td></tr>
  <tr><td>Cancel (send nothing)</td><td>off</td><td>Discards the collected shipments. The screen shows {ui("Process ended")} instead of {ui("Thank you!")}.</td></tr>
  <tr><td>Back to start after … s</td><td>5 s (0 to 120 in steps of 5)</td><td>0 behaves like 5 seconds.</td></tr>
</table>
<ul>
  <li>{ui("Cancel")} does <b>not</b> take back shipments that {ui("Send immediately")} has already queued.</li>
  <li>An {ui("End")} in one path ends the <b>whole</b> process. The editor marks following blocks in the same list with {ui("Block is never reached")}.</li>
  <li>Without an {ui("End")} the process counts as complete at the end of the list.</li>
  <li>On completion the shipments are queued locally, which works offline. The completion screen then says {ui("Your documents are being submitted.")} (online) or {ui("Your documents have been saved and will be transferred once the server is reachable again.")} (offline), if something was sent. If queuing fails, {ui("Submitting failed: …")} appears with the cause and {ui("Try again")}. Afterwards the process folder is deleted.</li>
</ul>
</details>

<h3 id="b-merge">{ui("Merge")}</h3>
<p>Combines several documents into one PDF. You choose the documents with {ui("Add document")} and put them in the order you want.
{ui("Name of the result")} is the name of the new document (default “Complete document”), which e.g. {ui("Send")} then uses.
A document that did not arise in the process (for example because another path ran) is skipped.</p>

<details id="d-merge"><summary>Merge: edge cases</summary>
<ul>
  <li>For a new block the name of the result is preset to {ui("Complete document")} ({ui("Gesamtdokument")} in the German interface).</li>
  <li>Missing sources are skipped. Sources from a loop come in complete and in order.</li>
  <li>Without a result name or without parts nothing happens.</li>
  <li>An existing document with the same name is replaced.</li>
</ul>
</details>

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

<details id="d-split"><summary>Split pages: page specifications and edge cases</summary>
<p>Each part has a <b>page specification</b> (field {ui("Pages")}) and a <b>name</b> (field {ui("Name of the part")}). Two parts are preset when the block is added: {ui("Page 1")} with page <code>1</code> and {ui("Remaining pages")} with <code>2-</code>. A new part starts with page <code>1</code> and no name.</p>
<ul>
  <li>Parts without a name are skipped. If a specification matches no page, <b>no</b> document is created, with no error message.</li>
  <li>From a loop list only the <b>first</b> document is split.</li>
  <li>The order of the specification is kept (“3,1” gives page 3, then 1). Duplicate pages are dropped, pages outside the document are ignored, “5-2” is skipped.</li>
  <li>More notations: <code>2-</code> or “from 2” (to the end), <code>-1</code> or “last”, <code>-2</code> or {ui("second last")}, “all”, {ui("to 3")}. Variables are allowed in the specification.</li>
</ul>
</details>

<h3 id="b-report">{ui("Create report")}</h3>
<p>Creates a PDF from captured values, tables and images, e.g. an attendee list, a receipt, a defect list or a visitor badge.</p>
<ul>
  <li>{ui("Heading — with {var:…}")}, {ui("Introduction — optional")}, {ui("Footer — optional")} and {ui("Document name")} (default “Report”).</li>
  <li>{ui("Values")}: choose which variables appear. Nothing chosen = all captured values in the order of the flow.</li>
  <li>{ui("Tables")}: choose tables, e.g. from {ui("Repeat")}, {ui("Checklist / Quiz")}, {ui("Positions")} or {ui("Look up")} (all matching rows).</li>
  <li>{ui("Images")}: choose documents whose photos or signatures go into the report as images. For documents from a loop, all entries are included.</li>
</ul>

<details id="d-report"><summary>Create report: layout and edge cases</summary>
<p>The report is an A4 portrait PDF in this order. For a new block, heading and document name are preset to {ui("Report")}. If the document name is empty, the document is called {ui("Report")} ({ui("Bericht")} in the German interface).</p>
<ol>
  <li>Heading (bold), date and time (in the process language, otherwise the app language)</li>
  <li>Introduction (optional)</li>
  <li><b>Values</b> as a two-column list (label, value)</li>
  <li><b>Tables</b> as a grid (title = label, columns alphabetical by key)</li>
  <li><b>Images</b>, two per row, at most 200 pt high, caption = document name (in loops {ui("Name n")})</li>
  <li>Footer (optional)</li>
</ol>
<ul>
  <li>Heading, introduction and footer are translatable and support <code>{{var:…}}</code>.</li>
  <li><b>Without your own selection</b> all captured values appear in flow order, including fields from PDF forms, but no tables. You always pick tables and images individually. Labels come from the field label or the choice title, otherwise it is the variable name.</li>
  <li>Empty values do not appear. Tables without rows are left out.</li>
  <li>The report's own document name is not available in the image selection.</li>
</ul>
</details>

<h3 id="b-fill-template">{ui("Fill template")}</h3>
<p>Fills a fillable PDF in the background, without a screen of its own, from the captured values. The result is a flattened PDF, e.g. an archive version next to the guest version. You pick the PDF file when you insert the block. Then you set the document name.</p>
<ul>
  <li>Fields: if variable and PDF field have the same name, the app fills the field automatically. Map other fields with <code>{{var:Name}}</code>. Checkboxes take “Ja” or “Nein”.</li>
  <li>Signatures from a {ui("Signature")} block can go into a field as an image.</li>
  <li>Table rows (e.g. from {ui("Repeat")} or {ui("Positions")}) fill numbered fields: column “Quantity”, row 2 → field <code>Quantity_2</code> or <code>Quantity2</code>.</li>
  <li>{ui("Template per value")}: with {ui("Choose template by")} you pick a different PDF per {ui("Language of the process")} or per value of a variable. If no value matches, the main template applies.</li>
</ul>

<details id="d-template"><summary>Fill template: sources, variants, edge cases</summary>
<ul>
  <li><b>Document name:</b> When you choose the PDF, its file name without {ui(".pdf")} is entered. You can change it. If the field stays empty, the document is called {ui("Template")}.</li>
  <li>Without a readable template no document is created. {ui("Send")} skips it.</li>
  <li><b>Template per value:</b> The value (a variable or the process language) is compared ignoring edge spaces and case. Only variants with a stored PDF count, otherwise the main template is used.</li>
  <li><b>Order of sources</b> (later ones override earlier ones): table rows, same-named variable (exact field name), your own mapping (an empty result clears the field). For text fields still empty afterwards, the app applies presets taken over from the template when the PDF was chosen (for example “today” for date fields). Details: <a href="variables.html">Variables</a>.</li>
  <li>The result is a <b>flattened</b> PDF, fields are no longer editable.</li>
  <li><b>Signature:</b> Inserted only if the field exists and a saved signature is available.</li>
  <li><b>Table rows:</b> Choose a table under {ui("Table rows")}. Numbered fields are named <code>Column_n</code>, <code>Column</code> directly followed by n (for example <code>Menge2</code>), or <code>Column n</code> (n = row number, starting at 1), for example <code>Menge_2</code>.</li>
</ul>
</details>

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

<details id="d-send"><summary>Send: settings and edge cases</summary>
<table>
  <tr><th>Setting</th><th>Default</th><th>Effect</th></tr>
  <tr><td>Documents</td><td>none selected</td><td>Which documents to send. Without a document only the values go out (see below). If the app creates the block itself, the most recently created document is preselected.</td></tr>
  <tr><td>Delivery destinations</td><td>none for a new block</td><td>You create the destinations in this block. Without a destination the flow cannot be activated (unless there is another delivery route). All destinations of a block apply to all its documents.</td></tr>
  <tr><td>As individual images (JPEG per page)</td><td>off</td><td>Appears only once a document is selected. Each page becomes a JPEG (quality 0.85, at most 2000 pixels), the files are numbered.</td></tr>
  <tr><td>Tables as CSV</td><td>off</td><td>Each ticked table variable becomes a CSV file for all destinations. <code>{{stepName}}</code> then stands for the table name, the extension is corrected to {ui(".csv")}. Excel format with semicolon and UTF-8 BOM. Missing or non-table variables are skipped.</td></tr>
  <tr><td>Additional recipients as blind copy (BCC) — optional</td><td>empty</td><td>Supports placeholders such as <code>{{var:E-Mail}}</code>. Separated by comma, semicolon or whitespace. Only entries with {ui("@")} and {ui(".")} count. Works only for SMTP and Graph mail.</td></tr>
  <tr><td>Write SharePoint list row</td><td>off</td><td>Needs a list export with column mapping in the workflow. One separate {ui("List item")} job per row.</td></tr>
  <tr><td>Per row of the table</td><td>{ui("— (one row)")}</td><td>With a table: one list row per table row, table values override same-named variables, empty rows are dropped. If the chosen variable is not a table, no list row is created.</td></tr>
  <tr><td>Update existing row</td><td>{ui("— (always a new row)")}</td><td>Appears once the list and columns are set. With a key column, the row with the same value is updated instead of appended.</td></tr>
  <tr><td>Send immediately</td><td>off</td><td>See {ui("Sending, offline and queue")}.</td></tr>
</table>
<p>Behavior:</p>
<ul>
  <li><b>Each time</b> the block is reached it creates its own shipment. If a chosen document is missing, no delivery is created for it. If there are neither deliveries nor list rows, nothing is created.</li>
  <li><b>Without a document:</b> webhook destinations send an event (<code>flow.send</code> with workflow, run ID, timestamp and values), email destinations an email without attachment. Other destinations have no effect without a document.</li>
  <li>If there are several documents under one document name (for example from a loop), they are numbered (“Name 1”, “Name 2”). If a variable in the path or file name is empty, the app appends a unique suffix to the file name. {ui(".pdf")} is added. An empty file name uses the workflow name. More: <a href="connections.html">Connections</a>.</li>
  <li>With {ui("Overwrite")} the names are fixed when the block is reached, per connection, document, path and file name template, extension and loop pass. A later send of the same document to the same connection then uses the same path and file name. This way the completion replaces an interim result.</li>
  <li>A new job replaces older jobs of the same process that are <b>not yet delivered</b> if all their open parts go to the same connection with the same path and file name. A job that is already running is not cancelled. Sends without a document (values, email without attachment) and list rows replace nothing.</li>
</ul>
</details>

<h2 id="examples-screens">Screens in examples</h2>
<p>The ready-made templates ({ui("Flow from template …")}) show how the screens can be combined. The tables list the blocks in the order of the kiosk.</p>

<h3>Visitor registration (multilingual)</h3>
<table>
  <tr><th>Step</th><th>Block</th><th>Settings</th><th>Result</th></tr>
  <tr><td>1</td><td>{ui("Selection")}</td><td>Language choice with “Deutsch”, “English”, “Türkçe” and flags, {ui("Use as language of the process")} on, language codes <code>de</code>, <code>en</code>, <code>tr</code></td><td>Variable <code>Sprache</code>, all following texts in the chosen language</td></tr>
  <tr><td>2</td><td>{ui("Input")}</td><td>Name (required), company (optional), host (required)</td><td>Variables <code>Name</code>, <code>Firma</code>, <code>Gastgeber</code></td></tr>
  <tr><td>3</td><td>{ui("About")}</td><td>Appearance {ui("Warning")}, {ui("Require confirmation")} on</td><td>The visitor confirms the safety instructions</td></tr>
  <tr><td>4</td><td>{ui("Signature")}</td><td>Role “Visitor”, variable <code>Unterschrieben</code></td><td>Signature page “Unterschrift”</td></tr>
</table>
<p>After that, {ui("Create report")} produces the visitor badge and {ui("Merge")} one PDF, which {ui("Send")} delivers. The {ui("End")} shows a welcome and returns to the start after 10 seconds. (The names of variables and documents in this template are created in the app language; here they are shown as in a German app.)</p>

<h3>Goods receipt with inspection</h3>
<table>
  <tr><th>Step</th><th>Block</th><th>Settings</th><th>Result</th></tr>
  <tr><td>1</td><td>{ui("Scan document")}</td><td>Document name “Delivery note”, at most 3 scan attempts, variable <code>NotRecognized</code></td><td>PDF “Delivery note”; after 3 rejections the flow continues without a document and <code>NotRecognized</code> = “Ja”</td></tr>
  <tr><td>2</td><td>{ui("Checklist / Quiz")}</td><td>“Packaging undamaged”, “Quantity correct”, “Labels legible”; comment and photo on “No”; document name “Defect photos”</td><td>Variable <code>Defects</code>, PDF “Defect photos”</td></tr>
  <tr><td>3</td><td>{ui("Signature")}</td><td>Statement “Goods accepted.”, role “Driver”</td><td>Signature page</td></tr>
</table>
<p>{ui("Merge")} combines delivery note, defect photos and signature into one PDF “Goods receipt”, {ui("Send")} delivers it.</p>

<h3>Safety instruction with quiz</h3>
<table>
  <tr><th>Step</th><th>Block</th><th>Settings</th><th>Result</th></tr>
  <tr><td>1</td><td>{ui("Input")}</td><td>Field “Name”</td><td>Variable <code>Name</code></td></tr>
  <tr><td>2</td><td>{ui("About")}</td><td>Appearance {ui("Note")}, {ui("Require confirmation")} on</td><td>The visitor confirms the instruction</td></tr>
  <tr><td>3</td><td>{ui("Checklist / Quiz")}</td><td>Quiz with 3 questions, “N/A” off, pass mark 3</td><td>Variables <code>Score</code>, <code>Passed</code></td></tr>
  <tr><td>4</td><td>{ui("Signature")}</td><td>Statement “I took part in the instruction.”, role “Participant”</td><td>Signature page</td></tr>
</table>
<p>Between quiz and signature, {ui("If/Else")} checks the variable <code>Passed</code>. On “Nein”, an {ui("About")} block shows “Unfortunately not passed”, {ui("Back to")} jumps back to the instruction at most twice, after that an {ui("End")} block ends the process with an abort.</p>

<h3>Damage and accident report</h3>
<table>
  <tr><th>Step</th><th>Block</th><th>Settings</th><th>Result</th></tr>
  <tr><td>1</td><td>{ui("Selection")}</td><td>“Property damage”, “Personal injury”, “Near miss” with icons, separate path per answer; on the path “Personal injury” an {ui("About")} block with appearance {ui("Emergency")} and confirmation</td><td>Variable <code>Art</code></td></tr>
  <tr><td>2</td><td>{ui("Input")}</td><td>Place (required), description (required), your name (optional)</td><td>Variables <code>Ort</code>, <code>Beschreibung</code>, <code>Name</code></td></tr>
  <tr><td>3</td><td>{ui("Photos")}</td><td>Document name “Photos”, 1 to 10 photos</td><td>PDF “Photos”</td></tr>
</table>
<p>{ui("Create report")} combines values and photos into one report; {ui("Send")} delivers it.</p>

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

<h2 id="order">Checking order and paths</h2>
<p>While editing, the editor checks the order and shows <b>hints</b> on the blocks. They warn but do not block (only when every {ui("Send")} with a destination sits too early, the flow cannot be activated, see below):</p>
<ul>
  <li>{ui("Back to")} jumps to a block that is no longer before it.</li>
  <li>A document or signature is created further down than where it is used.</li>
  <li>A variable is used before it is defined.</li>
  <li>Nothing is sent on a path.</li>
  <li>{ui("Block is never reached: an ‘End’ block stops the flow before it.")}</li>
</ul>
<p>A flow cannot be activated if: it has no blocks, there is no {ui("Send")} block, no {ui("Send")} block has a destination, every {ui("Send")} with a destination sits so early that it can send nothing, an email destination has no or an invalid recipient, or a mail fallback destination has no default recipient. Another delivery route (local copy, destinations on steps, list export with column mapping) lifts the checks about {ui("Send")}, not those about email destinations.</p>
<p>Variables apply <b>per process</b> and are visible on all paths (no scope). Case matters. A value is text, list or table. Details: <a href="variables.html">Variables</a>.</p>

<h2 id="kiosk-behavior">Back, cancel and inactivity in the kiosk</h2>
<ul>
  <li><b>Back</b> goes step by step: variables, language, documents, collected shipments, counters and loop state return to the earlier state.</li>
  <li><b>Without history (first screen):</b> If something was already captured, the kiosk asks {ui("Discard entries?")} (Discard or Cancel). If nothing was captured, it discards at once. A resumed open process, however, stays saved without asking.</li>
  <li>If the flow was opened automatically (the only active workflow) and there is no step back, {ui("Back")} is hidden.</li>
  <li><b>Inactivity:</b> The global setting applies (default 3 minutes, selectable 1 to 30, or {ui("No timeout (never reset)")}). When the time is up, the kiosk asks {ui("Are you still there?")} with {ui("Continue filling in")} and resets after 20 seconds.</li>
  <li><b>After the timeout:</b> A fresh process without a pause point is <b>not</b> resumed and is cleaned up after 24 hours. A process after a pause point is kept and opens on the screen last reached. An unconfirmed entry on that screen is lost.</li>
  <li>For each flow you can set your own {ui("Inactivity timeout")} of 1 to 60 minutes in the workflow settings under {ui("Kiosk behavior")}. At 0 the global setting applies. {ui("No timeout")} can only be chosen globally.</li>
</ul>

<h2 id="sending-offline">Sending, offline and queue</h2>
<ul>
  <li>All shipments are first placed in the queue <b>locally</b>. This works without a network. The completion page says {ui("Your documents are being submitted.")} or {ui("Your documents have been saved and will be transferred once the server is reachable again.")} depending on the online status. Retry rhythm: <a href="connections.html">Connections</a>.</li>
  <li><b>Send immediately:</b> The block queues its shipment as soon as it is reached, not only at the end. If that fails, the shipment stays in the collection for {ui("End")}. {ui("Back")} and {ui("Cancel")} do <b>not</b> take back a shipment already queued. In a test run it is only collected.</li>
  <li><b>Pause point with interim result:</b> Shipments up to there go out immediately, the rest at {ui("End")}.</li>
</ul>

<h2 id="change-while-open">Changing a flow while a process is open</h2>
<ul>
  <li>When a process starts, the current flow version is saved with it. An <b>open process continues on its old version</b>; new processes use the new one.</li>
  <li>If you deactivate or delete the workflow, the kiosk returns to the start when you close the admin area. Open processes of deactivated flows are hidden, those of deleted flows are removed.</li>
  <li>Connections are read <b>currently</b> at queuing time. A deleted connection appears as {ui("Unknown connector")}.</li>
</ul>

<h2 id="examples">Short examples</h2>
<p>All names and values are invented. Six flows in detail, step by step: <a href="examples.html">Example flows</a>.</p>
<p><b>1. Complaint with escalation (If/Else, Send)</b><br>
Form “Complaint” with a choice “Urgency”. <b>If</b> urgency equals “High”: <b>Send</b> to the destination “Team lead” (email). <b>Else</b>: <b>Send</b> to “Shared folder”. Then <b>End</b>. Both paths merge after the If/Else, so one End is enough.</p>
<p><b>2. Goods receipt with several items (Repeat, Report)</b><br>
<b>Repeat</b> with the question “Capture another item?” and the table “Items”. In the body: a form with “Article” and “Quantity”. Then <b>Calculate</b> “Sum of a column” (table “Items”, column “Quantity”) into “Total”. <b>Create report</b> with the table “Items” and the value “Total”. <b>Send</b>.</p>
<p><b>3. Repair order in two phases (Pause point)</b><br>
Intake: form, photo scan, <b>Send</b> of the intake to the archive, <b>Pause point</b> titled “Repair {{var:Plate}}”, interim result on, “Can also be continued on other iPads” on. Later the workshop opens the process under “Continue document”, enters the result, <b>Fill template</b> and <b>Send</b>. The intake already went out at the pause point because the interim result is on.</p>
<p><b>4. Check a customer number (Look up, Back to)</b><br>
<b>Look up</b> the customer number in the data list “Customers”. <b>Found</b> path: continue. <b>Not found</b> path: <b>Back to</b> the form with “At most 3×”. When the attempts are used up: fallback path with <b>End</b> and the text “Please contact the staff.”</p>
<p><b>5. Splitting a bulk scan (Split pages)</b><br>
A multi-page document is scanned. <b>Split pages</b> with part “Cover sheet” (page <code>1</code>) and part “Attachment” (pages <code>2-</code>). Two <b>Send</b> blocks: the first sends “Cover sheet” to an email destination, the second sends “Attachment” to the destination “Archive”. One block sends all its documents to all its destinations.</p>

<h2 id="test-run">Test run</h2>
<p>{ui("Test run")} (play icon at the top right) plays the flow as in the kiosk, but sends nothing and saves no process.
At the end the app shows what {ui("Would be sent")}, with destination and file name, the {ui("Documents created")} as a preview and the
{ui("Captured values")}. Afterwards the editor marks the blocks that were passed.</p>
{fig("en", "ablauf-testlauf", "Result of a test run", "After the test run: what would be sent, which documents were created and which values were captured.")}

<details id="d-test-run"><summary>Test run: what exactly happens</summary>
<ul>
  <li>The test run uses its own store in memory. <b>Nothing</b> is sent and no open process is saved. The top shows the notice that nothing is sent, and {ui("End")} stops the run. The editor highlights the path taken.</li>
  <li>The result shows {ui("Would be sent")} (destination, path or file name, email recipients, fallback destination, BCC, number of list rows), {ui("Documents created")} as a preview and {ui("Captured values")}.</li>
  <li>At a pause point {ui("Continue after the pause point")} appears.</li>
</ul>
</details>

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

<details id="d-multilingual"><summary>Multilingual flows: what gets translated</summary>
<ul>
  <li>The language is set only if the choice is used as a language choice and the option has a language code.</li>
  <li>Screen texts, reports (texts and date format), {ui("Template per value")} and variable labels follow the process language. App texts only if the app knows the language, otherwise the kiosk language applies. Right-to-left languages mirror the layout.</li>
  <li><b>Not translatable:</b> the answers of a language choice and answers from data lists.</li>
  <li>If a translation is missing, the base text applies. On the block the editor shows {ui("Translation missing: language (code).")}</li>
</ul>
</details>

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
