from common import fig, ui

DE = f"""
<h2>Was der Scan kann</h2>
<p>Ein Scan-Schritt fotografiert Papierdokumente wie Lieferscheine, Rechnungen oder Ausweiskopien mit der Kamera des iPads. Die Dokumentenkamera
von iOS nimmt die Seiten auf, die App stellt quer liegende Seiten gerade, liest den Text und prüft, ob es das richtige Dokument ist. Werte wie eine
Lieferscheinnummer landen automatisch in Variablen, die Sie im Dateinamen oder in Vorlagen verwenden.</p>
<p>Texterkennung und Prüfung laufen vollständig auf dem iPad (Apple Vision). Kein Bild und kein Text geht dafür an einen fremden Dienst.
Scan-Schritte gehören zur Stufe Pro.</p>

<h2>Einen Scan-Workflow anlegen</h2>
<p>Scan-Workflows legen Sie ohne den Einrichtungsassistenten an, der nur PDF-Formulare einrichtet:</p>
<ol class="steps">
  <li>{ui("Workflows")} › <kbd>+</kbd> ({ui("Hinzufügen")}) › {ui("Workflow")}. Das gehört zur Stufe Pro; in Free zeigt die App die Lizenzübersicht.
      Es entsteht ein leerer Workflow „Neuer Workflow“ ohne Schritte. Er ist zunächst inaktiv und erscheint noch nicht im Kiosk.</li>
  <li>Tippen Sie auf die Zeile, um die Leinwand zu öffnen. Benennen Sie den Workflow unter {ui("Workflow-Einstellungen")} (Regler-Symbol oben rechts).</li>
  <li>Fügen Sie Schritte ein (siehe unten) und legen Sie unter einem Schritt mit {ui("+ Ziel")} fest, wohin die Scans gehen.
      Mehr zur Leinwand, zu Zielen und zum Aktivieren steht unter <a href="formulare.html">Formulare</a>.</li>
  <li>Schalten Sie den Workflow auf {ui("Aktiv")}. Ohne Schritt und ohne Ziel lässt er sich nicht aktivieren.</li>
</ol>
<p>Dauert ein Vorgang länger, etwa weil das Papierdokument erst später abgeschlossen wird, schalten Sie {ui("Mehrphasiges Dokument")} ein
(siehe <a href="formulare.html#mehrphasige-dokumente">Mehrphasige Dokumente</a>).</p>

<h2>Einen Scan-Schritt anlegen</h2>
<ol class="steps">
  <li>Öffnen Sie den Workflow und tippen Sie auf das <kbd>+</kbd> auf der Verbindungslinie, dann {ui("Scan-Schritt")}.</li>
  <li>Tippen Sie auf den neuen Schritt. Geben Sie {ui("Schrittname")} und {ui("Anleitung")} ein, z.&nbsp;B. „Legen Sie den Lieferschein flach auf den Tisch“.
      Der Name erscheint auf der Kiosk-Checkliste, die Anleitung (falls Sie eine eintragen) vor dem Scannen.</li>
  <li>Legen Sie fest, ob der Schritt {ui("Erforderlich")} ist. Mit {ui("Mindestanzahl Seiten")} (1 bis 50) und {ui("Höchstanzahl Seiten")}
      (bis 100, voreingestellt {ui("unbegrenzt")}) begrenzen Sie die Seitenzahl.</li>
  <li>{ui("Seiten automatisch drehen")} ist eingeschaltet: Quer liegende Seiten werden vor der Texterkennung gerade gestellt.</li>
  <li>Bei einem mehrphasigen Workflow gibt es zusätzlich {ui("In der Abschlussphase erneut scannen")} (voreingestellt an).</li>
  <li>Unter {ui("Eingaben nach diesem Scan")} fügen Sie mit {ui("Eingabefeld hinzufügen")} Felder hinzu, die zusammen mit den erkannten Werten nach dem Scan abgefragt werden.
      Ihre Werte werden zu Variablen.</li>
</ol>
{fig("de", "scan-canvas", "Workflow Wareneingang mit zwei Scan-Schritten", "Ein Workflow mit zwei Scan-Schritten: Lieferschein (mit Texterkennung) und optionale Schadensmeldung.", kind="crop")}

<h2 id="schritt-einstellungen">Alle Einstellungen im Scan-Schritt</h2>
<p>Tippen Sie auf einen Scan-Schritt, um seine Einstellungen zu öffnen. Die Tabelle nennt jede Einstellung mit ihrem Standardwert für einen neuen Schritt.</p>
<table>
  <tr><th>Einstellung</th><th>Standard</th><th>Wirkung</th></tr>
  <tr><td>{ui("Schrittname")}</td><td>„Neuer Scan-Schritt“</td>
      <td>Erscheint auf der Kiosk-Checkliste und im Platzhalter <code>{{stepName}}</code> für Dateinamen. Ist der Name leer, zeigt die Checkliste „Scan“.</td></tr>
  <tr><td>{ui("Anleitung")}</td><td>leer</td>
      <td>Steht auf der Schritt-Karte (höchstens drei Zeilen). Ist sie gesetzt, öffnet ein Tipp auf die Karte zuerst einen Vollbild-Hinweis. Ist sie leer, öffnet sich die Kamera sofort.</td></tr>
  <tr><td>{ui("Erforderlich")}</td><td>an</td>
      <td>Aus: Die Karte trägt das Zeichen {ui("Optional")}, und der Schritt darf unerledigt bleiben. Ein Workflow lässt sich nur abschließen, wenn alle erforderlichen Schritte erledigt sind und mindestens ein Schritt erledigt ist.</td></tr>
  <tr><td>{ui("Mindestanzahl Seiten")}</td><td>1 (einstellbar 1 bis 50)</td>
      <td>Liefert ein Scan weniger Seiten, verwirft die App ihn sofort mit der Meldung „Dieses Dokument benötigt mindestens n Seiten.“ Texterkennung und Prüfung laufen dann nicht.</td></tr>
  <tr><td>{ui("Höchstanzahl Seiten")}</td><td>{ui("unbegrenzt")} (einstellbar bis 100)</td>
      <td>Liefert ein Scan mehr Seiten, verwirft die App ihn mit „Dieses Dokument darf höchstens n Seiten haben.“ Beim Einstellen hebt die App die Höchstzahl auf die Mindestzahl an, wenn Sie sie darunter setzen würden.</td></tr>
  <tr><td>{ui("In der Abschlussphase erneut scannen")}</td><td>an</td>
      <td>Erscheint nur, wenn der Workflow {ui("Mehrphasiges Dokument")} eingeschaltet hat. Ein erforderlicher Schritt mit dieser Option wird nach dem Zwischen-Upload wieder offen; erst nach dem erneuten Scan lässt sich abschließen. Optionale Schritte behalten ihren Stand. Mehr unter <a href="formulare.html#mehrphasige-dokumente">Mehrphasige Dokumente</a>.</td></tr>
  <tr><td>{ui("Seiten automatisch drehen")}</td><td>an</td>
      <td>Quer liegende Seiten werden vor Prüfung, Zonen und PDF-Erzeugung gerade gestellt (siehe <a href="#bildaufbereitung">Texterkennung und Bildaufbereitung</a>).</td></tr>
  <tr><td>{ui("Dokumenten-Verifikation")}</td><td>keine Prüfregeln</td>
      <td>Legt fest, woran die App das richtige Dokument erkennt (siehe <a href="#pruefregeln">Prüfregeln im Detail</a>).</td></tr>
  <tr><td>{ui("Eingaben nach diesem Scan")}</td><td>keine</td>
      <td>Felder, die die Person nach jedem Scan zusammen mit den erkannten Werten ausfüllt. Jedes Feld füllt eine Variable (siehe <a href="variablen.html">Variablen</a>). Ist mindestens ein Feld da, erscheint nach jedem angenommenen Scan das Bestätigungsblatt.</td></tr>
  <tr><td>{ui("OCR-Zonen")}</td><td>kein Referenzscan, keine Zonen</td>
      <td>Referenzscan aufnehmen, ersetzen, entfernen; Zonen bearbeiten (siehe <a href="#zonen-editor">Zonen-Editor</a>). {ui("Referenzscan aufnehmen")} gehört zur Stufe Pro.</td></tr>
  <tr><td>{ui("Test")}</td><td>–</td>
      <td>Prüft den Schritt gegen eine Beispieldatei (siehe <a href="#testen-detail">Test im Detail</a>).</td></tr>
  <tr><td>{ui("Zustellziele")}</td><td>keine</td>
      <td>Wohin das Schritt-PDF geht. Jedes Ziel hat eigenen Unterordner und Dateinamen (siehe <a href="#dateinamen">Dateinamen mit Zonenwerten</a>). Im Ablauf-Baustein {ui("Dokument scannen")} fehlt dieser Bereich; dort sendet der Baustein {ui("Senden")}.</td></tr>
</table>
<details><summary>Mindest- und Höchstzahl der Seiten: Was passiert bei Widersprüchen?</summary>
<ul>
  <li>Die Seitenzahl wird geprüft, bevor irgendetwas anderes passiert. Ein Scan mit falscher Seitenzahl wird nicht gespeichert. Die Person muss alles neu scannen.</li>
  <li>Die rote Meldung steht unten auf der Checkliste, bis der nächste Scan die Seitenzahl besteht.</li>
  <li>Der Regler {ui("Höchstanzahl Seiten")} lässt sich nicht unter die Mindestzahl stellen. Stellen Sie dagegen die Mindestzahl über eine bereits gesetzte Höchstzahl, passt die App die Höchstzahl nicht an. Dann schlägt jeder Scan fehl: Mindestens 5, höchstens 3 Seiten lässt keine Seitenzahl zu. Prüfen Sie beide Werte, wenn eine Meldung „benötigt mindestens …“ oder „darf höchstens …“ nicht verschwindet.</li>
  <li>Steht die Mindestzahl über 1, lässt sich die Höchstzahl nicht mehr auf {ui("unbegrenzt")} zurückstellen. Setzen Sie dafür zuerst die Mindestzahl auf 1.</li>
  <li>Ist die Mindestzahl größer als 1, steht auf dem Anleitungsbildschirm „Mindestens n Seiten erwartet.“</li>
</ul>
</details>
<details><summary>Eingaben nach diesem Scan</summary>
<ul>
  <li>Die Felder erscheinen im selben Blatt wie die erkannten Zonenwerte, unter dem Schrittnamen als Titel. Zuerst kommen die Zonen, dann Ihre Eingabefelder.</li>
  <li>Mit {ui("Eingabefeld hinzufügen")} legen Sie ein Feld an. Wischen Sie eine Zeile nach links zum Löschen. Verweisen Dateinamen oder Vorlagen noch auf die Variable, fragt die App vorher mit {ui("Variable wird noch verwendet")} nach.</li>
  <li>Auch wenn alle Zonen sicher gelesen sind, erscheint das Blatt, sobald der Schritt ein Eingabefeld hat.</li>
</ul>
</details>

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
<p>Im Schritt gibt es außerdem {ui("Referenzscan ersetzen")} und {ui("Referenzscan entfernen")}. Beim Entfernen verschwinden die Wert-Zonen darauf (Prüf-Zonen bleiben bestehen); Variablen,
auf die Dateinamen oder Vorlagen verweisen, bleiben danach leer. Eine einzelne Zone entfernen Sie im Inspektor mit {ui("Zone löschen")} bzw. {ui("Prüf-Zone löschen")}.</p>

<h2 id="zonen-editor">Der Zonen-Editor im Detail</h2>
<p>{ui("OCR-Zonen bearbeiten")} öffnet den Referenzscan mit allen Zonen. Der Editor erscheint im Querformat mit dem Inspektor rechts, im Hochformat mit dem Inspektor unten. Bei 100&nbsp;% ist das ganze Dokument sichtbar.</p>
<table>
  <tr><th>Was Sie tun möchten</th><th>So geht es</th></tr>
  <tr><td>Wert-Zone zeichnen</td><td>Oben {ui("Wert-Zone")} wählen, dann mit dem Finger ein Rechteck aufziehen. Die Zone ist orange. Ein Rechteck, das kleiner als 2&nbsp;% der Seitenbreite oder 1&nbsp;% der Seitenhöhe ist, legt die App nicht an.</td></tr>
  <tr><td>Prüf-Zone zeichnen</td><td>Oben {ui("Prüf-Zone")} wählen, dann aufziehen. Die Zone ist grün. Wenn Sie den Editor über {ui("Dokumenten-Check hinzufügen — Bereich auf dem Referenzscan zeichnen")} öffnen, ist {ui("Prüf-Zone")} schon gewählt.</td></tr>
  <tr><td>Zone auswählen</td><td>Auf die Zone tippen. Die ausgewählte Zone ist in der Akzentfarbe umrandet; der Inspektor zeigt ihre Einstellungen und blendet sich dabei wieder ein.</td></tr>
  <tr><td>Zone verschieben oder vergrößern</td><td>Zone mit dem Finger ziehen (verschieben) oder den runden Griff unten rechts ziehen (Größe). Beginnt ein Zug auf einer vorhandenen Zone, verschiebt er sie, statt eine neue zu zeichnen.</td></tr>
  <tr><td>Zoomen</td><td>Mit zwei Fingern zusammenziehen oder unten {ui("Vergrößern")} und {ui("Verkleinern")} tippen. Zoom von 100 bis 600&nbsp;%; {ui("Einpassen")} stellt 100&nbsp;% wieder her.</td></tr>
  <tr><td>Im gezoomten Dokument scrollen</td><td>{ui("Verschieben")} einschalten. Solange der Schalter aus ist, zeichnet ein Zug mit einem Finger, statt zu scrollen.</td></tr>
  <tr><td>Referenzscan drehen</td><td>{ui("Nach links drehen")} oder {ui("Nach rechts drehen")}: Das gespeicherte Bild und alle Zonen drehen mit. Die App speichert das sofort und verwirft das Testergebnis.</td></tr>
  <tr><td>Mehr Platz</td><td>{ui("Inspektor ausblenden")} oben rechts. Er erscheint wieder, wenn Sie eine Zone antippen.</td></tr>
  <tr><td>Ergebnis prüfen</td><td>{ui("OCR testen")}. Der Knopf ist grau, solange es weder Zonen noch Prüf-Zonen gibt. Details im Abschnitt <a href="#testen-detail">Test im Detail</a>.</td></tr>
</table>
<h3 id="zonen-einstellungen">Einstellungen einer Wert-Zone</h3>
<table>
  <tr><th>Einstellung</th><th>Standard</th><th>Wirkung</th></tr>
  <tr><td>{ui("Variablenname")}</td><td>leer (die Zone trägt im Editor das Etikett „?“)</td>
      <td>Name der Variablen, in der der Wert landet. Sie verwenden ihn als <code>{{var:Name}}</code> in Dateinamen und Vorlagen. Groß- und Kleinschreibung zählen. Geben Sie jeder Zone einen Namen; mit leerem Namen kann kein Dateiname den Wert verwenden. Verweisen Vorlagen auf eine Variable, die es nicht mehr gibt (etwa nach dem Umbenennen einer Zone), warnt der Inspektor in Orange.</td></tr>
  <tr><td>{ui("Formatmaske")}</td><td>leer</td>
      <td>Beschreibt, wie der Wert aussieht (siehe <a href="#formatmasken">Formatmasken</a>). <strong>Ohne Maske liest die App nie automatisch:</strong> Sie zeigt den erkannten Text nur als Vorschlag im Bestätigungsblatt.</td></tr>
  <tr><td>{ui("Pflicht")}</td><td>an</td>
      <td>Im Bestätigungsblatt darf ein Pflichtfeld nicht leer bleiben; {ui("Weiter")} ist dann grau. Aus: Das Feld darf leer bleiben. Eine nicht erkannte Pflicht-Zone weist den Scan <em>nicht</em> ab. Die Person tippt den Wert ein.</td></tr>
  <tr><td>{ui("Suchtoleranz")}</td><td>4&nbsp;% der Seite (Regler 0 bis 15&nbsp;%)</td>
      <td>Erweitert die Zone an jeder Kante, falls die Seite verrutscht ist (siehe unten).</td></tr>
  <tr><td>{ui("Zone löschen")}</td><td>–</td>
      <td>Entfernt die Zone sofort. Verweisen Dateiname, Unterordner oder Listen-Spalte noch auf ihre Variable, fragt {ui("Variable wird noch verwendet")} mit {ui("Trotzdem entfernen")} und {ui("Abbrechen")} nach. Entfernen Sie trotzdem, bleiben diese Teile beim Senden leer.</td></tr>
</table>
<p>Eine Prüf-Zone hat {ui("Beschreibung")}, {ui("Erwarteter Text (Groß-/Kleinschreibung egal)")} bzw. {ui("Erwartete Maske")}, {ui("Format-Maske verwenden")}, {ui("Suchtoleranz")} (Standard 6&nbsp;%) und {ui("Prüf-Zone löschen")}. Mehr dazu unter <a href="#pruefregeln">Prüfregeln im Detail</a>.</p>

<h2 id="zonen-lesen">Wie die App einen Zonenwert liest</h2>
<p>Die Texterkennung liest jede Seite einmal und liefert Textzeilen mit ihrer Lage. Für jede Wert-Zone sucht die App dann so. Die Schritte 2 und 3 gelten zuerst für das Rechteck, wie Sie es gezeichnet haben, und werden danach für das um die Suchtoleranz erweiterte Rechteck wiederholt. Erst wenn beide nichts liefern, folgt Schritt 4.</p>
<ol class="steps">
  <li><strong>Passende Zeilen sammeln.</strong> Eine Zeile gehört zur Zone, wenn sie sich mit ihr überschneidet. Liegt nur ein kleiner Teil der Zeile in der Zone und ihr Mittelpunkt weit vom Zonenmittelpunkt entfernt, zählt sie nicht. Die Zeilen, die am besten in der Zone liegen, kommen zuerst. Die App sammelt die Zeilen getrennt für das gezeichnete und für das erweiterte Rechteck.</li>
  <li><strong>Direkter Treffer.</strong> Passt der Text einer Zeile zur Maske, nimmt die App den ersten passenden Teil dieser Zeile. Die App übernimmt ihn genau so, wie er im Dokument steht. Ist die Konfidenz der Texterkennung unter 60&nbsp;%, verlangt die App eine Bestätigung.</li>
  <li><strong>Zeilen zusammenfügen.</strong> Liegen mindestens zwei Zeilen in der Zone, fügt die App sie mit Leerzeichen zusammen und sucht die Maske darin. Dieser Treffer braucht keine Bestätigung.</li>
  <li><strong>Lesefehler reparieren.</strong> Findet die App nichts, versucht sie es (zuerst im gezeichneten, dann im erweiterten Rechteck) mit Fragmenten, die durch Leerzeichen getrennt sind. Sie ersetzt dabei typische Verwechslungen. Wo die Maske eine Ziffer verlangt, werden O/o zu 0, I/l/| zu 1, S/s zu 5, B zu 8, Z/z zu 2 und G zu 6. Wo sie einen Buchstaben verlangt, werden 0 zu O, 1 zu I, 5 zu S und 8 zu B. Ein reparierter Wert braucht immer eine Bestätigung.</li>
  <li><strong>Nichts gefunden.</strong> Das Bestätigungsblatt zeigt das Feld leer oder mit dem erkannten Rohtext als Vorschlag. Die Person tippt den Wert ein.</li>
</ol>
<table>
  <tr><th>Ergebnis</th><th>Im Kiosk</th><th>Im Test (Anzeige)</th></tr>
  <tr><td>Direkter Treffer, sichere Erkennung</td><td>Wert wird still übernommen, wenn kein anderes Feld das Blatt nötig macht</td><td>Grüner Haken</td></tr>
  <tr><td>Direkter Treffer, Konfidenz unter 60&nbsp;%</td><td>Bestätigungsblatt</td><td>Oranges Fragezeichen</td></tr>
  <tr><td>Zusammengefügte Zeilen</td><td>Wert wird still übernommen</td><td>Grüner Haken</td></tr>
  <tr><td>Reparierter Wert</td><td>Bestätigungsblatt</td><td>Oranges Fragezeichen</td></tr>
  <tr><td>Kein Treffer, Text erkannt</td><td>Bestätigungsblatt, Feld mit dem Rohtext vorbelegt (die ganze erkannte Textzeile)</td><td>Rot: „Kein Treffer, Rohtext: …“ (Beispieltest) bzw. „Kein Treffer: …“ ({ui("OCR testen")})</td></tr>
  <tr><td>Nichts erkannt</td><td>Bestätigungsblatt, Feld leer (oder mit dem früheren Wert der Variablen, falls es einen gibt)</td><td>Rot: „Nichts erkannt — manuelle Eingabe im Kiosk“ (Beispieltest) bzw. „Nichts erkannt“ ({ui("OCR testen")})</td></tr>
  <tr><td>Maske leer oder ungültig</td><td>Bestätigungsblatt, Feld mit dem Rohtext der besten Zeile im gezeichneten Rechteck vorbelegt; Eingaben werden nicht geprüft, wenn die Maske ungültig ist</td><td>Rot, wie bei „Kein Treffer“ bzw. „Nichts erkannt“</td></tr>
</table>
<p>Das Bestätigungsblatt zeigt immer <em>alle</em> Zonen des Schritts, auch sicher gelesene, und danach Ihre Eingabefelder. Es lässt sich nicht wegwischen: Die Person tippt {ui("Weiter")} oder {ui("Scan verwerfen")}. Pflichtfelder tragen einen roten Stern. Passt ein Wert nicht zur Maske, steht darunter in Rot „Der Wert entspricht nicht dem erwarteten Format (Maske).“, und {ui("Weiter")} bleibt grau. Eine rein numerische Maske öffnet die Zifferntastatur.</p>
<h3>Beispiele</h3>
<table>
  <tr><th>Maske</th><th>Text im Dokument</th><th>Ergebnis</th></tr>
  <tr><td><code>####</code></td><td>Lieferschein-Nr. 4711</td><td><code>4711</code>, still übernommen</td></tr>
  <tr><td><code>####</code></td><td>Datum 12.03.2026 Nr. 4711 (alles eine Zeile)</td><td><code>2026</code>: Die App nimmt den ersten Treffer von links. Ziehen Sie die Zone enger um die Nummer oder verwenden Sie eine genauere Maske, etwa <code>PO-####</code>.</td></tr>
  <tr><td><code>####</code></td><td>123456</td><td><code>1234</code>: Die Maske muss nicht an Wortgrenzen enden.</td></tr>
  <tr><td><code>####</code></td><td>4l71 (kleines L gelesen)</td><td><code>4171</code>, mit Bestätigung</td></tr>
  <tr><td><code>PO-####</code></td><td>PO-47O1</td><td><code>PO-4701</code>, mit Bestätigung</td></tr>
  <tr><td><code>PO-####</code></td><td>P0-4711 (Null statt O)</td><td>kein Treffer: Buchstaben der Maske selbst repariert die App nicht. Das Blatt erscheint mit dem Rohtext.</td></tr>
  <tr><td><code>INV-####/##</code></td><td>inv-2026/07</td><td><code>inv-2026/07</code>: Groß-/Kleinschreibung wird beim Suchen ignoriert, der Wert bleibt so, wie er im Dokument steht.</td></tr>
  <tr><td><code>AA-AA ###</code></td><td>XY-AB 123</td><td><code>XY-AB 123</code>, wenn direkt gelesen. Enthält eine Maske ein Leerzeichen, repariert die App nichts, weil sie nur Fragmente ohne Leerzeichen repariert.</td></tr>
  <tr><td>(leer)</td><td>Muster GmbH</td><td>Rohtext „Muster GmbH“ als Vorschlag im Blatt; die Person bestätigt</td></tr>
</table>

<h2>Suchtoleranz der Zonen</h2>
<p>Gescannte Seiten sitzen nie exakt gleich wie der Referenzscan. Damit eine Zone trotzdem trifft, sucht die App etwas über ihren Rand hinaus.
Wie weit, stellen Sie im Inspektor mit dem Regler {ui("Suchtoleranz")} ein. Er zeigt den Wert als Anteil der Seite, z.&nbsp;B. {ui("Suchtoleranz: 4% der Seite")}:
Das Rechteck wird an jeder Kante um diesen Anteil der Seitenbreite bzw. -höhe vergrößert.</p>
<ul>
  <li>Der Regler reicht von 0 bis 15&nbsp;%.</li>
  <li>Voreinstellung bei einer {ui("Wert-Zone")}: <strong>4&nbsp;%</strong>. Bei einer {ui("Prüf-Zone")}: <strong>6&nbsp;%</strong>.</li>
  <li>Zu klein: Wenn die Seite leicht verrutscht oder schief liegt, fehlt der Text, und der Wert bleibt leer oder die Prüfung schlägt fehl.</li>
  <li>Zu groß: Die Zone nimmt Text aus der Nachbarschaft mit. Prüfen Sie das mit {ui("OCR testen")}.</li>
</ul>
{fig("de", "scan-zonen", "Zonen-Editor mit Wert-Zone und Prüf-Zone auf einem Lieferschein", "Zonen-Editor: grün die Prüf-Zone „LIEFERSCHEIN“, orange die Wert-Zone für die Lieferscheinnummer.")}
<div class="box"><b>Zonen nur auf Seite 1.</b> Zonen und Prüfbereiche gelten für die erste Seite des Referenzscans. Stehen wichtige
Angaben auf späteren Seiten, nehmen Sie einen zweiten Scan-Schritt oder eine Prüfung ohne festen Bereich.</div>

<h2 id="formatmasken">Formatmasken</h2>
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
<h3 id="masken-verhalten">Wie sich Masken verhalten</h3>
<table>
  <tr><th>Frage</th><th>Antwort</th></tr>
  <tr><td>Groß-/Kleinschreibung</td><td>Buchstaben, die Sie ohne Sonderbedeutung schreiben (etwa <code>INV-</code>), werden ohne Beachtung der Schreibweise verglichen. Das Zeichen <code>A</code> verlangt dagegen einen Großbuchstaben. <code>a</code> nimmt beide.</td></tr>
  <tr><td>Umlaute</td><td><code>A</code> und <code>a</code> kennen nur die Buchstaben A bis Z. Ä, Ö, Ü und ß zählen nicht als Buchstabe. Verwenden Sie dafür <code>?</code>.</td></tr>
  <tr><td>Ziffern</td><td><code>#</code> nimmt nur die Ziffern 0 bis 9.</td></tr>
  <tr><td>Leerzeichen</td><td>Ein Leerzeichen in der Maske steht für ein Leerzeichen im Text. <code>?</code> nimmt kein Leerzeichen.</td></tr>
  <tr><td>Beliebige Folge <code>*</code></td><td>Die Folge ist „so kurz wie möglich“. In der Mitte einer Maske ist sie nützlich (<code>A*-##</code>); am Ende nimmt sie beim Auslesen eines Werts nichts mit. Mit <code>*</code> in der Maske repariert die App keine Lesefehler, und die Prüfung auf Großbuchstaben bei <code>A</code> entfällt.</td></tr>
  <tr><td>Feste Texte mit den Buchstaben A oder a</td><td>In einer Maske sind <code>A</code> und <code>a</code> Platzhalter. Soll ein festes Wort wie „Abnahme“ vorkommen, schreiben Sie <code>\\Abn\\ahme</code>: ein <code>\\</code> vor jedem A und a. Für reine Texte schalten Sie {ui("Format-Maske verwenden")} aus.</td></tr>
  <tr><td>Eigenes Zeichen für <code>#</code>, <code>A</code>, <code>a</code>, <code>?</code>, <code>*</code></td><td>Setzen Sie <code>\\</code> davor. <code>\\#</code> sucht ein echtes „#“. Das Zeichen nach <code>\\</code> ist immer wörtlich gemeint.</td></tr>
  <tr><td>Ungültige Maske</td><td>Endet die Maske auf <code>\\</code>, ist sie ungültig. Eine Wert-Zone liest dann nicht automatisch und lässt jede Eingabe zu. Eine Prüfregel mit ungültiger Maske überspringt die App ohne Meldung; der Test zeigt sie als „Ignoriert (Muster leer oder ungültig)“.</td></tr>
  <tr><td>Wo wirken Masken?</td><td>In Wert-Zonen, in Prüfregeln (Schalter {ui("Format-Maske verwenden")}) und in den Eingabefeldern der Schritte und des Laufstarts.</td></tr>
</table>

<h2>Falsche Dokumente abweisen</h2>
<p>Unter {ui("Dokumenten-Verifikation")} legen Sie fest, woran die App das richtige Dokument erkennt. Jede Prüfung hat eine
Beschreibung (wird bei Fehlschlag angezeigt) und einen Text oder eine Maske, die im Dokument stehen muss. Mit einer Prüf-Zone muss
der Text in diesem Bereich stehen, sonst irgendwo im Dokument. Der Text wird ohne Beachtung von Groß- und Kleinschreibung gesucht. Mit
{ui("Format-Maske verwenden")} gilt stattdessen eine Maske (siehe oben). {ui("Bereich lösen")} macht eine bereichsgebundene Prüfung wieder zu einer Prüfung für das ganze Dokument.</p>
<p>Der Scan wird nur angenommen, wenn <b>alle</b> Prüfungen zutreffen. Sonst meldet der Kiosk {ui("Das sieht nicht wie das erwartete Dokument aus")}, nennt die fehlenden Merkmale und bietet {ui("Erneut scannen")} an. Die Seiten eines abgewiesenen Scans werden nicht gespeichert.</p>
{fig("de", "scan-abweisung", "Kiosk-Meldung: Das sieht nicht wie das erwartete Dokument aus", "Ein falsches Dokument wird abgewiesen, bevor es irgendwo abgelegt wird.")}
<h3>Scan-Versuche</h3>
<p>Im Ablauf-Baustein {ui("Dokument scannen")} legen Sie fest, wie oft jemand ein abgewiesenes Dokument neu scannen darf. Standard ist
{ui("Bei Ablehnung beliebig oft neu scannen")}. Mit {ui("Höchstens n Scan-Versuche")} (1 bis 10) begrenzen Sie das. Sind die Versuche aufgebraucht,
geht der Vorgang ohne das Dokument weiter, und eine Variable wird auf „Ja“ gesetzt. Ihren Namen tragen Sie unter {ui("Variable „Versuche aufgebraucht“ (wird „Ja“)")} ein;
ein späterer Baustein kann sie auswerten. Mehr dazu unter <a href="ablaeufe.html">Abläufe</a>.</p>

<h2 id="pruefregeln">Prüfregeln im Detail</h2>
<p>Eine Prüfregel verlangt, dass ein Text oder Muster im Scan vorkommt. Es gibt zwei Arten:</p>
<ul>
  <li><strong>Für das ganze Dokument.</strong> Der Text darf irgendwo auf irgendeiner Seite des Scans stehen.</li>
  <li><strong>Für einen Bereich (Prüf-Zone).</strong> Der Text muss in einem Rechteck stehen, das Sie auf dem Referenzscan gezeichnet haben. Die App prüft dazu die erste Seite des Scans.</li>
</ul>
<table>
  <tr><th>Einstellung</th><th>Standard</th><th>Wirkung</th></tr>
  <tr><td>{ui("Beschreibung")}</td><td>leer</td>
      <td>Erscheint in der Abweisung („Im Scan nicht gefunden: …“). Ist sie leer, nennt die Meldung stattdessen den gesuchten Text. Schreiben Sie eine Beschreibung, die die Person versteht, etwa „Lieferschein-Kopfzeile“.</td></tr>
  <tr><td>{ui("Erforderlicher Text (Groß-/Kleinschreibung egal)")}</td><td>leer</td>
      <td>Der Text muss als Teil einer erkannten Zeile vorkommen. Mehrere Leerzeichen hintereinander zählen wie eins.</td></tr>
  <tr><td>{ui("Format-Maske verwenden")}</td><td>aus</td>
      <td>An: Aus dem Textfeld wird {ui("Erforderliche Maske")}. Das Muster muss dann der Maske entsprechen und darf in einer Zeile mitten im Text stehen. Die Regeln für Masken stehen oben unter <a href="#formatmasken">Formatmasken</a>.</td></tr>
  <tr><td>{ui("An einen Bereich auf dem Referenzscan gebunden")} / {ui("Bereich lösen")}</td><td>ohne Bereich</td>
      <td>{ui("Bereich lösen")} macht aus einer Prüf-Zone eine Prüfregel für das ganze Dokument. Das Rechteck geht dabei verloren.</td></tr>
  <tr><td>{ui("Suchtoleranz")} (nur Prüf-Zone)</td><td>6&nbsp;% der Seite (0 bis 15&nbsp;%)</td>
      <td>Erweitert den Bereich an jeder Kante, damit eine leicht verrutschte Seite trotzdem trifft.</td></tr>
</table>
<h3>Wie die App prüft</h3>
<ol class="steps">
  <li>Die App prüft erst die Seitenzahl, dann dreht sie (wenn eingeschaltet) die Seiten, dann prüft sie die Regeln.</li>
  <li>Jede Regel prüft jede erkannte <strong>Textzeile einzeln</strong>. Steht Ihr Text im Dokument über zwei Zeilen verteilt, findet ihn die App nicht. Was als eine Zeile gilt, bestimmt die Texterkennung. Schreiben Sie deshalb nur Texte in Prüfregeln, die in einer Zeile stehen, etwa „LIEFERSCHEIN“ oder „Rechnungsnummer“.</li>
  <li>Eine Regel für das ganze Dokument gilt als erfüllt, sobald eine Zeile auf irgendeiner Seite trifft. Eine Prüf-Zone gilt als erfüllt, wenn eine Zeile im Bereich (plus Toleranz) auf der ersten Seite trifft.</li>
  <li>Der Scan wird nur angenommen, wenn <strong>alle</strong> Regeln erfüllt sind. Die Reihenfolge spielt keine Rolle.</li>
  <li>Regeln mit leerem Muster oder ungültiger Maske werden übersprungen. Ein Tippfehler in der Maske blockiert den Kiosk also nicht, schützt aber auch nicht vor falschen Dokumenten. Der Test mit Beispieldokument zeigt solche Regeln orange.</li>
  <li>Sobald eine Regel fehlschlägt, liest die App keine Zonen mehr, erzeugt kein PDF und speichert nichts.</li>
</ol>
<table>
  <tr><th>Regel</th><th>Art</th><th>Trifft bei</th><th>Trifft nicht bei</th></tr>
  <tr><td><code>Lieferschein</code></td><td>Text, ganzes Dokument</td><td>„LIEFERSCHEIN Nr. 4711“, „Mein Lieferschein“</td><td>„Liefer-schein“, „Lieferung“</td></tr>
  <tr><td><code>Lieferschein Nr</code></td><td>Text, ganzes Dokument</td><td>„LIEFERSCHEIN&nbsp;&nbsp;NR. 4711“ (zwei Leerzeichen)</td><td>„Lieferschein“ in der einen und „Nr“ in der nächsten Zeile</td></tr>
  <tr><td><code>PO-####</code></td><td>Maske, ganzes Dokument</td><td>„Ihre Bestellung PO-4711 vom 12.03.“</td><td>„PO-47“</td></tr>
  <tr><td><code>LIEFERSCHEIN</code></td><td>Prüf-Zone oben rechts</td><td>Das Wort steht im gezeichneten Bereich</td><td>Das Wort steht unten auf der Seite</td></tr>
</table>
<h3>Prüfregeln anlegen und entfernen</h3>
<ul>
  <li><strong>Mit Referenzscan:</strong> {ui("Dokumenten-Check hinzufügen — Bereich auf dem Referenzscan zeichnen")} öffnet den Zonen-Editor im Modus {ui("Prüf-Zone")}. Eine Regel ohne Bereich entsteht in diesem Fall nur über {ui("Bereich lösen")}.</li>
  <li><strong>Ohne Referenzscan:</strong> {ui("Dokumenten-Check hinzufügen (trifft überall zu — Referenzscan aufnehmen, um einen Bereich zu zeichnen)")} legt eine Regel für das ganze Dokument an.</li>
  <li>Entfernen: Zeile nach links wischen, oder im Zonen-Editor {ui("Prüf-Zone löschen")}.</li>
  <li>Prüfregeln aus älteren Konfigurationen ohne den Schalter {ui("Format-Maske verwenden")} gelten als Maske, wenn das Muster eines der Zeichen <code>#</code>, <code>?</code>, <code>*</code> oder <code>\\</code> enthält. Sonst gelten sie als Text.</li>
</ul>
<h3>Was die Person bei einer Abweisung sieht</h3>
<p>Die Meldung {ui("Das sieht nicht wie das erwartete Dokument aus")} nennt die Beschreibungen der fehlgeschlagenen Regeln („Im Scan nicht gefunden: …“) und sagt, dass die Seiten nicht gespeichert wurden. {ui("Erneut scannen")} startet den Schritt neu (mit dem Anleitungsbildschirm, falls es eine Anleitung gibt). {ui("Abbrechen")} schließt die Meldung; der Schritt bleibt, wie er war. Hatte die Person den Schritt schon erledigt, bleibt der frühere gute Scan erhalten. Im klassischen Scan-Schritt gibt es keine Obergrenze für Versuche. Im Ablauf-Baustein können Sie sie begrenzen (siehe <a href="#ablauf-baustein">Unterschiede zum Ablauf-Baustein</a>).</p>

<h2 id="testen">Mit einem Beispieldokument testen</h2>
<p>Im Scan-Schritt unter {ui("Test")} wählen Sie {ui("Mit Beispieldokument testen …")} und eine PDF-, JPEG- oder PNG-Datei.
Die App führt die echte Verarbeitung aus (Drehen, Prüfen, Zonen lesen) und zeigt, ob das Dokument angenommen oder abgelehnt würde,
welche Werte sie erkannt hat und wie der Dateiname aussähe. Es wird dabei nichts hochgeladen.</p>

<h3 id="testen-detail">Test im Detail</h3>
<p>Es gibt zwei Tests. Beide führen die echte Verarbeitung aus, hochgeladen wird nichts.</p>
<table>
  <tr><th></th><th>{ui("OCR testen")} im Zonen-Editor</th><th>{ui("Mit Beispieldokument testen …")} im Schritt</th></tr>
  <tr><td>Prüft gegen</td><td>den Referenzscan</td><td>eine PDF-, JPEG- oder PNG-Datei, die Sie wählen</td></tr>
  <tr><td>Seiten drehen</td><td>aus</td><td>so, wie am Schritt eingestellt</td></tr>
  <tr><td>Seitenzahl prüfen</td><td>nein</td><td>ja, gegen Mindest- und Höchstzahl</td></tr>
  <tr><td>Prüfregeln und Zonen</td><td>ja</td><td>ja</td></tr>
  <tr><td>Eingaben nach diesem Scan, Bestätigungsblatt</td><td>nein</td><td>nein</td></tr>
  <tr><td>Ablage-Vorschau</td><td>nein</td><td>ja, mit den Zustellzielen des Schritts</td></tr>
  <tr><td>Wo steht das Ergebnis?</td><td>im Inspektor unter {ui("Testergebnis")}</td><td>in einem Blatt {ui("Testergebnis")} mit {ui("Fertig")}</td></tr>
</table>
<p>Das Ergebnisblatt des Beispieldokument-Tests enthält:</p>
<ul>
  <li>{ui("Dokument angenommen")} oder {ui("Dokument ABGELEHNT — der Kiosk würde einen erneuten Scan verlangen")}. Darunter stehen die Seitenzahl-Meldung und jede Prüfregel, die nicht gefunden wurde („Nicht gefunden: …“, bei einer Prüf-Zone mit dem Zusatz „(im markierten Bereich)“) sowie „n Seite(n) verarbeitet (nach Auto-Rotation)“.</li>
  <li>Prüfregeln mit leerem Muster oder ungültiger Maske in Orange („Ignoriert (Muster leer oder ungültig)“). Im Kiosk überspringt die App sie ohne Hinweis.</li>
  <li>{ui("Extrahierte Werte")}: je Zone <code>{{var:Name}}</code> und der Wert. Grün ist ein sicherer Treffer. Orange („… — der Kiosk-Nutzer würde dies bestätigen“) verlangt im Kiosk eine Bestätigung. Rot zeigt „Kein Treffer, Rohtext: …“ oder „Nichts erkannt — manuelle Eingabe im Kiosk“. Die Zonenwerte erscheinen auch dann, wenn das Dokument abgelehnt wurde.</li>
  <li>{ui("Ablage-Vorschau")}: der Pfad und der Dateiname, wie sie mit den gelesenen Zonenwerten ausfielen. Variablen aus anderen Schritten, aus Start-Eingaben und aus {ui("Eingaben nach diesem Scan")} bleiben dort leer; sie lösen sich erst im echten Vorgang auf.</li>
</ul>
<p>{ui("OCR testen")} zeigt im Inspektor unter {ui("Testergebnis")} zuerst „Dokument angenommen — alle Prüfungen bestanden“ oder je fehlgeschlagener Regel „Ungültiges Dokument: … nicht gefunden“. Darunter steht je Zone der Variablenname mit dem Wert (grün: sicher, orange mit Fragezeichen: würde im Kiosk bestätigt) oder in Rot „Kein Treffer: …“ bzw. „Nichts erkannt“. Auch hier erscheinen die Zonenwerte bei einer Ablehnung.</p>
<p>Testen Sie mit einer echten Aufnahme (Foto oder gescanntes PDF), nicht nur mit dem Referenzscan: Der Referenzscan trifft die Zonen per Definition, ein echter Scan zeigt, ob die Suchtoleranz reicht. PDF-Dateien rendert die App seitenweise; helle Ränder schneidet sie vorher ab (siehe <a href="#bildaufbereitung">Bildaufbereitung</a>).</p>

<h2 id="kiosk-ablauf">So sieht es im Kiosk aus</h2>
<ol class="steps">
  <li>Die Checkliste zeigt jeden Schritt als Karte mit Nummer, Namen, Anleitung und dem Zeichen {ui("Optional")}, falls er nicht erforderlich ist. Oben stehen ein Fortschrittsbalken und ein Zähler „erledigt/Schritte“. Die Person tippt auf die Karte ({ui("Scannen")}).</li>
  <li>Hat der Schritt eine {ui("Anleitung")}, erscheint ein Vollbild mit Schrittname, Anleitung und (wenn die Mindestanzahl über 1 liegt) „Mindestens n Seiten erwartet.“. {ui("Scannen starten")} öffnet die Kamera, {ui("Zurück")} bringt die Person zur Checkliste. Ohne Anleitung öffnet sich die Kamera sofort.</li>
  <li>Die Kamera ist die Dokumentenkamera von iOS (VisionKit): Sie erkennt die Ränder, korrigiert die Perspektive und nimmt mehrere Seiten auf. Wo es keine Dokumentenkamera gibt, bietet die App stattdessen {ui("Datei auswählen")} (PDF, JPEG oder PNG).</li>
  <li>Nach dem Scan prüft die App die Seitenzahl. Dann zeigt sie, falls Drehen, Prüfregeln oder Zonen eingeschaltet sind, {ui("Dokument wird gelesen…")}.</li>
  <li>Je nach Ergebnis geht es weiter (siehe Tabelle). Ein angenommener Scan erscheint auf der Karte als „n Seite(n) gescannt — zum erneuten Scannen tippen“ mit grünem Haken.</li>
  <li>{ui("Abschließen")} ist grau, bis alle erforderlichen Schritte erledigt sind und mindestens ein Schritt erledigt ist. Erst {ui("Abschließen")} reiht die PDFs zur Zustellung ein. Der Hinweis darunter nennt, was noch fehlt.</li>
</ol>
<table>
  <tr><th>Situation</th><th>Was passiert</th></tr>
  <tr><td>Die Person bricht die Kamera ab</td><td>Zurück zur Checkliste. Nichts hat sich geändert.</td></tr>
  <tr><td>Die Kamera meldet einen Fehler</td><td>Die Kamera schließt, unten steht rot „Der Scan ist fehlgeschlagen. Bitte versuchen Sie es erneut.“</td></tr>
  <tr><td>Zu wenige oder zu viele Seiten</td><td>Der Scan wird verworfen. Rot: „Dieses Dokument benötigt mindestens n Seiten.“ bzw. „… darf höchstens n Seiten haben.“</td></tr>
  <tr><td>Eine Prüfregel schlägt fehl</td><td>Meldung {ui("Das sieht nicht wie das erwartete Dokument aus")} mit {ui("Erneut scannen")} und {ui("Abbrechen")}. Nichts wird gespeichert, Zonen werden nicht gelesen.</td></tr>
  <tr><td>Scan angenommen, alle Zonen sicher gelesen, keine Eingabefelder</td><td>Die App speichert das Schritt-PDF und übernimmt die Werte ohne weitere Frage.</td></tr>
  <tr><td>Scan angenommen, mindestens eine Zone unsicher oder ohne Treffer, oder der Schritt hat Eingabefelder</td><td>Die App speichert das Schritt-PDF und zeigt das Bestätigungsblatt mit dem Schrittnamen als Titel. Die Werte werden erst mit {ui("Weiter")} übernommen.</td></tr>
  <tr><td>Die Person tippt im Blatt {ui("Scan verwerfen")}</td><td>Bei einem ersten Scan: Das Schritt-PDF wird gelöscht, der Schritt ist wieder offen, es werden keine Werte übernommen. Bei einem erneuten Scan eines schon erledigten Schritts: Der neue Scan wird nicht übernommen, der frühere bleibt.</td></tr>
  <tr><td>Erneuter Scan eines erledigten Schritts, kein Blatt nötig</td><td>Der neue Scan ersetzt den alten sofort, auch die Werte.</td></tr>
  <tr><td>Erneuter Scan eines erledigten Schritts, Blatt nötig</td><td>Der alte Scan bleibt, bis die Person {ui("Weiter")} tippt.</td></tr>
  <tr><td>Die Person tippt oben {ui("Zurück")}, nachdem etwas gescannt wurde</td><td>Rückfrage {ui("Erfasste Dokumente verwerfen?")}. {ui("Verwerfen")} löscht den Vorgang samt Scans. Ein Vorgang, der schon auf die Abschlussphase wartet (mehrphasig), bleibt erhalten. Ohne Scans geht es ohne Rückfrage zum Start.</td></tr>
  <tr><td>Kein Internet</td><td>Texterkennung und Prüfung laufen auf dem iPad. Die Zustellung hängt vom Ziel ab und läuft über die Warteschlange (siehe <a href="verbindungen.html">Verbindungen</a>).</td></tr>
</table>

<h2 id="mehrere-seiten">Mehrere Seiten und mehrere Dokumente</h2>
<ul>
  <li><strong>Ein Scan-Schritt ergibt ein PDF.</strong> Alle Seiten eines Scans landen in dieser einen Datei, in der Reihenfolge, in der die Kamera sie liefert. Ein erneuter Scan ersetzt alle Seiten des Schritts.</li>
  <li><strong>Prüfregeln für das ganze Dokument</strong> suchen auf allen Seiten. <strong>Zonen und Prüf-Zonen</strong> gelten für die erste Seite des Scans. Den Referenzscan nimmt die App ebenfalls nur von der ersten Seite (liefert die Kamera mehrere Seiten, bleibt Seite 1).</li>
  <li><strong>Mehrere Dokumente</strong> ergeben mehrere Schritte. Jeder Schritt hat eigenes PDF, eigene Zustellziele und eigene Prüfregeln. Alle Schritte teilen sich die Variablen des Vorgangs: Verwenden zwei Schritte denselben Variablennamen, überschreibt der später bestätigte Wert den früheren.</li>
  <li><strong>Ein gemeinsames PDF</strong> aus mehreren Schritten bekommen Sie mit dem Export {ui("Kombi-PDF")} (siehe <a href="formulare.html">Formulare</a>). Er hängt die PDFs der erledigten Schritte in der gewählten Reihenfolge aneinander. Ein nicht erledigter optionaler Schritt fehlt darin.</li>
  <li><strong>Optionale Dokumente:</strong> {ui("Erforderlich")} aus. Der Vorgang ist dann auch ohne diesen Schritt abschließbar, solange mindestens ein Schritt erledigt ist.</li>
  <li><strong>Verschiedene Dokumenttypen in einem Vorgang</strong> (je nach Antwort ein anderes Dokument) lösen Sie mit einem Ablauf. Dort steuern {ui("Wenn/Sonst")} und {ui("Auswahl")} den Weg; {ui("Seiten trennen")} und {ui("Zusammenführen")} bearbeiten Seiten (siehe <a href="ablaeufe.html">Abläufe</a>).</li>
</ul>

<h2 id="bildaufbereitung">Texterkennung und Bildaufbereitung</h2>
<table>
  <tr><th>Thema</th><th>Verhalten</th></tr>
  <tr><td>Engine</td><td>Apple Vision auf dem iPad, Erkennungsstufe „genau“. Prüfregeln und Zonen nutzen je Seite dasselbe Ergebnis. Nur die Auto-Drehung braucht bei Seiten, die nicht eindeutig aufrecht lesbar sind, zusätzliche Durchgänge (siehe unten).</td></tr>
  <tr><td>Sprachen</td><td>Englisch und Deutsch. Eine Einstellung dafür gibt es nicht.</td></tr>
  <tr><td>Sprachkorrektur</td><td>Aus. Seriennummern, Bestell- und Lieferscheinnummern werden nicht zu Wörtern „verbessert“.</td></tr>
  <tr><td>Auto-Drehung</td><td>Die App liest die Seite aufrecht. Ist das Ergebnis klar lesbar (Textwert ab 40; ein normales Dokument erreicht mehrere Hundert), bleibt die Seite. Sonst liest sie die Seite um 90°, 180° und 270° gedreht und nimmt die Ausrichtung mit dem besten Ergebnis. Die Seite wird nur gedreht, wenn eine Drehung das Ergebnis verbessert. Seiten ohne erkannten Text (zum Beispiel leere Seiten) bleiben deshalb unverändert. Die Drehung steckt im PDF. Ist {ui("Seiten automatisch drehen")} aus, liest die App die Seiten, wie sie kommen.</td></tr>
  <tr><td>Zuschnitt bei Dateien</td><td>Beim Import einer Datei (Kamera-lose Geräte, Test) schneidet die App gleichmäßige helle Ränder ab, etwa die weiße Fläche um ein in eine Hochformat-PDF-Seite eingebettetes Foto. Kamera-Scans schneidet die Dokumentenkamera selbst zu; die App schneidet sie nicht nach. Füllt der Inhalt fast die ganze Seite, bleibt das Bild unverändert.</td></tr>
  <tr><td>Import-Auflösung</td><td>PDF-Seiten werden mit bis zu 2200 Pixeln an der langen Seite gerendert.</td></tr>
  <tr><td>PDF-Erzeugung</td><td>Jede Seite wird auf bis zu 2200 Pixel an der langen Seite verkleinert (etwa 200 dpi bei A4) und als JPEG mit Qualität 0,7 eingebettet. Die Seite im PDF hat A4-Größe, bei Querformat A4 quer; das Bild wird mittig und im Seitenverhältnis eingepasst. Die Texterkennung läuft vorher auf dem Original in voller Auflösung. Das PDF besteht aus den Seitenbildern.</td></tr>
  <tr><td>Wo läuft das?</td><td>Alles auf dem iPad. Kein Bild und kein Text geht dafür an einen fremden Dienst.</td></tr>
</table>
<p>Sichere Ergebnisse bekommen Sie bei gedrucktem Text, aufrecht liegender Seite und einer Formatmaske, die den erwarteten Aufbau beschreibt. Handschrift und sehr kleine oder ungewöhnliche Schriften erkennt die Texterkennung nicht zuverlässig. Für andere Schriften oder Sprachen gibt es keine Einstellung.</p>

<h2 id="dateinamen">Dateinamen mit Zonenwerten</h2>
<p>Zonenwerte stehen als Variablen im Vorgang. Sie setzen sie im Zustellziel des Schritts in {ui("Dateiname")} oder {ui("Unterordner")} ein, etwa
<code>{{workflowName}}_{{var:Lieferscheinnummer}}.pdf</code> oder <code>Wareneingang/{{var:Lieferscheinnummer}}</code>. Voreingestellt ist <code>{{workflowName}}_{{stepName}}_{{yyyy-MM-dd_HHmmss}}.pdf</code>.</p>
<table>
  <tr><th>Frage</th><th>Antwort</th></tr>
  <tr><td>Wann setzt die App den Namen ein?</td><td>Beim Abschließen, mit den dann gültigen Werten. Was die Person im Bestätigungsblatt korrigiert hat, steht im Dateinamen.</td></tr>
  <tr><td>Wie muss der Name geschrieben sein?</td><td>Genau wie der Variablenname der Zone, mit Groß- und Kleinschreibung. <code>{{field:Name}}</code> ist eine andere Schreibweise für <code>{{var:Name}}</code>.</td></tr>
  <tr><td>Welche Zeichen ersetzt die App im Wert?</td><td>Die Zeichen <code>/ \\ : * ? &quot; &lt; &gt; | # % &amp; {{ }}</code> sowie Zeilenumbrüche und Steuerzeichen werden zu „-“. Leerzeichen am Rand fallen weg. Das gilt für Werte in Dateinamen und Unterordnern.</td></tr>
  <tr><td>Was passiert bei einem leeren Wert?</td><td>War die Zone leer (zum Beispiel ein optionales Feld), hängt die App an den Dateinamen eine Zeit und die ersten sechs Zeichen der Vorgangs-ID an, etwa <code>_142305_1A2B3C</code>. So überschreiben sich verschiedene Vorgänge nicht. Das gilt auch, wenn die leere Variable im Unterordner steht; die Ergänzung kommt dann trotzdem an den Dateinamen.</td></tr>
  <tr><td>Und die Endung?</td><td>Fehlt <code>.pdf</code>, hängt die App sie an. Ist der Name insgesamt leer, heißt die Datei wie der Workflow.</td></tr>
  <tr><td>Wie verhält sich {ui("Original überschreiben")}?</td><td>Bei diesem Ziel friert die App Pfad und Dateiname beim ersten Upload ein. Bei mehrphasigen Dokumenten ersetzt der Abschluss-Upload dieselbe Datei. Mit {ui("Versionen behalten")} löst die App bei jeder Phase neue Namen auf.</td></tr>
  <tr><td>Und wenn zwei Schritte denselben Variablennamen haben?</td><td>Die Variablen gelten für den ganzen Vorgang. Der zuletzt bestätigte Wert gewinnt.</td></tr>
</table>

<h2 id="ablauf-baustein">Unterschiede zum Ablauf-Baustein „Dokument scannen“</h2>
<p>Der Baustein {ui("Dokument scannen")} eines Ablaufs öffnet über {ui("Seiten, Prüfungen und OCR-Zonen")} dieselben Einstellungen wie ein Scan-Schritt (Titel {ui("Scan-Einstellungen")}). Die Verarbeitung ist dieselbe: Seitenzahl, Drehen, Prüfregeln, Zonen, Bestätigungsblatt. Es unterscheidet sich, wo die Einstellungen stehen und wie der Kiosk sich verhält.</p>
<table>
  <tr><th></th><th>Scan-Schritt (klassischer Workflow)</th><th>Baustein „Dokument scannen“</th></tr>
  <tr><td>Name, Anleitung, Erforderlich</td><td>Im Schritt</td><td>Am Baustein ({ui("Titel")}, {ui("Anleitung")}, {ui("Erforderlich")}). Im Schritt-Editor des Bausteins fehlen diese drei Felder. Ist der Titel leer, steht der Dokumentname im Kopf; ist auch der leer, „Dokument“.</td></tr>
  <tr><td>Name des Dokuments</td><td>Schrittname; steht als <code>{{stepName}}</code> bereit</td><td>{ui("Dokumentname")}; unter diesem Namen steht das Dokument für {ui("Zusammenführen")} und {ui("Senden")} bereit</td></tr>
  <tr><td>Zustellziele</td><td>Am Schritt</td><td>Am Baustein {ui("Senden")}. Ziele in den Scan-Einstellungen eines Bausteins verwendet der Ablauf nicht.</td></tr>
  <tr><td>Anleitung</td><td>Vollbild-Hinweis vor der Kamera, nur wenn eine Anleitung gesetzt ist</td><td>Steht, falls gesetzt, auf dem Bildschirm des Bausteins, darunter {ui("Scannen starten")}</td></tr>
  <tr><td>Hinweis auf die Mindestseitenzahl</td><td>Nur im Anleitungsbildschirm</td><td>Immer, wenn die Mindestzahl über 1 liegt</td></tr>
  <tr><td>Nicht erforderlich</td><td>Karte mit {ui("Optional")}; die Person lässt den Schritt unerledigt</td><td>Zusätzlicher Knopf {ui("Überspringen")}</td></tr>
  <tr><td>Abgewiesene Scans</td><td>Beliebig oft neu scannen</td><td>Einstellbar: {ui("Bei Ablehnung beliebig oft neu scannen")} oder {ui("Höchstens n Scan-Versuche")} (1 bis 10)</td></tr>
  <tr><td>Wenn die Versuche aufgebraucht sind</td><td>entfällt</td><td>Meldung „Das Dokument wurde nicht erkannt. Die Höchstzahl an Versuchen ist erreicht. Der Vorgang geht ohne dieses Dokument weiter.“ mit {ui("Weiter")}. Die Variable aus {ui("Variable „Versuche aufgebraucht“ (wird „Ja“)")} steht dann auf „Ja“ (immer „Ja“, in jeder Sprache). Ist keine Variable eingetragen, passiert das nicht.</td></tr>
  <tr><td>Was zählt als Versuch</td><td>entfällt</td><td>Nur ein Scan, den eine Prüfregel abweist. Falsche Seitenzahlen und Kamera-Fehler zählen nicht. Beim letzten erlaubten Versuch erscheint sofort die Meldung „nicht erkannt“ ohne vorherige Abweisung. Die Zählung gilt für diese Anzeige des Bausteins.</td></tr>
  <tr><td>„Scan verwerfen“ im Bestätigungsblatt</td><td>Der Schritt wird offen; die Person tippt erneut auf die Karte</td><td>Der Bildschirm bleibt stehen; die Person tippt {ui("Scannen starten")} erneut</td></tr>
  <tr><td>Erneut scannen nach Abschluss des Bausteins</td><td>Karte antippen</td><td>Mit einem Baustein {ui("Zurück zu")} zu diesem Bildschirm springen</td></tr>
  <tr><td>Werte aus Zonen</td><td>Variablen des Vorgangs</td><td>Variablen des Ablaufs (als Text)</td></tr>
  <tr><td>Checkliste und Fortschritt</td><td>Ja: Karten, Zähler, {ui("Abschließen")}</td><td>Nein: Der Ablauf führt Bildschirm für Bildschirm</td></tr>
  <tr><td>Test mit Beispieldokument</td><td>Ja, mit {ui("Ablage-Vorschau")}</td><td>Ja; ohne Ablage-Vorschau, weil die Ziele am Baustein {ui("Senden")} hängen</td></tr>
</table>
<p>Mehr zum Baustein steht unter <a href="ablaeufe.html#b-scan">Abläufe</a>. Einen klassischen Workflow wandeln Sie mit {ui("Als Ablauf")} in einen Ablauf um (siehe <a href="ablaeufe.html#umwandeln">Abläufe</a>).</p>

<h2 id="beispiele">Beispiel-Workflows</h2>
<h3>Wareneingang mit Lieferschein</h3>
<p>Ein Scan-Schritt „Lieferschein“. Der Kiosk soll nur Lieferscheine annehmen und die Nummer in den Dateinamen übernehmen.</p>
<table>
  <tr><th>Einstellung</th><th>Wert</th></tr>
  <tr><td>{ui("Schrittname")}</td><td>Lieferschein</td></tr>
  <tr><td>{ui("Anleitung")}</td><td>Legen Sie den Lieferschein flach auf den Tisch und scannen Sie alle Seiten.</td></tr>
  <tr><td>{ui("Mindestanzahl Seiten")} / {ui("Höchstanzahl Seiten")}</td><td>1 / {ui("unbegrenzt")}</td></tr>
  <tr><td>Prüf-Zone (grün) oben</td><td>Erwarteter Text <code>LIEFERSCHEIN</code>, Beschreibung „Lieferschein-Kopfzeile“</td></tr>
  <tr><td>Wert-Zone (orange)</td><td>Variablenname <code>Lieferscheinnummer</code>, Maske <code>####</code>, {ui("Pflicht")} an, Suchtoleranz 4&nbsp;%</td></tr>
  <tr><td>Zustellziel, {ui("Dateiname")}</td><td><code>Lieferschein_{{var:Lieferscheinnummer}}.pdf</code></td></tr>
</table>
<p>Ergebnis: Ein Foto der Speisekarte der Kantine wird abgewiesen, weil „LIEFERSCHEIN“ im Kopfbereich fehlt. Ein Lieferschein mit lesbarer Nummer wird ohne Rückfrage übernommen. Ist die Nummer verschmiert, erscheint das Bestätigungsblatt, und die Person tippt sie ein.</p>
<h3>Rechnung mit Bestellnummer</h3>
<p>Ein Schritt „Rechnung“ mit zwei Seiten. Er soll nur Rechnungen annehmen, die eine Bestellnummer nennen.</p>
<table>
  <tr><th>Einstellung</th><th>Wert</th></tr>
  <tr><td>{ui("Mindestanzahl Seiten")}</td><td>2</td></tr>
  <tr><td>Prüfregel für das ganze Dokument, {ui("Format-Maske verwenden")} an</td><td>Maske <code>PO-####</code>, Beschreibung „Bestellnummer“</td></tr>
  <tr><td>Wert-Zone</td><td>Variablenname <code>Rechnungsnummer</code>, Maske <code>INV-####/##</code></td></tr>
</table>
<p>Die Bestellnummer darf auf jeder Seite stehen; die Rechnungsnummer liest die App nur von Seite 1. Ein Scan mit einer Seite wird sofort verworfen („benötigt mindestens 2 Seiten“).</p>
<h3>Fahrzeugschein-Kopie</h3>
<p>Wert-Zone <code>Kennzeichen</code> mit der Maske <code>AA-AA ###</code> liest Kennzeichen wie „XY-AB 123“, aber nur dieser Form (zwei Buchstaben, Bindestrich, zwei Buchstaben, Leerzeichen, drei Ziffern). Kennzeichen anderer Länge lesen Sie besser ohne Maske, dann steht der erkannte Text als Vorschlag im Bestätigungsblatt, und die Person korrigiert ihn. Oder Sie fragen den Wert als {ui("Eingabefeld hinzufügen")} ab.</p>
<h3>Optionaler Nachweis im Ablauf</h3>
<p>Im Ablauf legen Sie einen Baustein {ui("Dokument scannen")} an und stellen {ui("Höchstens n Scan-Versuche")} auf 2. Als {ui("Variable „Versuche aufgebraucht“ (wird „Ja“)")} tragen Sie <code>NichtErkannt</code> ein. Ein späterer Baustein {ui("Wenn/Sonst")} prüft, ob <code>NichtErkannt</code> gleich „Ja“ ist, und leitet auf einen anderen Weg (zum Beispiel einen Hinweis, dass der Nachweis nachgereicht wird).</p>

<h2 id="problemloesung">Wenn etwas nicht wie erwartet läuft</h2>
<table>
  <tr><th>Beobachtung</th><th>Mögliche Ursache</th><th>Was Sie tun können</th></tr>
  <tr><td>Das Bestätigungsblatt erscheint bei jedem Scan</td><td>Eine Zone hat keine oder eine ungültige Maske; die Erkennungssicherheit lag unter 60&nbsp;%; der Wert wurde repariert; der Schritt hat {ui("Eingaben nach diesem Scan")}</td><td>Maske eintragen oder korrigieren. Mit {ui("OCR testen")} sehen Sie, ob der Treffer grün oder orange ist.</td></tr>
  <tr><td>Der Wert ist falsch (zum Beispiel ein Jahr statt der Nummer)</td><td>Die Maske trifft in der Zeile früher als bei der gewünschten Nummer</td><td>Zone enger ziehen oder genauere Maske verwenden (Präfix, Länge).</td></tr>
  <tr><td>Der Wert fehlt</td><td>Die Zone liegt neben dem Text; die Suchtoleranz ist zu klein; die Seite liegt anders als der Referenzscan; Handschrift</td><td>Zone prüfen, Suchtoleranz erhöhen, Referenzscan mit gleichem Zuschnitt neu aufnehmen. Mit {ui("Mit Beispieldokument testen …")} gegen einen echten Scan prüfen.</td></tr>
  <tr><td>Ein richtiges Dokument wird abgewiesen</td><td>Der Text steht in der Vorlage über zwei Zeilen; Schreibweise oder Tippfehler im Muster; Umlaute in einer Maske mit <code>A</code>/<code>a</code>; die Prüf-Zone ist zu eng oder die Seite verrutscht</td><td>Kürzeren Text wählen, der in einer Zeile steht, <code>?</code> statt <code>a</code> für Umlaute verwenden, Prüf-Zone größer ziehen oder {ui("Suchtoleranz")} erhöhen. Der Test nennt die Regel, die fehlschlägt.</td></tr>
  <tr><td>Ein falsches Dokument wird angenommen</td><td>Es gibt keine Prüfregel, oder sie ist zu allgemein; eine Regel mit leerem Muster oder ungültiger Maske wird übersprungen; {ui("Bereich lösen")} hat die Regel auf das ganze Dokument ausgeweitet</td><td>Prüfregel mit einem Text, der nur auf Ihrem Dokument steht; Test mit einem falschen Dokument. Der Test mit Beispieldokument zeigt übersprungene Regeln orange.</td></tr>
  <tr><td>Jeder Scan meldet „benötigt mindestens …“ oder „darf höchstens …“</td><td>Mindestzahl größer als Höchstzahl</td><td>Beide Werte unter dem Schritt prüfen.</td></tr>
  <tr><td>{ui("Weiter")} im Bestätigungsblatt bleibt grau</td><td>Ein Pflichtfeld ist leer, oder ein Wert passt nicht zur Maske (rote Zeile unter dem Feld)</td><td>Wert eintragen oder korrigieren; wenn der Wert wirklich fehlen darf, {ui("Pflicht")} ausschalten.</td></tr>
  <tr><td>Die Datei heißt <code>…_142305_1A2B3C.pdf</code></td><td>Eine Variable im Dateinamen oder im Unterordner war leer</td><td>Zone prüfen oder {ui("Pflicht")} einschalten.</td></tr>
  <tr><td>Nach dem Entfernen des Referenzscans stehen unter {ui("Dokumenten-Verifikation")} noch Regeln mit „An einen Bereich auf dem Referenzscan gebunden“</td><td>Das Entfernen löscht Wert-Zonen, Prüf-Zonen bleiben</td><td>Unter {ui("Dokumenten-Verifikation")} die Regel löschen oder mit {ui("Bereich lösen")} zu einer Regel für das ganze Dokument machen.</td></tr>
  <tr><td>Nach {ui("Referenzscan ersetzen")} sitzen Zonen falsch</td><td>Zonen bleiben an ihrer Stelle, das neue Bild hat einen anderen Zuschnitt</td><td>Zonen im Editor neu setzen; den Referenzscan wie einen echten Scan aufnehmen.</td></tr>
  <tr><td>Auf dem Mac oder im Simulator öffnet sich keine Kamera</td><td>Dort gibt es keine Dokumentenkamera</td><td>{ui("Datei auswählen")} und ein PDF oder Bild importieren.</td></tr>
</table>

<h2>Gut zu wissen</h2>
<ul>
  <li>Ein neuer Scan ersetzt alle Seiten des Schritts.</li>
  <li>Handschrift und sehr kleine oder ungewöhnliche Schriften erkennt die Texterkennung nicht zuverlässig. Legen Sie Zonen deshalb
      auf gedruckte Angaben.</li>
  <li>Auf einem Mac oder im Simulator gibt es keine Dokumentenkamera. Dort importieren Sie stattdessen ein PDF oder Bild; es wird
      genauso verarbeitet.</li>
<li>{ui("Referenzscan ersetzen")} lässt alle Zonen an ihrem Platz; {ui("Referenzscan entfernen")} löscht die Wert-Zonen, aber nicht die Prüf-Zonen. Das Referenzbild ist immer die erste Seite des gewählten Scans; die App speichert es als JPEG.</li>
<li>Zonen sind als Anteile der Seite gespeichert, nicht in Millimetern oder Pixeln. Sie gelten damit unabhängig von der Auflösung des Scans. Ändert sich das Layout Ihres Dokuments, brauchen Sie einen neuen Referenzscan.</li>
</ul>
"""

