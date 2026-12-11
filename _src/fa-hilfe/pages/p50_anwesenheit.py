from common import fig, ui

DE = f"""
<h2>Wofür die Anwesenheits-Station da ist</h2>
<p>Die Station ersetzt die Besucherliste auf Papier am Empfang. Besucher, Fremdfirmen oder Lieferanten tragen sich beim
{ui("Ankommen")} ein und melden sich beim {ui("Gehen")} mit Unterschrift wieder ab. Die Station zeigt jederzeit, wie viele Personen
anwesend sind. Beim Gehen entsteht ein PDF-Beleg, und auf Wunsch landet jede Buchung in einer SharePoint-Liste oder bei einem
eigenen Backend.</p>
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
  <li>Optional: {ui("Datenschutzhinweis")}, SharePoint-Liste, REST / Webhook, {ui("Auto-Abschluss")} und {ui("Dunkelmodus")} einstellen,
      dann {ui("Speichern")}.</li>
</ol>
<p>Der Editor ist von oben nach unten so aufgebaut: {ui("Allgemein")} (Name und der Schalter {ui("Aktiv")}), {ui("Symbol")}, {ui("Inaktivität")},
{ui("Kiosk-Darstellung")}, {ui("Dunkelmodus")}, {ui("Datenschutzhinweis")}, {ui("Zusatzfelder")}, {ui("Beleg-Ziele")}, {ui("SharePoint-Liste")},
{ui("REST / Webhook")}, {ui("Auto-Abschluss")}, {ui("Zeiten beim Gehen")} und {ui("Buchungen")}. Änderungen speichert die App kurz nach dem
Tippen von selbst, beim Verlassen des Editors und wenn die App in den Hintergrund geht. {ui("Speichern")} oben rechts speichert und
schließt den Editor. Aktive Workflows erscheinen als Kachel auf dem Startbildschirm. Das Einschalten von {ui("Aktiv")} verlangt
die Stufe Pro.</p>
{fig("de", "anwesenheit-canvas", "Editor der Anwesenheitsliste", "Der Editor: Name, Symbol, Inaktivität, Kiosk-Darstellung mit Logo und weiter unten Zusatzfelder, Ziele und Auto-Abschluss.")}

<h2>Kiosk-Darstellung und Inaktivität</h2>
<h3>Titel und Logo</h3>
<p>Unter {ui("Kiosk-Darstellung")} tragen Sie bei {ui("Titel im Kiosk (optional)")} die Begrüßung ein. Sie steht groß auf der Station. Ohne
eigenen Titel zeigt die Station den Namen des Workflows. Die Kachel auf dem Startbildschirm trägt immer den Namen des Workflows.</p>
<p>Das Logo holen Sie mit {ui("Logo aus Fotos wählen")} oder {ui("Logo aus Dateien importieren")} (PNG, JPEG oder ab 1.1.3 SVG). Die App verkleinert es auf höchstens
1024 Pixel und speichert es mit der Konfiguration, es wird also mit exportiert und verteilt. {ui("Logo entfernen")} löscht es nach einer Rückfrage. Im
Dunkelmodus liegt das Logo auf einer weißen Plakette, damit auch dunkle oder transparente Logos lesbar bleiben.</p>
<h3>Inaktivität</h3>
<p>Im Abschnitt {ui("Inaktivität")} legen Sie fest, wann die Station nach Ruhe zum Startbildschirm zurückkehrt. Ohne eigene Einstellung gilt
der globale Wert aus den <a href="einstellungen.html">Einstellungen</a>. Mit {ui("Eigener Timeout")} wählen Sie 1 bis 120 Minuten. Mit
{ui("Kein Timeout (nie zurücksetzen)")} bleibt die Station offen, bis sie von Hand geschlossen wird. Die Zeit einer Anwesenheitsliste hat
Vorrang vor dem globalen Wert.</p>

<h2 id="datenschutzhinweis">Datenschutzhinweis</h2>
<p>Im Abschnitt {ui("Datenschutzhinweis")} schalten Sie {ui("Datenschutzhinweis anzeigen")} ein und tragen unter
{ui("Text des Datenschutzhinweises")} Ihren Text ein. {ui("Vorlage einfügen")} füllt das Feld mit einer Vorlage. Ist schon Text da,
fragt die App vorher, ob sie ihn ersetzen soll. Die Vorlage gliedert sich nach Art. 13 DSGVO (Verantwortlicher, Zweck, Rechtsgrundlage, Empfänger, Speicherdauer, Rechte, Beschwerderecht) und enthält Platzhalter in eckigen Klammern. Ersetzen Sie sie durch Ihre
Angaben, sonst sähen Ihre Besucher sie im Kiosk. Die App warnt, solange noch Platzhalter im Text stehen. Ohne Text zeigt die Station
keinen Hinweis, auch wenn der Schalter an ist.</p>
<p>Der Hinweis erscheint nur vor dem Ankommen, bei jedem neuen Eintrag, mit {ui("Weiter")} und {ui("Abbrechen")}. Es gibt kein
Einwilligungs-Häkchen. {ui("Abbrechen")} schließt nur den Hinweis, es wird nichts angelegt. Beim Gehen erscheint der Hinweis nicht, weil
dort keine neuen Daten erhoben werden. Der Text ist Ihr Text. Die App gibt keine Rechtsberatung.</p>

<h2 id="zusatzfelder">Zusatzfelder</h2>
<p>Zusatzfelder werden beim Ankommen unter {ui("Weitere Angaben")} abgefragt, in der Reihenfolge, in der sie im Editor stehen. Mit
{ui("Zusatzfeld hinzufügen")} legen Sie ein neues Feld an. Es heißt zuerst „Neues Feld“ (bei Bedarf mit 2, 3 …). Zum Löschen wischen Sie
die Zeile nach links.</p>
{fig("de", "anwesenheit-ankommen", "Dialog „Ankommen“ mit Name, Ankunftszeit und zwei Zusatzfeldern", "Beim Ankommen: Vorname, Nachname und Ankunftszeit sind immer dabei, darunter die Zusatzfelder (hier Firma und „Besuch bei“).", kind="sheet")}
<table>
  <tr><th>Einstellung</th><th>Bedeutung</th></tr>
  <tr><td>{ui("Feldname")}</td><td>Beschriftung im Kiosk, auf dem Beleg und in der Spaltenzuordnung. Der Feldname darf nicht leer sein.</td></tr>
  <tr><td>{ui("Pflicht")}</td><td>Neue Felder sind Pflichtfelder. Der Kiosk markiert sie mit * und lässt das Eintragen erst zu, wenn sie
      ausgefüllt sind.</td></tr>
  <tr><td>{ui("Typ")}: {ui("Freitext")}</td><td>Normales Textfeld.</td></tr>
  <tr><td>{ui("Typ")}: {ui("Zahl")}</td><td>Textfeld mit Zahlen-Tastatur.</td></tr>
  <tr><td>{ui("Typ")}: {ui("Datum (Picker)")}</td><td>Datumsauswahl, vorbelegt mit dem heutigen Tag.</td></tr>
  <tr><td>{ui("Typ")}: {ui("Auswahlliste")}</td><td>Der Besucher wählt aus Ihren Optionen (<span class="ui">Option hinzufügen</span>). Leere und
      doppelte Optionen entfernt die App. Eine Auswahlliste ohne Option zeigt der Kiosk nicht an. Ein Pflichtfeld ohne Optionen warnt
      der Editor, weil sich dort nichts auswählen ließe.</td></tr>
</table>
<h3>Interner Name und reservierte Namen</h3>
<p>Der Feldname ist zugleich der Name der Variable, mit der Sie das Feld in Beleg-Zielen und in der Listen-Zuordnung verwenden
(<code>{{var:Firma}}</code>). Geschweifte Klammern und Leerraum am Rand entfernt die App. Die Namen <code>Vorname</code>, <code>Nachname</code>,
<code>arrivedAt</code>, <code>departedAt</code> und <code>autoClosed</code> sind reserviert, und kein Name darf doppelt vorkommen. Ist ein Name
vergeben oder reserviert, hängt die App „ 2“, „ 3“ … an und weist unter dem Feld darauf hin. Benennen Sie ein Feld um, ziehen Beleg-Ziele und
Listen-Spalten, die den alten Namen nutzen, automatisch mit.</p>
<p>Verweisen Beleg-Ziele oder Listen-Spalten noch auf ein Feld, das Sie löschen, fragt die App mit „Variable wird noch verwendet“ nach.
Wählen Sie {ui("Trotzdem entfernen")}, bleiben diese Teile beim Senden leer.</p>

<h2>So läuft es im Kiosk</h2>
<h3>Die Station</h3>
<p>Die Station zeigt Logo und Titel, darunter „1 Person anwesend“ bzw. „N Personen anwesend“, sobald jemand eingetragen ist, und zwei große
Knöpfe: {ui("Ankommen")} („Ich trage mich ein“) und {ui("Gehen")} („Ich melde mich ab“). Solange niemand anwesend ist, ist {ui("Gehen")} grau, und die
Station sagt: „Zum Abmelden bitte zuerst beim Ankommen eintragen.“ Ist die Liste deaktiviert und es sind noch Personen eingetragen, bleibt die
Kachel mit {ui("Nur Abmelden möglich")} stehen. Dann gibt es nur {ui("Gehen")}. Nach dem Ankommen und nach dem Gehen erscheint drei Sekunden lang eine
Bestätigung („Willkommen, Erika! Sie sind eingetragen.“ bzw. „Auf Wiedersehen, Erika! Bis bald.“).</p>
<p>Oben links hat die Station {ui("Zurück")} und führt zurück zum Startbildschirm. Ist die Station der einzige aktive Workflow
und {ui("Einziges aktives Formular automatisch öffnen")} an, entfällt der Knopf.</p>
<h3>Ankommen</h3>
<p>Ist ein Datenschutzhinweis eingestellt, erscheint er zuerst. Danach öffnet sich das Fenster {ui("Ankommen")}. Unter {ui("Ihre Angaben")}
trägt die Person Vor- und Nachnamen ein. {ui("Angekommen um")} ist mit der aktuellen Uhrzeit vorbelegt. Sie darf höchstens 5 Minuten in der
Zukunft liegen, sonst warnt die Station und lässt das Eintragen nicht zu. Unter {ui("Weitere Angaben")} folgen Ihre Zusatzfelder.
{ui("Eintragen")} wird erst aktiv, wenn Vorname, Nachname und alle Pflichtfelder ausgefüllt sind. Beim Ankommen wird nicht unterschrieben.
Wer schon etwas eingegeben hat und {ui("Abbrechen")} tippt, wird gefragt, ob die Eingaben verworfen werden sollen.</p>
<h3>Gehen</h3>
<p>Im Fenster {ui("Gehen")} wählt die Person unter {ui("Wer geht?")} ihren Eintrag. Jede Zeile zeigt Namen, Ankunftszeit und das erste ausgefüllte
Zusatzfeld. Sind mehr als 8 Personen eingetragen, erscheint oben ein Suchfeld ({ui("Name suchen")}), das Name, Ankunftszeit und Zusatzfeld durchsucht.
Danach prüft die Person die Geh-Zeit, tippt unter {ui("Unterschrift")} auf {ui("Zum Unterschreiben tippen")}, unterschreibt und tippt auf
{ui("Abschließen")}. Der Knopf wird erst aktiv, wenn ein Eintrag gewählt, unterschrieben und die Zeit gültig ist. Danach wird der Beleg erzeugt
und zugestellt. Hat eines Ihrer Beleg-Ziele eine E-Mail-Verbindung mit der Option {ui("Nach zusätzlichem Empfänger fragen")}, fragt die Station vor
dem Abschließen nach einer weiteren Adresse, die den Beleg als Blindkopie (BCC) bekommt.</p>
{fig("de", "anwesenheit-abmelden", "Abmelden: Liste der anwesenden Personen", "Beim Gehen wählt die Person ihren Eintrag aus der Liste der Anwesenden.")}

<h2 id="zeiten-beim-gehen">Zeiten beim Gehen</h2>
<p>Im Abschnitt {ui("Zeiten beim Gehen")} legen Sie fest, welche Zeiten die Person im Fenster {ui("Gehen")} ändern darf.</p>
<table>
  <tr><th>Schalter</th><th>Standard</th><th>Wirkung</th></tr>
  <tr><td>{ui("Ankunftszeit beim Gehen änderbar")}</td><td>aus</td><td>Ist er an, erscheint im Fenster {ui("Gehen")} der Abschnitt
      {ui("Ankunftszeit")} mit {ui("Angekommen um")} und dem Hinweis „Bei Bedarf die Ankunftszeit korrigieren.“ Die Person kann eine falsch
      eingetragene Ankunft berichtigen.</td></tr>
  <tr><td>{ui("Geh-Zeit beim Gehen änderbar")}</td><td>an</td><td>Ist er an, kann die Person {ui("Gegangen um")} ändern. Ist er aus, steht
      {ui("Gegangen um")} fest. Es gilt die Uhrzeit, zu der {ui("Abschließen")} getippt wird (die Anzeige aktualisiert sich jede Minute).</td></tr>
</table>
<p>Die Station prüft die Zeiten und zeigt sonst eine Meldung: „Die Geh-Zeit muss nach der Ankunft (… Uhr) liegen.“, „Die Geh-Zeit darf nicht in der
Zukunft liegen.“ und „Die Ankunftszeit darf nicht in der Zukunft liegen.“ Eine Toleranz von 5 Minuten gilt für „Zukunft“. Als Vorschlag für die
Geh-Zeit nimmt die Station die aktuelle Uhrzeit, mindestens eine Minute nach der Ankunft.</p>

<h2>Der PDF-Beleg</h2>
<p>Der Beleg trägt den Namen der Anwesenheitsliste als Titel und darunter „Anwesenheitsbeleg“. Er enthält Vorname, Nachname, Angekommen, Gegangen,
die ausgefüllten Zusatzfelder (leere werden weggelassen) und die Unterschrift. Belege sind immer hell, auch wenn die Station im
Dunkelmodus läuft. Bei automatisch oder von Hand geschlossenen Buchungen steht statt der Unterschrift der Vermerk „Automatisch abgeschlossen —
keine Unterschrift“.</p>
<h3>Beleg-Ziele</h3>
<p>Unter {ui("Beleg-Ziele")} stehen die Ziele, an die der Beleg beim Gehen geliefert wird. {ui("Beleg-Ziel hinzufügen")} legt ein Ziel an. Sie
brauchen dafür mindestens eine <a href="verbindungen.html">Verbindung</a>, sonst weist die App darauf hin. Tippen Sie ein Ziel an, um Unterordner
und Dateiname zu bearbeiten. Zum Löschen wischen Sie die Zeile nach links. Ein neues Ziel startet mit dem Unterordner
<code>Anwesenheit/{{yyyy-MM}}</code> und dem Dateinamen <code>{{workflowName}}_{{var:Nachname}}_{{yyyy-MM-dd_HHmmss}}.pdf</code>. In Ordner, Dateiname
und bei E-Mail-Zielen in Betreff und Text können Sie <code>{{var:Vorname}}</code>, <code>{{var:Nachname}}</code>, <code>{{var:arrivedAt}}</code>,
<code>{{var:departedAt}}</code> und Ihre Zusatzfelder verwenden (siehe <a href="verbindungen.html#platzhalter">Platzhalter</a>). Die App hängt vor der
Endung eine kurze Buchungs-Kennung an den Dateinamen an, damit Belege mit gleichem Nachnamen sich nicht überschreiben. Ein E-Mail-Ziel ohne
Empfänger markiert der Editor mit einem Hinweis. Ohne Beleg-Ziel entsteht kein PDF-Versand.</p>

<h2 id="sharepoint-liste">Buchungen in eine SharePoint-Liste schreiben</h2>
<p>Mit {ui("In SharePoint-Liste übertragen")} legt jedes Ankommen eine Zeile an; beim Gehen trägt die App die Geh-Zeit in dieselbe
Zeile nach, auch offline, die Übertragung holt alles nach. Die Liste legen Sie selbst in SharePoint an, die App erstellt keine Listen
(das würde die weitreichende Berechtigung Sites.Manage.All erfordern). Sie schreibt nur Einträge in die vorhandene Liste. Der Schalter
verlangt die Stufe Pro und eine SharePoint-Verbindung. Gibt es keine, weist die App darauf hin.</p>
<ol class="steps">
  <li>In Ihrer SharePoint-Website: <span class="ui">+ Neu</span> › <span class="ui">Liste</span> › <span class="ui">Leere Liste</span>, z.&nbsp;B. „Anwesenheit“.</li>
  <li>Die Spalte „Titel“ gibt es in jeder Liste. Sie nimmt den Nachnamen auf. Legen Sie eine Textspalte „Vorname“ an.</li>
  <li>Legen Sie zwei Spalten vom Typ „Datum und Uhrzeit“ an, „Ankunft“ und „Gehen“, jeweils mit <span class="ui">Uhrzeit einbeziehen</span>.
      Sonst geht die Uhrzeit verloren.</li>
  <li>Optional weitere Spalten für Ihre Zusatzfelder (Text, Zahl oder Datum).</li>
  <li>Optional eine Spalte vom Typ „Ja/Nein“, z.&nbsp;B. „Automatisch abgeschlossen“. Sie zeigt, welche Buchungen ohne Abmeldung geschlossen wurden.</li>
  <li>In der App: {ui("Listen-Zuordnung bearbeiten")} › Verbindung wählen › {ui("Listen laden")} › Liste wählen und Spalten zuordnen.</li>
</ol>
<p>Voraussetzung ist eine SharePoint-Verbindung mit eigener App-Registrierung, siehe
<a href="verbindungen.html#sharepoint">Verbindungen</a>.</p>

<h3>Der Bildschirm Listen-Zuordnung</h3>
<p>{ui("Listen-Zuordnung bearbeiten")} öffnet den Bildschirm {ui("Listen-Zuordnung")} mit diesen Abschnitten:</p>
<ul>
  <li>{ui("SharePoint-Verbindung")}: Bei {ui("Konnektor")} wählen Sie die Verbindung. {ui("Listen laden")} holt die Listen Ihrer Website.
      Wechseln Sie die Verbindung, verwirft die App Liste und Zuordnung der alten.</li>
  <li>{ui("Ziel-Liste")}: Bei {ui("Liste")} wählen Sie die Liste. Wählen Sie eine andere Liste, verwirft die App die bisherige Zuordnung.
      Hat sich die Website der Verbindung geändert, warnt die App, dass die gespeicherte Liste zur alten Website gehört. Laden Sie dann die
      Listen neu und wählen Sie die Liste noch einmal.</li>
  <li>{ui("Kern-Spalten")}: Für {ui("Vorname")}, {ui("Nachname")}, {ui("Ankunftszeit")} und {ui("Geh-Zeit")} wählen Sie je eine Spalte oder
      {ui("Keine Zuordnung")}. Die Auswahl zeigt den Anzeigenamen und in Klammern den internen Spaltennamen (Umlaute im Anzeigenamen sind
      unkritisch). Vor dem ersten Laden der Listen tippen Sie stattdessen den internen Namen ein. Die Zeiten schreibt die App als Datum
      und Uhrzeit (ISO), die Spalten sollten deshalb vom Typ „Datum und Uhrzeit“ sein.</li>
  <li>{ui("Automatisch abgeschlossen")}: siehe unten.</li>
  <li>{ui("Zusatzfelder")}: Dieser Abschnitt erscheint, sobald Sie Zusatzfelder haben. Jedes Feld ordnen Sie einer Spalte zu. Die App schreibt
      es je nach Feldtyp als Datum, Zahl oder Text. Ohne Zuordnung steht das Zusatzfeld nur auf dem Beleg.</li>
  <li>{ui("Anleitung: Liste in SharePoint anlegen")}: eine aufklappbare Anleitung mit den Schritten oben.</li>
</ul>
<p>{ui("Speichern")} übernimmt die Zuordnung. Wählen Sie Spalten, ohne dass eine gültige Liste (Website und Liste) gewählt ist, würden die
Buchungen nicht in die Liste gelangen. Die App warnt dann, und das Schließen per Wischgeste ist gesperrt. Sie können mit {ui("Verwerfen")} abbrechen, oder
{ui("Speichern")} fragt „Keine gültige Liste gewählt“ und bietet {ui("Trotzdem speichern")} bzw. {ui("Weiter bearbeiten")} an. Ein Ankommen erzeugt nur dann einen
Listen-Auftrag, wenn mindestens eine Spalte zugeordnet ist.</p>

<h3 id="auto-abgeschlossen-spalte">Die Spalte „Automatisch abgeschlossen“</h3>
<p>Im Abschnitt {ui("Automatisch abgeschlossen")} schalten Sie {ui("Auto-Abschluss in die Liste schreiben")} ein (Standard aus) und wählen bei
{ui("Ja/Nein-Spalte")} die Spalte. Die Auswahl zeigt nur Spalten vom Typ Ja/Nein. Hat die Liste keine, weist die App darauf hin: Legen Sie in
SharePoint eine an und tippen Sie {ui("Listen laden")}. Das ist nötig, weil SharePoint einen Wahr/Falsch-Wert in einer Textspalte ablehnt und dann den
ganzen Listen-Auftrag samt Geh-Zeit verwirft.</p>
<ul>
  <li>Beim Ankommen schreibt die App immer „Nein“, beim Gehen „Ja“ oder „Nein“.</li>
  <li>„Ja“ heißt: Die Buchung wurde automatisch geschlossen oder in {ui("Buchungen ansehen")} von Hand abgeschlossen. Hat die Person selbst unterschrieben,
      steht „Nein“ in der Spalte.</li>
  <li>Die Spalte ist optional. Ohne Zuordnung schreibt die App nichts.</li>
</ul>

<h2 id="rest-webhook">An ein eigenes Backend senden (REST / Webhook)</h2>
<p>Der Abschnitt {ui("REST / Webhook")} sendet jede Buchung als JSON-Ereignis an einen Webhook, etwa für n8n, Power Automate, Zapier oder eine
eigene Schnittstelle. Das geschieht ohne PDF und wird bei fehlendem Netz über die Warteschlange nachgeholt. Der Schalter
{ui("An REST-Backend übertragen")} verlangt die Stufe Pro und einen Webhook-Konnektor (siehe <a href="verbindungen.html">Verbindungen</a>). Gibt es
keinen, weist die App darauf hin. Bei {ui("Webhook-Verbindung")} wählen Sie den Konnektor. {ui("Unterschrift mitschicken")} (Standard aus)
fügt dem Check-out-Ereignis die Unterschrift an.</p>
<p>Es entsteht je ein Ereignis beim Ankommen (<code>checkin</code>) und beim Gehen (<code>checkout</code>). Beide tragen dieselbe
<code>bookingId</code>, damit Ihr Backend sie zuordnen kann. Die App legt den Inhalt beim Einreihen fest und sendet ihn unverändert, auch wenn er erst später zugestellt wird.</p>
<pre>{{
  "event": "checkout",
  "bookingId": "0F8A2C1E-…",
  "list": "Besucher",
  "firstName": "Erika",
  "lastName": "Muster",
  "arrivedAt": "2026-12-10T07:15:00Z",
  "autoClosed": false,
  "fields": {{ "Firma": "Beispiel GmbH" }},
  "departedAt": "2026-12-10T10:40:00Z",
  "signaturePngBase64": "iVBORw0KGgo…"
}}</pre>
<table>
  <tr><th>Feld</th><th>Inhalt</th></tr>
  <tr><td><code>event</code></td><td><code>"checkin"</code> oder <code>"checkout"</code></td></tr>
  <tr><td><code>bookingId</code></td><td>Kennung der Buchung (UUID), bei beiden Ereignissen gleich</td></tr>
  <tr><td><code>list</code></td><td>Name der Anwesenheitsliste (des Workflows)</td></tr>
  <tr><td><code>firstName</code>, <code>lastName</code></td><td>Vor- und Nachname</td></tr>
  <tr><td><code>arrivedAt</code></td><td>Ankunftszeit nach ISO 8601, in UTC (Endung Z)</td></tr>
  <tr><td><code>autoClosed</code></td><td><code>true</code> oder <code>false</code> (Wahrheitswert, kein Text). Beim <code>checkin</code> immer
      <code>false</code>. Beim <code>checkout</code> <code>true</code>, wenn die Buchung automatisch oder in {ui("Buchungen ansehen")} von Hand geschlossen wurde.</td></tr>
  <tr><td><code>fields</code></td><td>Objekt mit Ihren Zusatzfeldern. Der Schlüssel ist der Feldname (die Variable), der Wert der Text der Eingabe.
      Vorname, Nachname und die Zeiten stehen nicht darin.</td></tr>
  <tr><td><code>departedAt</code></td><td>Geh-Zeit, ISO 8601 in UTC. Nur beim <code>checkout</code>. Beim <code>checkin</code> fehlt der Schlüssel.</td></tr>
  <tr><td><code>signaturePngBase64</code></td><td>Unterschrift als PNG, Base64-kodiert. Nur beim <code>checkout</code>, nur mit {ui("Unterschrift mitschicken")} und
      nur, wenn die Person unterschrieben hat. Bei automatisch oder von Hand geschlossenen Buchungen fehlt der Schlüssel.</td></tr>
</table>

<h2>Vergessene Abmeldungen</h2>
<p>Der Abschnitt {ui("Auto-Abschluss")} schließt Buchungen, bei denen sich jemand nicht abgemeldet hat. {ui("Vergessene Check-outs automatisch abschließen")}
ist standardmäßig an. Eine automatisch geschlossene Buchung bekommt einen berechneten Abschluss-Zeitpunkt als Geh-Zeit, nicht die Zeit der
Prüfung. Der Beleg trägt den Vermerk „Automatisch abgeschlossen — keine Unterschrift“, und ein REST-Ereignis meldet <code>autoClosed: true</code>. Die App
prüft beim Start und jede Minute, solange sie läuft. War das iPad zum Abschluss-Zeitpunkt aus, holt sie das beim nächsten Start nach und
setzt trotzdem den berechneten Zeitpunkt als Geh-Zeit. Ist der Schalter aus, bleiben offene Buchungen offen, bis sich die Person abmeldet oder Sie sie
von Hand abschließen.</p>
<p>Bei {ui("Art des Abschlusses")} gibt es zwei Arten:</p>
<table>
  <tr><th>Art</th><th>Einstellung</th><th>Verhalten</th></tr>
  <tr><td>{ui("Zur Uhrzeit")} (Standard)</td><td>{ui("Abschluss um")}, Standard 23:59 Uhr</td><td>Offene Buchungen werden zu dieser Uhrzeit
      geschlossen, auch wer erst kurz davor gekommen ist. Kam die Person erst nach dieser Uhrzeit, gilt die Uhrzeit des Folgetags. Bei Betrieb über
      Mitternacht passt {ui("Nach Dauer")} besser.</td></tr>
  <tr><td>{ui("Nach Dauer")}</td><td>„Abschluss N Std. nach dem Check-in“, 1 bis 72 Stunden, Standard 4</td><td>Jede Buchung wird N Stunden nach ihrem Ankommen
      geschlossen, auch über Mitternacht hinweg. Wer um 23 Uhr kommt, wird bei 4 Stunden um 3 Uhr des Folgetags geschlossen.</td></tr>
</table>

<h2 id="buchungen-ansehen">Buchungen ansehen, abschließen und löschen</h2>
<p>Im Abschnitt {ui("Buchungen")} öffnet {ui("Buchungen ansehen")} den Bildschirm {ui("Buchungen")}. Er hat zwei Listen:</p>
<ul>
  <li>{ui("Offen (N)")}: alle noch nicht abgemeldeten Personen, die zuletzt Angekommenen zuerst. Jede Zeile zeigt Name und „Seit …“ mit der Ankunftszeit.
      Gibt es keine, steht dort „Keine offenen Buchungen.“</li>
  <li>{ui("Abgeschlossen (letzte N)")}: die zuletzt abgeschlossenen Buchungen, höchstens 50, die zuletzt Gegangenen zuerst. Jede Zeile zeigt
      Ankunft und Geh-Zeit. Ein orangefarbenes {ui("Auto")} kennzeichnet Buchungen, die automatisch oder von Hand geschlossen wurden.</li>
</ul>
<p>Wischen Sie eine Zeile nach links oder halten Sie sie gedrückt (Kontextmenü). Bei offenen Buchungen erscheinen {ui("Abschließen")} und {ui("Löschen")}, bei
abgeschlossenen nur {ui("Löschen")}.</p>
<ul>
  <li>{ui("Abschließen")} schließt eine offene Buchung von Hand. Als Geh-Zeit setzt die App die aktuelle Uhrzeit, mindestens eine Minute nach der Ankunft.
      Der Beleg entsteht ohne Unterschrift und mit dem Vermerk „Automatisch abgeschlossen“, die Zeile bekommt {ui("Auto")}. SharePoint-Liste und REST-Ereignis
      behandeln die Buchung wie eine automatisch geschlossene (<code>autoClosed</code> ist „Ja“ bzw. <code>true</code>).</li>
  <li>{ui("Löschen")} fragt zuerst „Buchung löschen?“. Bereits übertragene Daten (SharePoint-Zeile, REST- und Webhook-Ereignisse) bleiben bestehen.
      Noch nicht zugestellte Belege dieser Buchung werden verworfen, und die Buchung samt ihrer lokalen Dateien verschwindet vom iPad. Eine
      gelöschte offene Buchung taucht auch beim Gehen nicht mehr auf.</li>
</ul>

<h2>Dunkelmodus der Station</h2>
<p>Unter {ui("Dunkelmodus")} wählen Sie {ui("Automatisch")} (folgt der Einstellung Hell/Dunkel des iPads unter Einstellungen › Anzeige &amp; Helligkeit), {ui("Ein")} oder {ui("Aus")}.
Das gilt nur für den Anwesenheits-Bildschirm; der übrige Kiosk folgt immer dem iPad. Belege und PDFs sind immer hell.</p>

<h2>Gut zu wissen</h2>
<ul>
  <li>Wird eine Anwesenheitsliste deaktiviert, solange noch Personen eingetragen sind, bleibt die Kachel mit
      {ui("Nur Abmelden möglich")} stehen.</li>
  <li>Beim Verteilen auf andere iPads (Export oder Synchronisation) wird nur die Einrichtung übertragen, nicht die Buchungen.</li>
  <li>Ein Ankommen erzeugt nur dann sofort einen Zustell-Auftrag, wenn eine SharePoint-Liste mit Spaltenzuordnung oder REST / Webhook eingerichtet ist.
      Sonst entsteht beim Ankommen nichts. Der Beleg kommt beim Gehen.</li>
  <li>Der <a href="einstellungen.html">Bildschirmschoner</a> erscheint auch auf der Anwesenheits-Station, wenn sie der einzige aktive Workflow ist und
      sich automatisch öffnet, solange niemand etwas eingegeben hat.</li>
</ul>
"""

EN = f"""
<h2>What the attendance station is for</h2>
<p>The station replaces the paper visitor list at reception. Visitors, contractors or suppliers sign in when they
{ui("Check in")} and sign out with a signature when they {ui("Check out")}. The station always shows how many people are present.
Checking out creates a PDF receipt, and each entry can optionally go into a SharePoint list or to your own backend.</p>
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
  <li>Optional: set the {ui("Privacy notice")}, SharePoint list, REST / Webhook, {ui("Auto-close")} and {ui("Dark mode")}, then {ui("Save")}.</li>
</ol>
<p>From top to bottom the editor is built like this: {ui("General")} (name and the {ui("Active")} switch), {ui("Icon")}, {ui("Inactivity")},
{ui("Kiosk appearance")}, {ui("Dark mode")}, {ui("Privacy notice")}, {ui("Extra fields")}, {ui("Receipt destinations")}, {ui("SharePoint list")},
{ui("REST / Webhook")}, {ui("Auto-close")}, {ui("Times at check-out")} and {ui("Entries")}. The app saves changes by itself shortly after you type, when
you leave the editor and when the app goes to the background. {ui("Save")} at the top right saves and closes the editor. Active workflows appear
as a tile on the start screen. Turning on {ui("Active")} requires the Pro tier.</p>
{fig("en", "anwesenheit-canvas", "Attendance list editor", "The editor: name, icon, inactivity, kiosk appearance with logo, and further down extra fields, destinations and auto-close.")}

<h2>Kiosk appearance and inactivity</h2>
<h3>Title and logo</h3>
<p>Under {ui("Kiosk appearance")} you enter the greeting in {ui("Kiosk title (optional)")}. It is shown large on the station. Without a custom
title the station shows the workflow's name. The tile on the start screen always carries the workflow's name.</p>
<p>You get the logo with {ui("Choose logo from Photos")} or {ui("Import logo from Files")} (PNG, JPEG or, from 1.1.3, SVG). The app scales it down to at most 1024 pixels and stores it
with the configuration, so it is exported and distributed with it. {ui("Remove logo")} deletes it after asking for confirmation. In dark mode the logo sits on a white plate so that
dark or transparent logos stay readable.</p>
<h3>Inactivity</h3>
<p>In the {ui("Inactivity")} section you decide when the station returns to the start screen after being idle. Without its own setting the global
value from <a href="settings.html">Settings</a> applies. With {ui("Custom timeout")} you choose 1 to 120 minutes. With
{ui("No timeout (never reset)")} the station stays open until it is closed by hand. An attendance list's time takes precedence over the global value.</p>

<h2 id="privacy-notice">Privacy notice</h2>
<p>In the {ui("Privacy notice")} section you turn on {ui("Show privacy notice")} and enter your text under {ui("Privacy notice text")}.
{ui("Insert template")} fills the field with a template. If there is text already, the app asks first whether to replace it. The template follows
Art. 13 GDPR (controller, purpose, legal basis, recipients, retention, rights, right to complain) and contains placeholders in square brackets.
Replace them with your details, otherwise your visitors would see them in the kiosk. The app warns as long as placeholders remain in the text.
Without text the station shows no notice, even if the switch is on.</p>
<p>The notice appears only before check-in, for every new entry, with {ui("Next")} and {ui("Cancel")}. There is no consent checkbox.
{ui("Cancel")} only closes the notice, nothing is created. At check-out the notice does not appear, because no new data is collected there. The
text is your own. The app gives no legal advice.</p>

<h2 id="extra-fields">Extra fields</h2>
<p>Extra fields are asked at check-in under {ui("Additional details")}, in the order they have in the editor. {ui("Add extra field")} creates a new
field. It is first called “New field” (with 2, 3 … if needed). To delete a field, swipe its row to the left.</p>
{fig("en", "anwesenheit-ankommen", "“Check in” dialog with name, arrival time and two extra fields", "When checking in: first name, last name and arrival time are always included, the extra fields follow below (here company and the person being visited).", kind="sheet")}
<table>
  <tr><th>Setting</th><th>Meaning</th></tr>
  <tr><td>{ui("Field name")}</td><td>Label in the kiosk, on the receipt and in the column mapping. The field name must not be empty.</td></tr>
  <tr><td>{ui("Required")}</td><td>New fields are required. The kiosk marks them with * and only allows checking in once they are filled in.</td></tr>
  <tr><td>{ui("Type")}: {ui("Free text")}</td><td>Plain text field.</td></tr>
  <tr><td>{ui("Type")}: {ui("Number")}</td><td>Text field with a number keyboard.</td></tr>
  <tr><td>{ui("Type")}: {ui("Date (picker)")}</td><td>Date picker, prefilled with today.</td></tr>
  <tr><td>{ui("Type")}: {ui("Choice list")}</td><td>The visitor picks from your options (<span class="ui">Add option</span>). The app removes empty and duplicate options.
      The kiosk does not show a choice list without options. The editor warns about a required field without options, because nothing could be selected there.</td></tr>
</table>
<h3>Internal name and reserved names</h3>
<p>The field name is also the name of the variable you use for the field in receipt destinations and in the list mapping
(<code>{{var:Company}}</code>). The app removes curly braces and whitespace at the edges. The names <code>Vorname</code>, <code>Nachname</code>,
<code>arrivedAt</code>, <code>departedAt</code> and <code>autoClosed</code> are reserved, and no name may appear twice. If a name is taken or reserved, the app
appends “ 2”, “ 3” … and points this out below the field. If you rename a field, receipt destinations and list columns that use the old name follow automatically.</p>
<p>If receipt destinations or list columns still refer to a field you delete, the app asks with “Variable still in use”. If you choose
{ui("Remove anyway")}, those parts stay empty when sending.</p>

<h2>How it works in the kiosk</h2>
<h3>The station</h3>
<p>The station shows logo and title, below that “1 person present” or “N people present” as soon as somebody is checked in, and two large buttons:
{ui("Check in")} (“I'm arriving”) and {ui("Check out")} (“I'm leaving”). While nobody is present, {ui("Check out")} is grey and the station says: “To check out,
please check in first.” If the list is deactivated and people are still checked in, the tile stays with {ui("Sign-out only")}. Then only
{ui("Check out")} is offered. After checking in and after checking out, a confirmation appears for three seconds (“Welcome, Erika! You are checked in.” or
“Goodbye, Erika! See you soon.”).</p>
<p>At the top left the station has {ui("Back")}, which returns to the start screen. If the station is the only active workflow and
{ui("Automatically open the only active form")} is on, the button is not shown.</p>
<h3>Check in</h3>
<p>If a privacy notice is set, it appears first. Then the {ui("Check in")} window opens. Under {ui("Your details")} the person enters first and last name.
{ui("Arrived at")} is prefilled with the current time. It may be at most 5 minutes in the future, otherwise the station warns and does not allow checking in.
Your extra fields follow under {ui("Additional details")}. {ui("Check in")} becomes active only when first name, last name and all required fields are filled in.
There is no signature at check-in. Anyone who has already entered something and taps {ui("Cancel")} is asked whether to discard the entries.</p>
<h3>Check out</h3>
<p>In the {ui("Check out")} window the person picks their entry under {ui("Who is leaving?")}. Each row shows the name, arrival time and the first filled-in extra
field. If more than 8 people are checked in, a search field ({ui("Search name")}) appears at the top that searches name, arrival time and extra field.
Then the person checks the departure time, taps {ui("Tap to sign")} under {ui("Signature")}, signs and taps {ui("Complete")}. The button becomes active only once an
entry is chosen, signed and the time is valid. The receipt is then created and delivered. If one of your receipt destinations is an email connection with
the option {ui("Ask for an additional recipient")}, the station asks for one more address before completing, which receives the receipt as a blind copy (BCC).</p>
{fig("en", "anwesenheit-abmelden", "Check out: list of people present", "When checking out, the person picks their entry from the list of people present.")}

<h2 id="times-at-check-out">Times at check-out</h2>
<p>In the {ui("Times at check-out")} section you decide which times the person may change in the {ui("Check out")} window.</p>
<table>
  <tr><th>Switch</th><th>Default</th><th>Effect</th></tr>
  <tr><td>{ui("Allow editing arrival time at check-out")}</td><td>off</td><td>If on, the {ui("Check out")} window shows the section
      {ui("Arrival time")} with {ui("Arrived at")} and the note “Correct the arrival time if needed.” The person can correct an arrival that was entered wrongly.</td></tr>
  <tr><td>{ui("Allow editing departure time at check-out")}</td><td>on</td><td>If on, the person can change {ui("Left at")}. If off, {ui("Left at")} is fixed. The time at which
      {ui("Complete")} is tapped applies (the display updates every minute).</td></tr>
</table>
<p>The station checks the times and otherwise shows a message: “The departure time must be after arrival (…).”, “The departure time must not be in the future.” and
“The arrival time must not be in the future.” A tolerance of 5 minutes applies to “future”. As a suggestion for the departure time the station uses the current time, at
least one minute after arrival.</p>

<h2>The PDF receipt</h2>
<p>The receipt carries the attendance list's name as its title and “Attendance receipt” below it. It contains first name, last name, arrived, left,
the filled-in extra fields (empty ones are left out) and the signature. Receipts are always light, even when the station runs in dark mode. For entries
closed automatically or by hand, the note “Closed automatically — no signature” replaces the signature.</p>
<h3>Receipt destinations</h3>
<p>Under {ui("Receipt destinations")} you list the destinations the receipt is delivered to at check-out. {ui("Add receipt destination")} creates one. You need at
least one <a href="connections.html">connection</a> for it, otherwise the app points this out. Tap a destination to edit subfolder and file name. To delete one, swipe its row to
the left. A new destination starts with the subfolder <code>Anwesenheit/{{yyyy-MM}}</code> and the file name
<code>{{workflowName}}_{{var:Nachname}}_{{yyyy-MM-dd_HHmmss}}.pdf</code>. In folder, file name and, for email destinations, subject and text you can use
<code>{{var:Vorname}}</code>, <code>{{var:Nachname}}</code>, <code>{{var:arrivedAt}}</code>, <code>{{var:departedAt}}</code> and your extra fields (see
<a href="connections.html#placeholders">placeholders</a>). Before the extension the app appends a short entry ID to the file name so that receipts with the same last name do not
overwrite each other. The editor flags an email destination without a recipient. Without a receipt destination no PDF is sent.</p>

<h2 id="sharepoint-list">Write entries to a SharePoint list</h2>
<p>With {ui("Write to SharePoint list")}, each check-in creates a row; at check-out the app adds the departure time to the same row, even offline, as the
transfer catches up. You create the list yourself in SharePoint; the app does not create lists (that would require the far-reaching permission
Sites.Manage.All). It only writes entries to the existing list. The switch requires the Pro tier and a SharePoint connection. If there is none, the app points this out.</p>
<ol class="steps">
  <li>On your SharePoint site: <span class="ui">+ New</span> › <span class="ui">List</span> › <span class="ui">Blank list</span>, e.g. “Attendance”.</li>
  <li>Every list has the “Title” column. It takes the last name. Add a text column “First name”.</li>
  <li>Add two “Date and time” columns, “Arrival” and “Departure”, each with <span class="ui">Include time</span> turned on.
      Otherwise the time is lost.</li>
  <li>Optionally add more columns for your extra fields (text, number or date).</li>
  <li>Optionally add a “Yes/No” column, e.g. “Closed automatically”. It shows which entries were closed without a check-out.</li>
  <li>In the app: {ui("Edit list mapping")} › choose the connection › {ui("Load lists")} › pick the list and map the columns.</li>
</ol>
<p>This requires a SharePoint connection with its own app registration, see
<a href="connections.html#sharepoint">Connections</a>.</p>

<h3>The List mapping screen</h3>
<p>{ui("Edit list mapping")} opens the {ui("List mapping")} screen with these sections:</p>
<ul>
  <li>{ui("SharePoint connection")}: under {ui("Connector")} you choose the connection. {ui("Load lists")} fetches the lists of your site.
      If you switch the connection, the app discards list and mapping of the old one.</li>
  <li>{ui("Target list")}: under {ui("List")} you choose the list. If you choose another list, the app discards the previous mapping.
      If the connection's site has changed, the app warns that the saved list belongs to the old site. Load the lists again and choose the list once more.</li>
  <li>{ui("Core columns")}: for {ui("First name")}, {ui("Last name")}, {ui("Arrival time")} and {ui("Departure time")} you choose one column each or
      {ui("No mapping")}. The selection shows the display name and, in brackets, the internal column name (umlauts in the display name are harmless). Before the lists have
      been loaded you type the internal name instead. The app writes the times as date and time (ISO), so the columns should be of type “Date and time”.</li>
  <li>{ui("Closed automatically")}: see below.</li>
  <li>{ui("Extra fields")}: this section appears as soon as you have extra fields. You map each field to a column. The app writes it as date, number or text,
      depending on the field type. Without a mapping the extra field appears only on the receipt.</li>
  <li>{ui("Guide: create the list in SharePoint")}: a collapsible guide with the steps above.</li>
</ul>
<p>{ui("Save")} applies the mapping. If you choose columns without a valid list (site and list) being chosen, the entries would not reach the list. The app then warns,
and closing by swipe gesture is blocked. You can cancel with {ui("Discard")}, or {ui("Save")} asks “No valid list chosen” and offers {ui("Save anyway")} or
{ui("Keep editing")}. A check-in creates a list job only if at least one column is mapped.</p>

<h3 id="auto-closed-column">The “Closed automatically” column</h3>
<p>In the {ui("Closed automatically")} section you turn on {ui("Write auto-close to the list")} (default off) and choose the column under
{ui("Yes/No column")}. The selection offers only Yes/No columns. If the list has none, the app points this out: create one in SharePoint and tap
{ui("Load lists")}. This is necessary because SharePoint rejects a true/false value in a text column and then discards the whole list job including the departure time.</p>
<ul>
  <li>At check-in the app always writes “No”, at check-out “Yes” or “No”.</li>
  <li>“Yes” means: the entry was closed automatically or closed by hand in {ui("View entries")}. If the person signed themselves, the column says “No”.</li>
  <li>The column is optional. Without a mapping the app writes nothing.</li>
</ul>

<h2 id="rest-webhook">Send to your own backend (REST / Webhook)</h2>
<p>The {ui("REST / Webhook")} section sends every entry as a JSON event to a webhook, for example for n8n, Power Automate, Zapier or your own API. This
happens without a PDF and, if the network is down, is caught up through the queue. The {ui("Send to REST backend")} switch requires the Pro tier and a webhook connector
(see <a href="connections.html">Connections</a>). If there is none, the app points this out. Under {ui("Webhook connection")} you choose the connector.
{ui("Include signature")} (default off) adds the signature to the check-out event.</p>
<p>One event is created at check-in (<code>checkin</code>) and one at check-out (<code>checkout</code>). Both carry the same <code>bookingId</code> so your backend can match them. The app
fixes the content when queuing and sends it unchanged, even if it is delivered later.</p>
<pre>{{
  "event": "checkout",
  "bookingId": "0F8A2C1E-…",
  "list": "Visitors",
  "firstName": "Erika",
  "lastName": "Muster",
  "arrivedAt": "2026-12-10T07:15:00Z",
  "autoClosed": false,
  "fields": {{ "Company": "Example Ltd" }},
  "departedAt": "2026-12-10T10:40:00Z",
  "signaturePngBase64": "iVBORw0KGgo…"
}}</pre>
<table>
  <tr><th>Field</th><th>Content</th></tr>
  <tr><td><code>event</code></td><td><code>"checkin"</code> or <code>"checkout"</code></td></tr>
  <tr><td><code>bookingId</code></td><td>ID of the entry (UUID), the same in both events</td></tr>
  <tr><td><code>list</code></td><td>Name of the attendance list (the workflow)</td></tr>
  <tr><td><code>firstName</code>, <code>lastName</code></td><td>First and last name</td></tr>
  <tr><td><code>arrivedAt</code></td><td>Arrival time in ISO 8601, in UTC (ending Z)</td></tr>
  <tr><td><code>autoClosed</code></td><td><code>true</code> or <code>false</code> (a boolean, not text). Always <code>false</code> for <code>checkin</code>. For <code>checkout</code>
      <code>true</code> if the entry was closed automatically or by hand in {ui("View entries")}.</td></tr>
  <tr><td><code>fields</code></td><td>Object with your extra fields. The key is the field name (the variable), the value is the text of the entry.
      First name, last name and the times are not in it.</td></tr>
  <tr><td><code>departedAt</code></td><td>Departure time, ISO 8601 in UTC. Only for <code>checkout</code>. For <code>checkin</code> the key is absent.</td></tr>
  <tr><td><code>signaturePngBase64</code></td><td>Signature as PNG, Base64-encoded. Only for <code>checkout</code>, only with {ui("Include signature")} and only if the person signed.
      For entries closed automatically or by hand the key is absent.</td></tr>
</table>

<h2>Forgotten check-outs</h2>
<p>The {ui("Auto-close")} section closes entries where somebody did not check out. {ui("Close forgotten check-outs automatically")} is on by default. An entry closed
automatically gets a calculated closing time as its departure time, not the time of the check. The receipt carries the note “Closed automatically — no signature”, and a REST event reports
<code>autoClosed: true</code>. The app checks at launch and every minute while it runs. If the iPad was off at the closing time, it catches up at the next launch and still uses the
calculated time as the departure time. If the switch is off, open entries stay open until the person checks out or you close them by hand.</p>
<p>Under {ui("Close mode")} there are two modes:</p>
<table>
  <tr><th>Mode</th><th>Setting</th><th>Behavior</th></tr>
  <tr><td>{ui("At a time of day")} (default)</td><td>{ui("Close at")}, default 23:59</td><td>Open entries are closed at this time, even for visitors who arrived just before. If the person
      arrived after that time, the time of the next day applies. If you operate past midnight, {ui("After duration")} is the better choice.</td></tr>
  <tr><td>{ui("After duration")}</td><td>“Close N h after check-in”, 1 to 72 hours, default 4</td><td>Each entry is closed N hours after its check-in, even past midnight. Someone who
      arrives at 11 pm is closed at 3 am the next day with 4 hours.</td></tr>
</table>

<h2 id="view-entries">View, close and delete entries</h2>
<p>In the {ui("Entries")} section, {ui("View entries")} opens the {ui("Entries")} screen. It has two lists:</p>
<ul>
  <li>{ui("Open (N)")}: all people who have not checked out yet, most recent arrivals first. Each row shows the name and “Since …” with the arrival time. If there are none, it says
      “No open entries.”</li>
  <li>{ui("Completed (last N)")}: the most recently completed entries, at most 50, most recent departures first. Each row shows arrival and departure time. An orange {ui("Auto")} marks
      entries that were closed automatically or by hand.</li>
</ul>
<p>Swipe a row to the left or press and hold it (context menu). Open entries offer {ui("Complete")} and {ui("Delete")}, completed ones only {ui("Delete")}.</p>
<ul>
  <li>{ui("Complete")} closes an open entry by hand. The app sets the current time as the departure time, at least one minute after arrival. The receipt is created without a signature and with the
      note “Closed automatically”, and the row gets {ui("Auto")}. The SharePoint list and the REST event treat the entry like one closed automatically (<code>autoClosed</code> is “Yes” or
      <code>true</code>).</li>
  <li>{ui("Delete")} first asks “Delete entry?”. Data already transmitted (SharePoint row, REST and webhook events) remains. Receipts of this entry that have not yet been delivered are discarded, and
      the entry disappears from the iPad together with its local files. A deleted open entry no longer shows up at check-out either.</li>
</ul>

<h2>Station dark mode</h2>
<p>Under {ui("Dark mode")} choose {ui("Automatic")} (follows the iPad's light/dark setting under Settings › Display &amp; Brightness), {ui("On")} or {ui("Off")}. This applies only to the
attendance screen; the rest of the kiosk always follows the iPad. Receipts and PDFs are always light.</p>

<h2>Good to know</h2>
<ul>
  <li>If you deactivate an attendance list while people are still checked in, the tile stays with {ui("Sign-out only")}.</li>
  <li>When distributing to other iPads (export or synchronization), only the setup is transferred, not the entries.</li>
  <li>A check-in creates a delivery job right away only if a SharePoint list with a column mapping or REST / Webhook is set up. Otherwise nothing is created at check-in. The receipt follows at check-out.</li>
  <li>The <a href="settings.html">screensaver</a> also appears on the attendance station if it is the only active workflow and opens automatically, as long as nobody has entered anything.</li>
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