EN = f"""
<h2>What scanning does</h2>
<p>A scan step captures paper documents such as delivery notes, invoices or ID copies with the iPad camera. The iOS document camera captures the pages, the app straightens pages lying sideways, reads the text and checks whether it is the right document. Values such as a delivery note number go straight
into variables that you can use in file names or templates.</p>
<p>Text recognition and checks run entirely on the iPad (Apple Vision). No image or text is sent to an outside service for this.
Scan steps are part of the Pro tier.</p>

<h2>Create a scan workflow</h2>
<p>You create scan workflows without the setup guide, which only sets up PDF forms:</p>
<ol class="steps">
  <li>{ui("Workflows")} › <kbd>+</kbd> ({ui("Add")}) › {ui("Workflow")}. This is part of the Pro tier; in Free the app shows the license overview.
      This creates an empty workflow “New workflow” without steps. It is inactive at first and does not yet appear in the kiosk.</li>
  <li>Tap the row to open the canvas. Name the workflow under {ui("Workflow settings")} (slider icon at the top right).</li>
  <li>Insert steps (see below) and, under a step, use {ui("+ Destination")} to set where the scans go.
      More about the canvas, destinations and activating is under <a href="forms.html">Forms</a>.</li>
  <li>Turn the workflow {ui("Active")}. Without a step and a destination it cannot be activated.</li>
</ol>
<p>If a process takes longer, for example because the paper document is only completed later, turn on {ui("Multi-phase document")}
(see <a href="forms.html#multi-phase-documents">Multi-phase documents</a>).</p>

<h2>Add a scan step</h2>
<ol class="steps">
  <li>Open the workflow, tap the <kbd>+</kbd> on the connecting line, then {ui("Scan step")}.</li>
  <li>Tap the new step. Enter the step name and the instructions, e.g. “Place the delivery note flat on the table”.
      The name appears on the kiosk checklist, the instructions (if you enter any) before scanning.</li>
  <li>Decide whether the step is {ui("Required")}. With {ui("Minimum pages")} (1 to 50) and {ui("Maximum pages")}
      (up to 100, default {ui("unlimited")}) you limit the number of pages.</li>
  <li>{ui("Auto-rotate pages")} is on: pages lying sideways are straightened before text recognition.</li>
  <li>In a multi-phase workflow there is also {ui("Re-scan in completion phase")} (on by default).</li>
  <li>Under {ui("Inputs after this scan")}, use {ui("Add input field")} to add fields that are asked together with the recognized values after the scan.
      Their values become variables.</li>
</ol>
{fig("en", "scan-canvas", "Goods receipt workflow with two scan steps", "A workflow with two scan steps: delivery note (with text recognition) and an optional damage report.", kind="crop")}

<h2 id="step-settings">All settings in the scan step</h2>
<p>Tap a scan step to open its settings. The table lists every setting with its default for a new step.</p>
<table>
  <tr><th>Setting</th><th>Default</th><th>Effect</th></tr>
  <tr><td>{ui("Step name")}</td><td>“New scan step”</td>
      <td>Appears on the kiosk checklist and in the placeholder <code>{{stepName}}</code> for file names. If the name is empty, the checklist shows “Scan”.</td></tr>
  <tr><td>{ui("Instructions")}</td><td>empty</td>
      <td>Shown on the step card (three lines at most). If set, tapping the card first opens a full-screen note. If empty, the camera opens at once.</td></tr>
  <tr><td>{ui("Required")}</td><td>on</td>
      <td>Off: the card carries the tag {ui("Optional")}, and the step may stay undone. A workflow can only be completed when all required steps are done and at least one step is done.</td></tr>
  <tr><td>{ui("Minimum pages")}</td><td>1 (adjustable 1 to 50)</td>
      <td>If a scan has fewer pages, the app discards it at once with “This document needs at least n pages.” Text recognition and checks do not run.</td></tr>
  <tr><td>{ui("Maximum pages")}</td><td>{ui("unlimited")} (adjustable up to 100)</td>
      <td>If a scan has more pages, the app discards it with “This document must not exceed n pages.” When you set it, the app raises the maximum to the minimum if you would go below it.</td></tr>
  <tr><td>{ui("Re-scan in completion phase")}</td><td>on</td>
      <td>Only appears if the workflow has {ui("Multi-phase document")} turned on. A required step with this option reopens after the interim upload; you can only complete after scanning again. Optional steps keep their state. More under <a href="forms.html#multi-phase-documents">Multi-phase documents</a>.</td></tr>
  <tr><td>{ui("Auto-rotate pages")}</td><td>on</td>
      <td>Pages lying sideways are straightened before checks, zones and PDF creation (see <a href="#image-processing">Text recognition and image processing</a>).</td></tr>
  <tr><td>{ui("Document verification")}</td><td>no checks</td>
      <td>Defines how the app recognizes the right document (see <a href="#checks">Checks in detail</a>).</td></tr>
  <tr><td>{ui("Inputs after this scan")}</td><td>none</td>
      <td>Fields the person fills in after every scan, together with the recognized values. Each field fills a variable (see <a href="variables.html">Variables</a>). If there is at least one field, the confirmation sheet appears after every accepted scan.</td></tr>
  <tr><td>{ui("OCR zones")}</td><td>no reference scan, no zones</td>
      <td>Capture, replace, remove the reference scan; edit zones (see <a href="#zone-editor">Zone editor</a>). {ui("Capture reference scan")} is part of the Pro tier.</td></tr>
  <tr><td>{ui("Test")}</td><td>–</td>
      <td>Tests the step against a sample file (see <a href="#testing-detail">Test in detail</a>).</td></tr>
  <tr><td>{ui("Delivery destinations")}</td><td>none</td>
      <td>Where the step PDF goes. Each destination has its own subfolder and file name (see <a href="#file-names">File names with zone values</a>). The flow block {ui("Scan document")} has no such section; there the block {ui("Send")} sends.</td></tr>
</table>
<details><summary>Minimum and maximum pages: what happens with contradictions?</summary>
<ul>
  <li>The page count is checked before anything else happens. A scan with the wrong page count is not saved. The person has to scan everything again.</li>
  <li>The red message stays at the bottom of the checklist until the next scan passes the page count.</li>
  <li>The {ui("Maximum pages")} control cannot be set below the minimum. If you raise the minimum above an already set maximum, however, the app does not adjust the maximum. Then every scan fails: at least 5 and at most 3 pages allows no page count. Check both values if a message “needs at least …” or “must not exceed …” does not go away.</li>
  <li>While the minimum is above 1, the maximum cannot be set back to {ui("unlimited")}. Set the minimum to 1 first.</li>
  <li>If the minimum is above 1, the instruction screen says “At least n pages expected.”</li>
</ul>
</details>
<details><summary>Inputs after this scan</summary>
<ul>
  <li>The fields appear in the same sheet as the recognized zone values, with the step name as title. Zones come first, then your input fields.</li>
  <li>{ui("Add input field")} creates a field. Swipe a row to the left to delete it. If file names or templates still refer to the variable, the app first asks with {ui("Variable still in use")}.</li>
  <li>Even if all zones are read with confidence, the sheet appears as soon as the step has an input field.</li>
</ul>
</details>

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
<p>The step also has {ui("Replace reference scan")} and {ui("Remove reference scan")}. Removing it also removes the value zones on it (check zones stay); variables that file names or templates
refer to stay empty afterwards. Remove a single zone in the inspector with {ui("Delete zone")} or {ui("Delete check zone")}.</p>

<h2 id="zone-editor">The zone editor in detail</h2>
<p>{ui("Edit OCR zones")} opens the reference scan with all zones. In landscape the inspector sits on the right, in portrait at the bottom. At 100% the whole document is visible.</p>
<table>
  <tr><th>What you want to do</th><th>How</th></tr>
  <tr><td>Draw a value zone</td><td>Choose {ui("Value zone")} at the top, then drag a rectangle with your finger. The zone is orange. The app does not create a rectangle smaller than 2% of the page width or 1% of the page height.</td></tr>
  <tr><td>Draw a check zone</td><td>Choose {ui("Check zone")} at the top, then drag. The zone is green. If you open the editor with {ui("Add document check — draw the area on the reference scan")}, {ui("Check zone")} is already selected.</td></tr>
  <tr><td>Select a zone</td><td>Tap the zone. The selected zone gets an outline in the accent color; the inspector shows its settings and reappears if it was hidden.</td></tr>
  <tr><td>Move or resize a zone</td><td>Drag the zone (move) or drag the round handle at the bottom right (size). If a drag starts on an existing zone, it moves that zone instead of drawing a new one.</td></tr>
  <tr><td>Zoom</td><td>Pinch with two fingers or tap {ui("Zoom in")} and {ui("Zoom out")} at the bottom. Zoom from 100 to 600%; {ui("Fit")} restores 100%.</td></tr>
  <tr><td>Scroll in the zoomed document</td><td>Turn on {ui("Pan")}. While it is off, a one-finger drag draws instead of scrolling.</td></tr>
  <tr><td>Rotate the reference scan</td><td>{ui("Rotate left")} or {ui("Rotate right")}: the stored image and all zones rotate with it. The app saves this at once and discards the test result.</td></tr>
  <tr><td>More room</td><td>{ui("Hide inspector")} at the top right. It comes back when you tap a zone.</td></tr>
  <tr><td>Check the result</td><td>{ui("Test OCR")}. The button is gray while there are neither zones nor check zones. Details under <a href="#testing-detail">Test in detail</a>.</td></tr>
</table>
<h3 id="zone-settings">Settings of a value zone</h3>
<table>
  <tr><th>Setting</th><th>Default</th><th>Effect</th></tr>
  <tr><td>{ui("Variable name")}</td><td>empty (the zone carries the label “?” in the editor)</td>
      <td>Name of the variable the value goes into. You use it as <code>{{var:Name}}</code> in file names and templates. Upper and lower case matter. Give every zone a name; with an empty name no file name can use the value. If templates refer to a variable that no longer exists (for example after renaming a zone), the inspector warns in orange.</td></tr>
  <tr><td>{ui("Format mask")}</td><td>empty</td>
      <td>Describes what the value looks like (see <a href="#format-masks">Format masks</a>). <strong>Without a mask the app never reads automatically:</strong> it only shows the recognized text as a suggestion in the confirmation sheet.</td></tr>
  <tr><td>{ui("Required")}</td><td>on</td>
      <td>In the confirmation sheet a required field must not stay empty; {ui("Next")} is gray then. Off: the field may stay empty. An unrecognized required zone does <em>not</em> reject the scan. The person types the value.</td></tr>
  <tr><td>{ui("Search tolerance")}</td><td>4% of the page (slider 0 to 15%)</td>
      <td>Enlarges the zone on every edge in case the page has shifted (see above).</td></tr>
  <tr><td>{ui("Delete zone")}</td><td>–</td>
      <td>Removes the zone at once. If a file name, subfolder or list column still refers to its variable, {ui("Variable still in use")} asks with {ui("Remove anyway")} and {ui("Cancel")}. If you remove it anyway, these parts stay empty when sending.</td></tr>
</table>
<p>A check zone has {ui("Description")}, {ui("Expected text (case-insensitive)")} or {ui("Expected mask")}, {ui("Use format mask")}, {ui("Search tolerance")} (default 6%) and {ui("Delete check zone")}. More under <a href="#checks">Checks in detail</a>.</p>

<h2 id="zone-reading">How the app reads a zone value</h2>
<p>Text recognition reads each page once and returns text lines with their position. For each value zone the app then searches like this. Steps 2 and 3 apply first to the rectangle as you drew it and are then repeated for the rectangle enlarged by the search tolerance. Only if both yield nothing does step 4 follow.</p>
<ol class="steps">
  <li><strong>Collect matching lines.</strong> A line belongs to the zone if it overlaps it. If only a small part of the line lies in the zone and its center is far from the center of the zone, it does not count. The lines that lie best inside the zone come first. The app collects the lines separately for the drawn rectangle and for the enlarged rectangle.</li>
  <li><strong>Direct hit.</strong> If the text of a line fits the mask, the app takes the first matching part of that line. It keeps it exactly as it stands in the document. If the recognition confidence is below 60%, the app asks for confirmation.</li>
  <li><strong>Join lines.</strong> If at least two lines are in the zone, the app joins them with spaces and searches the mask in the result. This hit needs no confirmation.</li>
  <li><strong>Repair reading errors.</strong> If nothing is found, the app tries (first in the drawn, then in the enlarged rectangle) fragments separated by spaces and replaces typical mix-ups. Where the mask asks for a digit, O/o become 0, I/l/| become 1, S/s become 5, B becomes 8, Z/z become 2 and G becomes 6. Where it asks for a letter, 0 becomes O, 1 becomes I, 5 becomes S and 8 becomes B. A repaired value always needs confirmation.</li>
  <li><strong>Nothing found.</strong> The confirmation sheet shows the field empty or with the recognized raw text as a suggestion. The person types the value.</li>
</ol>
<table>
  <tr><th>Result</th><th>In the kiosk</th><th>In the test (display)</th></tr>
  <tr><td>Direct hit, confident recognition</td><td>Value is accepted silently if no other field needs the sheet</td><td>Green check mark</td></tr>
  <tr><td>Direct hit, confidence below 60%</td><td>Confirmation sheet</td><td>Orange question mark</td></tr>
  <tr><td>Joined lines</td><td>Value is accepted silently</td><td>Green check mark</td></tr>
  <tr><td>Repaired value</td><td>Confirmation sheet</td><td>Orange question mark</td></tr>
  <tr><td>No match, text recognized</td><td>Confirmation sheet, field prefilled with the raw text (the whole recognized text line)</td><td>Red: “No match, raw text: …” (sample test) or “No match: …” ({ui("Test OCR")})</td></tr>
  <tr><td>Nothing recognized</td><td>Confirmation sheet, field empty (or the earlier value of the variable, if there is one)</td><td>Red: “Nothing recognized — manual entry in the kiosk” (sample test) or “Nothing recognized” ({ui("Test OCR")})</td></tr>
  <tr><td>Mask empty or invalid</td><td>Confirmation sheet, field prefilled with the raw text of the best line in the drawn rectangle; input is not checked if the mask is invalid</td><td>Red, as for “No match” or “Nothing recognized”</td></tr>
</table>
<p>The confirmation sheet always shows <em>all</em> zones of the step, including confidently read ones, followed by your input fields. It cannot be swiped away: the person taps {ui("Next")} or {ui("Discard scan")}. Required fields carry a red asterisk. If a value does not fit the mask, a red line appears below it, “The value does not match the expected format (mask).”, and {ui("Next")} stays gray. A purely numeric mask opens the numeric keypad.</p>
<h3>Examples</h3>
<table>
  <tr><th>Mask</th><th>Text in the document</th><th>Result</th></tr>
  <tr><td><code>####</code></td><td>Delivery note no. 4711</td><td><code>4711</code>, accepted silently</td></tr>
  <tr><td><code>####</code></td><td>Date 12.03.2026 No. 4711 (all one line)</td><td><code>2026</code>: the app takes the first hit from the left. Draw the zone tighter around the number or use a more specific mask such as <code>PO-####</code>.</td></tr>
  <tr><td><code>####</code></td><td>123456</td><td><code>1234</code>: the mask does not have to end at a word boundary.</td></tr>
  <tr><td><code>####</code></td><td>4l71 (small L read)</td><td><code>4171</code>, with confirmation</td></tr>
  <tr><td><code>PO-####</code></td><td>PO-47O1</td><td><code>PO-4701</code>, with confirmation</td></tr>
  <tr><td><code>PO-####</code></td><td>P0-4711 (zero instead of O)</td><td>no match: the app does not repair the letters of the mask itself. The sheet appears with the raw text.</td></tr>
  <tr><td><code>INV-####/##</code></td><td>inv-2026/07</td><td><code>inv-2026/07</code>: case is ignored when searching, the value stays as it is in the document.</td></tr>
  <tr><td><code>AA-AA ###</code></td><td>XY-AB 123</td><td><code>XY-AB 123</code> when read directly. If a mask contains a space, the app repairs nothing, because it only repairs fragments without spaces.</td></tr>
  <tr><td>(empty)</td><td>Muster GmbH</td><td>Raw text “Muster GmbH” as a suggestion in the sheet; the person confirms</td></tr>
</table>

<h2>Search tolerance of zones</h2>
<p>Scanned pages never sit exactly like the reference scan. So that a zone still hits, the app searches slightly beyond its edge.
You set how far with the {ui("Search tolerance")} slider in the inspector. It shows the value as a share of the page, e.g. {ui("Search tolerance: 4% of the page")}:
the rectangle is enlarged on every edge by that share of the page width or height.</p>
<ul>
  <li>The slider ranges from 0 to 15%.</li>
  <li>Default for a {ui("Value zone")}: <strong>4%</strong>. For a {ui("Check zone")}: <strong>6%</strong>.</li>
  <li>Too small: if the page shifts slightly or lies crooked, the text is missed and the value stays empty or the check fails.</li>
  <li>Too large: the zone picks up text from the neighborhood. Verify with {ui("Test OCR")}.</li>
</ul>
{fig("en", "scan-zonen", "Zone editor with a value zone and a check zone on a delivery note", "Zone editor: the check zone in green, the value zone for the delivery note number in orange.")}
<div class="box"><b>Zones on page 1 only.</b> Zones and check areas apply to the first page of the reference scan. If important details
are on later pages, use a second scan step or a check without a fixed area.</div>

<h2 id="format-masks">Format masks</h2>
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
<h3 id="mask-behavior">How masks behave</h3>
<table>
  <tr><th>Question</th><th>Answer</th></tr>
  <tr><td>Upper and lower case</td><td>Letters you write without special meaning (such as <code>INV-</code>) are compared regardless of case. The character <code>A</code>, however, requires an uppercase letter. <code>a</code> accepts both.</td></tr>
  <tr><td>Umlauts</td><td><code>A</code> and <code>a</code> only know the letters A to Z. Ä, Ö, Ü and ß do not count as letters. Use <code>?</code> for them.</td></tr>
  <tr><td>Digits</td><td><code>#</code> only takes the digits 0 to 9.</td></tr>
  <tr><td>Spaces</td><td>A space in the mask stands for a space in the text. <code>?</code> does not take a space.</td></tr>
  <tr><td>Any run <code>*</code></td><td>The run is “as short as possible”. In the middle of a mask it is useful (<code>A*-##</code>); at the end it takes nothing extra when reading a value. With <code>*</code> in the mask the app does not repair reading errors, and the uppercase check for <code>A</code> does not apply.</td></tr>
  <tr><td>Fixed text with the letters A or a</td><td>In a mask <code>A</code> and <code>a</code> are placeholders. If a fixed word such as “Acceptance” has to appear, write <code>\\Accept\\ance</code>: a <code>\\</code> before every A and a. For plain text, turn {ui("Use format mask")} off.</td></tr>
  <tr><td>A literal <code>#</code>, <code>A</code>, <code>a</code>, <code>?</code> or <code>*</code></td><td>Put <code>\\</code> in front. <code>\\#</code> looks for a real “#”. The character after <code>\\</code> is always meant literally.</td></tr>
  <tr><td>Invalid mask</td><td>A mask ending in <code>\\</code> is invalid. A value zone then does not read automatically and accepts any input. A check with an invalid mask is skipped by the app without notice; the test shows it as “Ignored (pattern empty or invalid)”.</td></tr>
  <tr><td>Where do masks apply?</td><td>In value zones, in checks (switch {ui("Use format mask")}) and in the input fields of steps and of the run start.</td></tr>
</table>

<h2>Reject wrong documents</h2>
<p>Under {ui("Document verification")} you define how the app recognizes the right document. Each check has a description (shown when
it fails) and a text or mask that must appear in the document. With a check zone the text must be inside that area, otherwise anywhere
in the document. The text is searched without regard to upper or lower case. With
{ui("Use format mask")} a mask applies instead (see above). {ui("Detach area")} turns an area-bound check back into a check for the whole document.</p>
<p>The scan is accepted only if <b>every</b> check matches. Otherwise the kiosk says {ui("This does not look like the expected document")}, lists what is missing and offers {ui("Scan again")}. The pages of a rejected scan are not saved.</p>
{fig("en", "scan-abweisung", "Kiosk message: This does not look like the expected document", "A wrong document is rejected before it is stored anywhere.")}
<h3>Scan attempts</h3>
<p>In the flow block {ui("Scan document")} you set how often someone may rescan a rejected document. The default is
{ui("Rescan as often as needed when rejected")}. With {ui("At most n scan attempts")} (1 to 10) you limit it. Once the attempts are used up,
the process continues without the document, and a variable is set to “Ja” (the app uses this value in every language). You enter its name under {ui("Variable “attempts used up” (becomes “Ja”)")};
a later block can evaluate it. More under <a href="flows.html">Flows</a>.</p>

<h2 id="checks">Checks in detail</h2>
<p>A check requires that a text or pattern appears in the scan. There are two kinds:</p>
<ul>
  <li><strong>For the whole document.</strong> The text may be anywhere on any page of the scan.</li>
  <li><strong>For an area (check zone).</strong> The text must be inside a rectangle you drew on the reference scan. The app checks the first page of the scan for this.</li>
</ul>
<table>
  <tr><th>Setting</th><th>Default</th><th>Effect</th></tr>
  <tr><td>{ui("Description")}</td><td>empty</td>
      <td>Appears in the rejection (“Not found in the scan: …”). If empty, the message names the searched text instead. Write a description the person understands, such as “Delivery note header”.</td></tr>
  <tr><td>{ui("Required text (case-insensitive)")}</td><td>empty</td>
      <td>The text must appear as part of a recognized line. Several spaces in a row count as one.</td></tr>
  <tr><td>{ui("Use format mask")}</td><td>off</td>
      <td>On: the text field becomes {ui("Required mask")}. The pattern then has to fit the mask and may stand in the middle of a line. The rules for masks are above under <a href="#format-masks">Format masks</a>.</td></tr>
  <tr><td>{ui("Bound to an area on the reference scan")} / {ui("Detach area")}</td><td>no area</td>
      <td>{ui("Detach area")} turns a check zone into a check for the whole document. The rectangle is lost.</td></tr>
  <tr><td>{ui("Search tolerance")} (check zone only)</td><td>6% of the page (0 to 15%)</td>
      <td>Enlarges the area on every edge so that a slightly shifted page still matches.</td></tr>
</table>
<h3>How the app checks</h3>
<ol class="steps">
  <li>The app first checks the page count, then (if on) rotates the pages, then checks the rules.</li>
  <li>Each rule checks every recognized <strong>text line on its own</strong>. If your text is spread over two lines in the document, the app does not find it. What counts as one line is decided by text recognition. So only put text into checks that stands on one line, such as “DELIVERY NOTE” or “Invoice number”.</li>
  <li>A rule for the whole document is met as soon as one line on any page matches. A check zone is met if a line inside the area (plus tolerance) on the first page matches.</li>
  <li>The scan is accepted only if <strong>all</strong> rules are met. The order does not matter.</li>
  <li>Rules with an empty pattern or an invalid mask are skipped. So a typo in the mask does not block the kiosk, but it does not protect against wrong documents either. The sample document test shows such rules in orange.</li>
  <li>As soon as one rule fails, the app reads no zones, creates no PDF and saves nothing.</li>
</ol>
<table>
  <tr><th>Rule</th><th>Kind</th><th>Matches</th><th>Does not match</th></tr>
  <tr><td><code>Delivery note</code></td><td>Text, whole document</td><td>“DELIVERY NOTE No. 4711”, “My delivery note”</td><td>“Delivery-note”, “Delivery”</td></tr>
  <tr><td><code>Delivery note No</code></td><td>Text, whole document</td><td>“DELIVERY&nbsp;&nbsp;NOTE NO. 4711” (two spaces)</td><td>“Delivery note” on one line and “No” on the next</td></tr>
  <tr><td><code>PO-####</code></td><td>Mask, whole document</td><td>“Your order PO-4711 of 12.03.”</td><td>“PO-47”</td></tr>
  <tr><td><code>DELIVERY NOTE</code></td><td>Check zone, top right</td><td>The words are inside the drawn area</td><td>The words are at the bottom of the page</td></tr>
</table>
<h3>Add and remove checks</h3>
<ul>
  <li><strong>With a reference scan:</strong> {ui("Add document check — draw the area on the reference scan")} opens the zone editor in {ui("Check zone")} mode. In this case a rule without an area only arises through {ui("Detach area")}.</li>
  <li><strong>Without a reference scan:</strong> {ui("Add document check (matches anywhere — capture a reference scan to draw an area)")} creates a rule for the whole document.</li>
  <li>Remove: swipe the row to the left, or in the zone editor use {ui("Delete check zone")}.</li>
  <li>Checks from older configurations without the switch {ui("Use format mask")} count as a mask if the pattern contains one of the characters <code>#</code>, <code>?</code>, <code>*</code> or <code>\\</code>. Otherwise they count as text.</li>
</ul>
<h3>What the person sees on a rejection</h3>
<p>The message {ui("This does not look like the expected document")} names the descriptions of the failed rules (“Not found in the scan: …”) and says the pages were not saved. {ui("Scan again")} restarts the step (with the instruction screen if there are instructions). {ui("Cancel")} closes the message; the step stays as it was. If the person had already completed the step, the earlier good scan stays. In the classic scan step there is no upper limit on attempts. In the flow block you can limit them (see <a href="#flow-block">Differences from the flow block</a>).</p>

<h2 id="testing">Test with a sample document</h2>
<p>In the scan step, under {ui("Test")}, choose {ui("Test with a sample document…")} and a PDF, JPEG or PNG file. The app runs the
real processing (rotate, check, read zones) and shows whether the document would be accepted or rejected, which values it recognized
and what the file name would look like. Nothing is uploaded.</p>

<h3 id="testing-detail">Test in detail</h3>
<p>There are two tests. Both run the real processing; nothing is uploaded.</p>
<table>
  <tr><th></th><th>{ui("Test OCR")} in the zone editor</th><th>{ui("Test with a sample document…")} in the step</th></tr>
  <tr><td>Tests against</td><td>the reference scan</td><td>a PDF, JPEG or PNG file you choose</td></tr>
  <tr><td>Rotate pages</td><td>off</td><td>as set on the step</td></tr>
  <tr><td>Check page count</td><td>no</td><td>yes, against minimum and maximum</td></tr>
  <tr><td>Checks and zones</td><td>yes</td><td>yes</td></tr>
  <tr><td>Inputs after this scan, confirmation sheet</td><td>no</td><td>no</td></tr>
  <tr><td>Storage preview</td><td>no</td><td>yes, with the step's destinations</td></tr>
  <tr><td>Where is the result?</td><td>in the inspector under {ui("Test result")}</td><td>in a sheet {ui("Test result")} with {ui("Done")}</td></tr>
</table>
<p>The result sheet of the sample document test contains:</p>
<ul>
  <li>{ui("Document accepted")} or {ui("Document REJECTED — the kiosk would ask for a re-scan")}. Below are the page count message and every check that was not found (“Not found: …”, for a check zone with the addition “(in the marked area)”) as well as “n page(s) processed (after auto-rotate)”.</li>
  <li>Checks with an empty pattern or invalid mask in orange (“Ignored (pattern empty or invalid)”). In the kiosk the app skips them without notice.</li>
  <li>{ui("Extracted values")}: per zone <code>{{var:Name}}</code> and the value. Green is a confident hit. Orange (“… — the kiosk user would confirm this”) needs confirmation in the kiosk. Red shows “No match, raw text: …” or “Nothing recognized — manual entry in the kiosk”. Zone values also appear if the document was rejected.</li>
  <li>{ui("Storage preview")}: the path and file name as they would turn out with the zone values read. Variables from other steps, from start inputs and from {ui("Inputs after this scan")} stay empty there; they only resolve in a real process.</li>
</ul>
<p>{ui("Test OCR")} shows in the inspector under {ui("Test result")} first “Document accepted — all checks passed” or, for each failed rule, “Invalid document: … not found”. Below that, each zone shows its variable name with the value (green: confident, orange with a question mark: the kiosk would ask for confirmation) or in red “No match: …” or “Nothing recognized”. Here too the zone values appear when the document is rejected.</p>
<p>Test with a real capture (photo or scanned PDF), not only with the reference scan: the reference scan hits the zones by definition, a real scan shows whether the search tolerance is enough. The app renders PDF files page by page; it cuts off light margins first (see <a href="#image-processing">Image processing</a>).</p>

<h2 id="kiosk-process">What it looks like in the kiosk</h2>
<ol class="steps">
  <li>The checklist shows each step as a card with number, name, instructions and the tag {ui("Optional")} if it is not required. At the top are a progress bar and a counter “done/steps”. The person taps the card ({ui("Scan")}).</li>
  <li>If the step has {ui("Instructions")}, a full-screen note appears with step name, instructions and (if the minimum is above 1) “At least n pages expected.”. {ui("Start scanning")} opens the camera, {ui("Back")} returns to the checklist. Without instructions the camera opens at once.</li>
  <li>The camera is the iOS document camera (VisionKit): it detects the edges, corrects the perspective and captures several pages. Where there is no document camera, the app offers {ui("Choose file")} (PDF, JPEG or PNG) instead.</li>
  <li>After the scan the app checks the page count. Then, if rotating, checks or zones are on, it shows {ui("Reading document…")}.</li>
  <li>Depending on the result it continues (see table). An accepted scan shows on the card as “n page(s) scanned — tap to scan again” with a green check mark.</li>
  <li>{ui("Complete")} is gray until all required steps are done and at least one step is done. Only {ui("Complete")} queues the PDFs for delivery. The note below says what is still missing.</li>
</ol>
<table>
  <tr><th>Situation</th><th>What happens</th></tr>
  <tr><td>The person cancels the camera</td><td>Back to the checklist. Nothing has changed.</td></tr>
  <tr><td>The camera reports an error</td><td>The camera closes, a red message at the bottom says “The scan failed. Please try again.”</td></tr>
  <tr><td>Too few or too many pages</td><td>The scan is discarded. Red: “This document needs at least n pages.” or “… must not exceed n pages.”</td></tr>
  <tr><td>A check fails</td><td>Message {ui("This does not look like the expected document")} with {ui("Scan again")} and {ui("Cancel")}. Nothing is saved, zones are not read.</td></tr>
  <tr><td>Scan accepted, all zones read with confidence, no input fields</td><td>The app saves the step PDF and takes over the values without asking anything.</td></tr>
  <tr><td>Scan accepted, at least one zone uncertain or without a match, or the step has input fields</td><td>The app saves the step PDF and shows the confirmation sheet with the step name as title. The values are only taken over with {ui("Next")}.</td></tr>
  <tr><td>The person taps {ui("Discard scan")} in the sheet</td><td>For a first scan: the step PDF is deleted, the step is open again, no values are taken over. For a re-scan of an already completed step: the new scan is not taken over, the earlier one stays.</td></tr>
  <tr><td>Re-scan of a completed step, no sheet needed</td><td>The new scan replaces the old one at once, values included.</td></tr>
  <tr><td>Re-scan of a completed step, sheet needed</td><td>The old scan stays until the person taps {ui("Next")}.</td></tr>
  <tr><td>The person taps {ui("Back")} at the top after scanning something</td><td>Question {ui("Discard captured documents?")}. {ui("Discard")} deletes the process with its scans. A process already waiting for the completion phase (multi-phase) is kept. Without scans it goes to the start without a question.</td></tr>
  <tr><td>No internet</td><td>Text recognition and checks run on the iPad. Delivery depends on the destination and goes through the queue (see <a href="connections.html">Connections</a>).</td></tr>
</table>

<h2 id="several-pages">Several pages and several documents</h2>
<ul>
  <li><strong>One scan step produces one PDF.</strong> All pages of a scan end up in that one file, in the order the camera delivers them. A re-scan replaces all pages of the step.</li>
  <li><strong>Checks for the whole document</strong> search all pages. <strong>Zones and check zones</strong> apply to the first page of the scan. The app also takes the reference scan only from the first page (if the camera delivers several pages, page 1 stays).</li>
  <li><strong>Several documents</strong> mean several steps. Each step has its own PDF, its own destinations and its own checks. All steps share the variables of the process: if two steps use the same variable name, the value confirmed later overwrites the earlier one.</li>
  <li><strong>One shared PDF</strong> from several steps comes from the export {ui("Combined PDF")} (see <a href="forms.html">Forms</a>). It joins the PDFs of the completed steps in the chosen order. An optional step that was not done is missing from it.</li>
  <li><strong>Optional documents:</strong> {ui("Required")} off. The process can then be completed without this step as long as at least one step is done.</li>
  <li><strong>Different document types in one process</strong> (a different document depending on an answer) are solved with a flow. There {ui("If/Else")} and {ui("Selection")} steer the path; {ui("Split pages")} and {ui("Merge")} handle pages (see <a href="flows.html">Flows</a>).</li>
</ul>

<h2 id="image-processing">Text recognition and image processing</h2>
<table>
  <tr><th>Topic</th><th>Behavior</th></tr>
  <tr><td>Engine</td><td>Apple Vision on the iPad, recognition level “accurate”. Checks and zones use the same result for each page. Only auto-rotate needs extra passes for pages that are not clearly readable upright (see below).</td></tr>
  <tr><td>Languages</td><td>English and German. There is no setting for this.</td></tr>
  <tr><td>Language correction</td><td>Off. Serial numbers, order numbers and delivery note numbers are not “improved” into words.</td></tr>
  <tr><td>Auto-rotate</td><td>The app reads the page upright. If the result is clearly readable (text score of 40 or more; a normal document reaches several hundred), the page stays. Otherwise it reads the page rotated by 90°, 180° and 270° and takes the orientation with the best result. A page is only rotated if a rotation improves the result. Pages without recognized text (for example blank pages) therefore stay unchanged. The rotation is in the PDF. If {ui("Auto-rotate pages")} is off, the app reads pages as they come.</td></tr>
  <tr><td>Trimming files</td><td>When you import a file (devices without a camera, the test), the app cuts off uniform light margins, such as the white area around a photo embedded in a portrait PDF page. The document camera crops camera scans itself; the app does not trim them again. If the content fills almost the whole page, the image stays unchanged.</td></tr>
  <tr><td>Import resolution</td><td>PDF pages are rendered with up to 2200 pixels on the long side.</td></tr>
  <tr><td>PDF creation</td><td>Each page is scaled down to at most 2200 pixels on the long side (about 200 dpi on A4) and embedded as a JPEG with quality 0.7. The page in the PDF is A4, or A4 landscape for landscape scans; the image is centered and fitted keeping its proportions. Text recognition runs before that, on the original at full resolution. The PDF consists of the page images.</td></tr>
  <tr><td>Where does this run?</td><td>Everything on the iPad. No image and no text goes to an outside service for this.</td></tr>
</table>
<p>You get reliable results with printed text, an upright page and a format mask that describes the expected structure. Handwriting and very small or unusual fonts are not recognized reliably. There is no setting for other scripts or languages.</p>

<h2 id="file-names">File names with zone values</h2>
<p>Zone values are variables of the process. You insert them in the step's destination under {ui("File name")} or {ui("Subfolder")}, for example
<code>{{workflowName}}_{{var:DeliveryNoteNumber}}.pdf</code> or <code>GoodsReceipt/{{var:DeliveryNoteNumber}}</code>. The default is <code>{{workflowName}}_{{stepName}}_{{yyyy-MM-dd_HHmmss}}.pdf</code>.</p>
<table>
  <tr><th>Question</th><th>Answer</th></tr>
  <tr><td>When does the app insert the name?</td><td>On completing, with the values valid then. What the person corrected in the confirmation sheet is in the file name.</td></tr>
  <tr><td>How must the name be written?</td><td>Exactly like the variable name of the zone, with upper and lower case. <code>{{field:Name}}</code> is another spelling of <code>{{var:Name}}</code>.</td></tr>
  <tr><td>Which characters does the app replace in the value?</td><td>The characters <code>/ \\ : * ? &quot; &lt; &gt; | # % &amp; {{ }}</code> as well as line breaks and control characters become “-”. Spaces at the edges are dropped. This applies to values in file names and subfolders.</td></tr>
  <tr><td>What happens with an empty value?</td><td>If the zone was empty (for example an optional field), the app appends a time and the first six characters of the process ID to the file name, such as <code>_142305_1A2B3C</code>. So different processes do not overwrite each other. This also applies if the empty variable is in the subfolder; the addition still goes to the file name.</td></tr>
  <tr><td>And the extension?</td><td>If <code>.pdf</code> is missing, the app appends it. If the whole name is empty, the file is named like the workflow.</td></tr>
  <tr><td>How does {ui("Overwrite original")} behave?</td><td>With this destination the app freezes path and file name at the first upload. For multi-phase documents the final upload replaces the same file. With {ui("Keep versions")} the app resolves new names in every phase.</td></tr>
  <tr><td>And if two steps have the same variable name?</td><td>Variables apply to the whole process. The value confirmed last wins.</td></tr>
</table>

<h2 id="flow-block">Differences from the flow block “Scan document”</h2>
<p>The block {ui("Scan document")} of a flow opens the same settings as a scan step through {ui("Pages, checks and OCR zones")} (title {ui("Scan settings")}). The processing is the same: page count, rotating, checks, zones, confirmation sheet. What differs is where the settings are and how the kiosk behaves.</p>
<table>
  <tr><th></th><th>Scan step (classic workflow)</th><th>Block “Scan document”</th></tr>
  <tr><td>Name, instructions, required</td><td>In the step</td><td>On the block ({ui("Title")}, {ui("Instructions")}, {ui("Required")}). The block's step editor does not have these three fields. If the title is empty, the document name is in the header; if that is empty too, “Document”.</td></tr>
  <tr><td>Name of the document</td><td>Step name; available as <code>{{stepName}}</code></td><td>{ui("Document name")}; the document is available under this name for {ui("Merge")} and {ui("Send")}</td></tr>
  <tr><td>Delivery destinations</td><td>On the step</td><td>On the block {ui("Send")}. The flow does not use destinations in a block's scan settings.</td></tr>
  <tr><td>Instructions</td><td>Full-screen note before the camera, only if instructions are set</td><td>Shown, if set, on the block's screen, with {ui("Start scanning")} below</td></tr>
  <tr><td>Note on minimum pages</td><td>Only in the instruction screen</td><td>Always when the minimum is above 1</td></tr>
  <tr><td>Not required</td><td>Card with {ui("Optional")}; the person leaves the step undone</td><td>Extra button {ui("Skip")}</td></tr>
  <tr><td>Rejected scans</td><td>Rescan as often as needed</td><td>Adjustable: {ui("Rescan as often as needed when rejected")} or {ui("At most n scan attempts")} (1 to 10)</td></tr>
  <tr><td>When attempts are used up</td><td>n/a</td><td>Message “The document was not recognized. The maximum number of attempts has been reached. The process continues without this document.” with {ui("Next")}. The variable from {ui("Variable “attempts used up” (becomes “Ja”)")} is then “Ja” (always “Ja”, in every language). If no variable is entered, this does not happen.</td></tr>
  <tr><td>What counts as an attempt</td><td>n/a</td><td>Only a scan rejected by a check. Wrong page counts and camera errors do not count. At the last allowed attempt the “not recognized” message appears right away, without the rejection before it. The count applies to this display of the block.</td></tr>
  <tr><td>“Discard scan” in the confirmation sheet</td><td>The step becomes open; the person taps the card again</td><td>The screen stays; the person taps {ui("Start scanning")} again</td></tr>
  <tr><td>Scan again after the block is finished</td><td>Tap the card</td><td>Jump back to this screen with a block {ui("Back to")}</td></tr>
  <tr><td>Values from zones</td><td>Variables of the process</td><td>Variables of the flow (as text)</td></tr>
  <tr><td>Checklist and progress</td><td>Yes: cards, counter, {ui("Complete")}</td><td>No: the flow leads screen by screen</td></tr>
  <tr><td>Test with a sample document</td><td>Yes, with {ui("Storage preview")}</td><td>Yes; without storage preview, because the destinations hang on the block {ui("Send")}</td></tr>
</table>
<p>More on the block is under <a href="flows.html#b-scan">Flows</a>. You convert a classic workflow into a flow with {ui("As flow")} (see <a href="flows.html#convert">Flows</a>).</p>

<h2 id="examples">Example workflows</h2>
<h3>Goods receipt with a delivery note</h3>
<p>One scan step “Delivery note”. The kiosk should accept only delivery notes and put the number into the file name.</p>
<table>
  <tr><th>Setting</th><th>Value</th></tr>
  <tr><td>{ui("Step name")}</td><td>Delivery note</td></tr>
  <tr><td>{ui("Instructions")}</td><td>Place the delivery note flat on the table and scan all pages.</td></tr>
  <tr><td>{ui("Minimum pages")} / {ui("Maximum pages")}</td><td>1 / {ui("unlimited")}</td></tr>
  <tr><td>Check zone (green) at the top</td><td>Expected text <code>DELIVERY NOTE</code>, description “Delivery note header”</td></tr>
  <tr><td>Value zone (orange)</td><td>Variable name <code>DeliveryNoteNumber</code>, mask <code>####</code>, {ui("Required")} on, search tolerance 4%</td></tr>
  <tr><td>Destination, {ui("File name")}</td><td><code>DeliveryNote_{{var:DeliveryNoteNumber}}.pdf</code></td></tr>
</table>
<p>Result: a photo of the canteen menu is rejected because “DELIVERY NOTE” is missing in the header area. A delivery note with a readable number is accepted without a question. If the number is smudged, the confirmation sheet appears and the person types it.</p>
<h3>Invoice with an order number</h3>
<p>A step “Invoice” with two pages. It should accept only invoices that name an order number.</p>
<table>
  <tr><th>Setting</th><th>Value</th></tr>
  <tr><td>{ui("Minimum pages")}</td><td>2</td></tr>
  <tr><td>Check for the whole document, {ui("Use format mask")} on</td><td>Mask <code>PO-####</code>, description “Order number”</td></tr>
  <tr><td>Value zone</td><td>Variable name <code>InvoiceNumber</code>, mask <code>INV-####/##</code></td></tr>
</table>
<p>The order number may be on any page; the app reads the invoice number only from page 1. A scan with one page is discarded at once (“needs at least 2 pages”).</p>
<h3>Vehicle registration copy</h3>
<p>A value zone <code>PlateNumber</code> with the mask <code>AA-AA ###</code> reads plates such as “XY-AB 123”, but only this shape (two letters, hyphen, two letters, space, three digits). Plates of other lengths are better read without a mask, so the recognized text appears as a suggestion in the confirmation sheet and the person corrects it. Or you ask for the value with {ui("Add input field")}.</p>
<h3>Optional proof in a flow</h3>
<p>In a flow you create a block {ui("Scan document")} and set {ui("At most n scan attempts")} to 2. As {ui("Variable “attempts used up” (becomes “Ja”)")} you enter <code>NotRecognized</code>. A later block {ui("If/Else")} checks whether <code>NotRecognized</code> equals “Ja” and leads to another path (for example a note that the proof will be handed in later).</p>

<h2 id="troubleshooting">When something does not work as expected</h2>
<table>
  <tr><th>Observation</th><th>Possible cause</th><th>What you can do</th></tr>
  <tr><td>The confirmation sheet appears on every scan</td><td>A zone has no mask or an invalid mask; recognition confidence was below 60%; the value was repaired; the step has {ui("Inputs after this scan")}</td><td>Enter or fix the mask. With {ui("Test OCR")} you see whether the hit is green or orange.</td></tr>
  <tr><td>The value is wrong (for example a year instead of the number)</td><td>The mask hits earlier in the line than the wanted number</td><td>Draw the zone tighter or use a more specific mask (prefix, length).</td></tr>
  <tr><td>The value is missing</td><td>The zone sits next to the text; the search tolerance is too small; the page lies differently than the reference scan; handwriting</td><td>Check the zone, raise the search tolerance, capture the reference scan again with the same crop. Check against a real scan with {ui("Test with a sample document…")}.</td></tr>
  <tr><td>A correct document is rejected</td><td>The text stands on two lines in the template; spelling or typo in the pattern; umlauts in a mask with <code>A</code>/<code>a</code>; the check zone is too tight or the page has shifted</td><td>Choose a shorter text that stands on one line, use <code>?</code> instead of <code>a</code> for umlauts, draw the check zone larger or raise {ui("Search tolerance")}. The test names the rule that fails.</td></tr>
  <tr><td>A wrong document is accepted</td><td>There is no check, or it is too general; a rule with an empty pattern or invalid mask is skipped; {ui("Detach area")} widened the rule to the whole document</td><td>Use a check with a text that only appears on your document; test with a wrong document. The sample document test shows skipped rules in orange.</td></tr>
  <tr><td>Every scan reports “needs at least …” or “must not exceed …”</td><td>Minimum larger than maximum</td><td>Check both values in the step.</td></tr>
  <tr><td>{ui("Next")} in the confirmation sheet stays gray</td><td>A required field is empty, or a value does not fit the mask (red line below the field)</td><td>Enter or correct the value; if the value may really be missing, turn {ui("Required")} off.</td></tr>
  <tr><td>The file is named <code>…_142305_1A2B3C.pdf</code></td><td>A variable in the file name or the subfolder was empty</td><td>Check the zone or turn {ui("Required")} on.</td></tr>
  <tr><td>After removing the reference scan, rules “Bound to an area on the reference scan” remain under {ui("Document verification")}</td><td>Removing deletes value zones, check zones stay</td><td>Delete the rule under {ui("Document verification")} or turn it into a rule for the whole document with {ui("Detach area")}.</td></tr>
  <tr><td>After {ui("Replace reference scan")} zones sit wrongly</td><td>Zones stay in place, the new image has a different crop</td><td>Set the zones again in the editor; capture the reference scan like a real scan.</td></tr>
  <tr><td>On the Mac or in the Simulator no camera opens</td><td>There is no document camera there</td><td>{ui("Choose file")} and import a PDF or image.</td></tr>
</table>

<h2>Good to know</h2>
<ul>
  <li>A new scan replaces all pages of the step.</li>
  <li>Handwriting and very small or unusual fonts are not reliably recognized. Place zones on printed details.</li>
  <li>A Mac or the Simulator has no document camera. There you import a PDF or image instead; it is processed the same way.</li>
<li>{ui("Replace reference scan")} leaves all zones in place; {ui("Remove reference scan")} deletes the value zones, but not the check zones. The reference image is always the first page of the chosen scan; the app stores it as a JPEG.</li>
<li>Zones are stored as shares of the page, not in millimeters or pixels. They therefore apply regardless of the resolution of the scan. If the layout of your document changes, you need a new reference scan.</li>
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
