from common import fig, ui

DE = f"""
<h2>Was Sie brauchen</h2>
<ul>
  <li>Ein iPad mit iPadOS 17 oder neuer.</li>
  <li>FormsAutomator aus dem App Store.</li>
  <li>Für den Anfang reicht ein ausfüllbares PDF-Formular. Ohne eigenes PDF können Sie mit dem eingebauten Demo-Formular starten.</li>
</ul>

<h2 id="szenarien">Welche Einrichtung passt zu Ihnen?</h2>
<p>Wie Sie FormsAutomator am besten einrichten, hängt davon ab, wie viele iPads Sie haben und ob Ihre IT sie schon mit einer
Geräteverwaltung (MDM) betreut. Unsere Empfehlung:</p>
<table>
  <tr><th></th><th>Ein iPad</th><th>Mehrere iPads ohne MDM</th><th>Viele iPads mit MDM</th></tr>
  <tr><td>Typisch für</td><td>Empfang, Annahme, ein Standort</td>
      <td>mehrere Räume oder Standorte, keine eigene IT</td><td>Firmen mit Intune, Jamf oder Mosyle</td></tr>
  <tr><td>Zusätzlich nötig</td><td>nichts</td>
      <td>ein gemeinsamer Ordner auf SharePoint, einem Netzlaufwerk oder einem FTP/SFTP-Server</td>
      <td>der gemeinsame Ordner, betreute iPads im MDM, empfohlen Apple Business Manager</td></tr>
  <tr><td>App installieren</td><td>App Store</td><td>App Store, auf jedem iPad</td>
      <td>über das MDM, auch ohne Apple-ID auf dem iPad (<a href="mdm-intune.html#app">so geht’s</a>)</td></tr>
  <tr><td>Einrichten</td><td>mit dem <a href="#der-einrichtungsassistent">Einrichtungsassistenten</a></td>
      <td>ein iPad vollständig einrichten, alle weiteren übernehmen es per QR-Code (<a href="flotte.html#qr">Weg A</a>)</td>
      <td>Konfigurationsprofil in die App-Konfiguration des MDM, das iPad richtet sich selbst ein (<a href="mdm-intune.html">Weg B</a>)</td></tr>
  <tr><td>Formulare ändern</td><td>direkt auf dem iPad</td>
      <td>auf einem iPad oder am Mac ändern und verteilen, die anderen holen den Stand im Takt ab; PDFs lassen sich auch vom PC in den Ordner legen</td>
      <td>wie ohne MDM</td></tr>
  <tr><td>Im Kiosk festhalten</td><td>Geführter Zugriff</td><td>Geführter Zugriff, auf jedem iPad</td>
      <td>Einzel-App-Modus per MDM, bleibt auch nach einem Neustart</td></tr>
  <tr><td>Admin-PIN, Name, Standort</td><td>am iPad</td><td>am iPad, auf jedem Gerät einzeln</td>
      <td>zentral per MDM vorgeben, die Seriennummer nur so</td></tr>
  <tr><td>Stufe nach der Startphase</td><td>Free (1 aktives Formular); Pro für mehr Formulare, Server-Ziele, Scannen, Abläufe</td><td>Max</td>
      <td>Max, für iPads ohne Apple-ID als <a href="lizenz.html#firmenlizenz">Firmenlizenz</a></td></tr>
</table>
<p>Zurzeit läuft die Startphase: Jedes Gerät hat Max kostenlos, und wer jetzt einsteigt, behält Max auch danach
(Bedingungen unter <a href="lizenz.html">Lizenz</a>).</p>
<h3>Faustregeln</h3>
<ul>
  <li><strong>Klein anfangen geht immer.</strong> Ein einzelnes iPad wird später einfach das erste iPad der Flotte: Sie richten
      dort die <a href="flotte.html#sync">zentrale Verwaltung</a> ein, und weitere iPads übernehmen es per QR-Code. Auch schon
      von Hand eingerichtete iPads können nachträglich beitreten (siehe <a href="flotte.html#gut-zu-wissen">Gut zu wissen</a>).</li>
  <li><strong>Ab dem zweiten iPad lohnt die zentrale Verwaltung.</strong> Sonst pflegen Sie jedes Formular doppelt, und die iPads
      laufen auseinander.</li>
  <li><strong>Gibt es schon ein MDM, nehmen Sie Weg B</strong>, auch bei wenigen iPads. Nur so bleibt der Kiosk nach einem
      Neustart gesperrt, und niemand muss am iPad etwas eintippen.</li>
  <li><strong>Wer viel an Formularen arbeitet, nimmt einen Mac.</strong> Die <a href="flotte.html#mac">Verwaltungsstation am Mac</a>
      braucht keine Lizenz, zählt nicht als Gerät und passt zu beiden Flotten-Wegen.</li>
  <li><strong>Persönlich genutzte iPads</strong> (z.&nbsp;B. im Außendienst) brauchen meist keinen Geführten Zugriff. Dort hilft
      {ui("Entwürfe erlauben")}, damit ein Formular später fertig ausgefüllt werden kann (siehe <a href="formulare.html#entwuerfe">Entwürfe</a>).</li>
  <li><strong>Sichern Sie in jedem Fall</strong> die Konfiguration unter {ui("Einstellungen")} › {ui("Konfiguration exportieren")}.
      Passwörter sind darin nicht enthalten.</li>
</ul>

<h2>Ersteinrichtung: Admin-PIN festlegen</h2>
<p>Beim ersten Start zeigt die App {ui("Willkommen bei FormsAutomator")}. Unten legen Sie die Admin-PIN fest. Sie schützt den
Verwaltungsbereich mit Formularen, Verbindungen und Warteschlange.</p>
<ol class="steps">
  <li>PIN zweimal eingeben ({ui("PIN")} und {ui("PIN wiederholen")}). Die PIN besteht nur aus Ziffern, mindestens 4. Dafür öffnet die App
      einen eigenen Ziffernblock (siehe unten).</li>
  <li>{ui("Einrichtung abschließen")} tippen.</li>
  <li>Den Hinweis {ui("PIN gut merken!")} mit {ui("PIN gemerkt – Einrichtung abschließen")} bestätigen. Danach öffnet sich der Verwaltungsbereich.</li>
</ol>
<div class="box warn"><p><strong>Die PIN lässt sich nicht wiederherstellen.</strong> Ist sie vergessen, hilft nur, die App zu löschen und
neu zu installieren. Dabei gehen alle Formulare, Verbindungen und noch nicht zugestellten Dokumente auf diesem iPad verloren.
Auf Geräten, die Ihre IT per MDM verwaltet, kann die PIN zentral vorgegeben werden (siehe <a href="mdm-intune.html">MDM mit Intune</a>).</p></div>
<p>Der Einrichtungsbildschirm nennt auch gleich den Rückweg aus dem Kiosk: 5-mal schnell oben rechts tippen, dann die PIN eingeben
(siehe <a href="#kiosk-modus-starten-und-verlassen">Kiosk-Modus starten und verlassen</a>).</p>
<h3>Der Ziffernblock</h3>
<p>Alle PIN-Felder (Einrichtung, Entsperren, PIN ändern) zeigen statt der iPad-Tastatur einen eigenen Ziffernblock mit 0 bis 9, einer Löschtaste und einer
Bestätigungstaste. Sie trägt je nach Feld die Beschriftung {ui("Weiter")}, {ui("Fertig")}, {ui("Entsperren")} oder {ui("PIN speichern")}.
So tippt niemand versehentlich Buchstaben. Eingaben von einer angeschlossenen Tastatur oder aus der Zwischenablage nimmt das Feld nur als Ziffern an.</p>
<p>Ändern können Sie die PIN später unter {ui("Einstellungen")} › {ui("Sicherheit")} › {ui("Admin-PIN ändern")}. Dort geben Sie {ui("Aktuelle PIN")}, {ui("Neue PIN (mind. 4 Ziffern)")}
und {ui("Neue PIN bestätigen")} ein und tippen {ui("PIN speichern")}. Danach meldet die App {ui("PIN geändert.")}</p>
<p>Gibt es schon ein eingerichtetes iPad? Dann tippen Sie vor der PIN auf {ui("Von anderem Gerät übernehmen")} und scannen dessen QR-Code.
Die Verbindungen samt Passwörtern kommen dann mit, die Formulare folgen über die Synchronisation
(siehe <a href="flotte.html">Mehrere iPads</a>).</p>
{fig("de", "einrichtung-start", "Ersteinrichtung mit Admin-PIN", "Ersteinrichtung: unten die Admin-PIN, darüber die Übernahme von einem anderen iPad.")}

<h2>Der Einrichtungsassistent</h2>
<p>Ist noch kein Formular angelegt, startet der Assistent {ui("Schritt 1 von 3")} von selbst, einmalig. Später starten Sie ihn unter
{ui("Einstellungen")} › {ui("Hilfe")} › {ui("Einrichtungsassistent starten")}, mit {ui("Schritt für Schritt einrichten")} in der
leeren Workflow-Liste oder über <kbd>+</kbd> › {ui("Assistent: PDF-Formular einrichten …")}.</p>
<ol class="steps">
  <li><strong>PDF-Formular auswählen.</strong> {ui("PDF auswählen")} öffnet die Dateiauswahl. Zum Ausprobieren genügt
      {ui("Stattdessen Demo-Formular verwenden")}. Hat das PDF keine Formularfelder, kann es nur unterschrieben werden
      (siehe <a href="pdf-ausfuellbar.html">PDF ausfüllbar machen</a>).</li>
  <li><strong>Wohin soll das fertige PDF?</strong> Vergeben Sie unter {ui("Name der Kachel")} den Namen, der im Kiosk erscheint.
      Für den Anfang ist {ui("Ordner auf diesem iPad")} am einfachsten: Die fertigen PDFs liegen dann in der Dateien-App unter
      {ui("Auf meinem iPad › FormsAutomator › Delivered")}. Mit {ui("E-Mail, Server oder Cloud")} geht es nach dem Assistenten
      zu den <a href="verbindungen.html">Verbindungen</a>.</li>
  <li><strong>Fast geschafft.</strong> {ui("Kachel im Kiosk anzeigen")} schaltet das Formular aktiv. Danach wählen Sie
      {ui("Kiosk-Modus starten und ausprobieren")}, {ui("Fertig, im Admin-Bereich bleiben")} oder {ui("Im Editor feinabstimmen")}.</li>
</ol>
{fig("de", "assistent-1", "Einrichtungsassistent, Schritt 1", "Schritt 1: eigenes PDF wählen oder das Demo-Formular nehmen.", kind="sheet")}
{fig("de", "assistent-3", "Einrichtungsassistent, Schritt 3", "Schritt 3: Kachel einschalten und den Kiosk ausprobieren. Mit dem Demo-Formular entfällt Schritt 2.", kind="sheet")}
<p>Der Assistent richtet PDF-Formulare ein. Scan-Workflows, Anwesenheitslisten und Abläufe mit Bedingungen legen Sie in der
Workflow-Liste über <kbd>+</kbd> oben rechts an (siehe <a href="formulare.html">Formulare</a>, <a href="ablaeufe.html">Abläufe</a>,
<a href="scannen.html">Scannen</a>, <a href="anwesenheit.html">Anwesenheit</a>).</p>

<h2>Kiosk-Modus starten und verlassen</h2>
<p>Im Kiosk sehen Besucher und Mitarbeitende nur die aktiven Formulare als Kacheln. Den Kiosk starten Sie unten in der Seitenleiste
mit {ui("Kiosk-Modus starten")}.</p>
{fig("de", "kiosk-start", "Kiosk-Startbildschirm mit Kacheln", "Der Kiosk zeigt jedes aktive Formular als Kachel.")}
<div class="box"><p><strong>Zurück in den Verwaltungsbereich:</strong> Tippen Sie 5-mal schnell hintereinander (innerhalb von 3 Sekunden)
oben rechts in die Ecke des Bildschirms und geben Sie die Admin-PIN ein. Das funktioniert auf allen Kiosk-Bildschirmen, auch in einem
geöffneten Formular.</p></div>
<h3>Hinweis nach dem Verlassen der Verwaltung</h3>
<p>Solange {ui("Einrichtungshilfen anzeigen")} eingeschaltet ist (Voreinstellung; {ui("Einstellungen")} › {ui("Hilfe")}), geschieht Folgendes:</p>
<ul>
  <li><strong>Einmalige Rückfrage:</strong> Beim ersten Tipp auf {ui("Kiosk-Modus starten")} fragt die App {ui("Kiosk-Modus starten?")} und erklärt den Rückweg.
      Mit {ui("Kiosk starten")} geht es in den Kiosk, mit {ui("Abbrechen")} bleiben Sie im Verwaltungsbereich. Danach fragt sie nicht mehr.</li>
  <li><strong>Hinweis im Kiosk:</strong> Nach dem Verlassen des Verwaltungsbereichs blendet der Kiosk 8 Sekunden lang oben rechts {ui("Zurück zur Verwaltung")} ein:
      „5-mal schnell hier oben rechts tippen, dann die Admin-PIN eingeben.“ Er verschwindet von selbst oder sobald jemand in die Ecke tippt.</li>
  <li>{ui("Hinweise zurücksetzen")} (ebenfalls unter {ui("Hilfe")}) zeigt die Rückfrage und die Hinweise wieder an. Schalten Sie {ui("Einrichtungshilfen anzeigen")} aus,
      erscheinen weder Rückfrage noch Hinweis.</li>
</ul>

<h3>Sperre nach falschen PINs</h3>
<p>Nach 5 falschen PINs sperrt die Eingabe. Die Sperre wird mit jeder weiteren Serie von 5 Fehlversuchen länger:</p>
<table>
  <tr><th>Sperre</th><th>Dauer</th></tr>
  <tr><td>1.</td><td>1 Minute</td></tr>
  <tr><td>2.</td><td>5 Minuten</td></tr>
  <tr><td>3.</td><td>15 Minuten</td></tr>
  <tr><td>4.</td><td>30 Minuten</td></tr>
  <tr><td>5. und jede weitere</td><td>60 Minuten</td></tr>
</table>
<p>Die Stufe bleibt, bis die richtige PIN eingegeben wird. Erst dann beginnt es wieder bei 1 Minute. Sie wird im Schlüsselbund des iPads gespeichert: Ein Neustart der App
und {ui("Alle Daten zurücksetzen")} heben sie nicht auf, und eine zurückgestellte Uhr verkürzt die Sperre nicht. Nur ein Löschen und Neuinstallieren der App setzt sie zurück.</p>
<ul>
  <li>Ein unbenutzter Verwaltungsbereich schließt sich nach 10 Minuten von selbst (nie früher als die Kiosk-Rückkehrzeit).</li>
  <li>Ist kein Formular aktiv, zeigt der Kiosk {ui("Keine Angebote verfügbar")} und, solange die Einrichtungshilfen an sind,
      den Hinweis auf die 5 Tipps oben rechts.</li>
</ul>

<h2>Das iPad im Kiosk festhalten</h2>
<p>FormsAutomator blendet im Kiosk die Statusleiste aus, kann aber selbst nicht verhindern, dass jemand die App verlässt. Dafür gibt es
zwei Wege von Apple:</p>
<table>
  <tr><th></th><th>Geführter Zugriff</th><th>Einzel-App-Modus per MDM</th></tr>
  <tr><td>Einrichtung</td><td>am iPad selbst: Einstellungen › Bedienungshilfen › Geführter Zugriff</td>
      <td>zentral über Ihr MDM, z.&nbsp;B. Intune (betreutes iPad nötig)</td></tr>
  <tr><td>Start</td><td>in FormsAutomator 3-mal die Seitentaste drücken (bei iPads mit Home-Taste diese)</td><td>automatisch</td></tr>
  <tr><td>Nach Neustart</td><td>muss neu gestartet werden</td><td>bleibt aktiv</td></tr>
  <tr><td>Geeignet für</td><td>einzelne iPads</td><td>Flotten, dauerhafte Kiosk-Geräte</td></tr>
</table>
<p>Wählen Sie für den Geführten Zugriff einen anderen Code als die Admin-PIN. Wie der Einzel-App-Modus in Intune eingestellt wird,
steht unter <a href="mdm-intune.html#einzel-app-modus">MDM mit Intune</a>.</p>

<h2>Der Verwaltungsbereich im Überblick</h2>
<table>
  <tr><th>Bereich</th><th>Wofür</th></tr>
  <tr><td>{ui("Workflows")}</td><td>Formulare, Scans, Abläufe und Anwesenheitslisten anlegen und aktivieren</td></tr>
  <tr><td>{ui("Verbindungen")}</td><td>Ziele für die fertigen PDFs: SharePoint, Netzlaufwerk, FTP/SFTP, E-Mail, Webhook, lokaler Ordner</td></tr>
  <tr><td>{ui("Synchronisation")}</td><td>mehrere iPads über einen gemeinsamen Verwaltungsordner versorgen</td></tr>
  <tr><td>{ui("Geräte-Status")}</td><td>Übersicht aller iPads (erscheint, sobald eine Synchronisation eingerichtet ist)</td></tr>
  <tr><td>{ui("Warteschlange")}</td><td>was noch zugestellt wird und was schon angekommen ist</td></tr>
  <tr><td>{ui("Einstellungen")}</td><td>Kiosk, Bildschirmschoner, Sprache, Schriftgröße, PIN, Export und Zurücksetzen</td></tr>
  <tr><td>{ui("Hilfe &amp; Support")}</td><td>Feedback, Fehler melden, Idee vorschlagen</td></tr>
  <tr><td>{ui("Lizenz: …")}</td><td>aktuelle Stufe und Firmenlizenz</td></tr>
</table>
"""

EN = f"""
<h2>What you need</h2>
<ul>
  <li>An iPad with iPadOS 17 or later.</li>
  <li>FormsAutomator from the App Store.</li>
  <li>A fillable PDF form to begin with. Without your own PDF you can start with the built-in demo form.</li>
</ul>

<h2 id="scenarios">Which setup fits you?</h2>
<p>The best way to set up FormsAutomator depends on how many iPads you have and whether your IT already manages them with a
device management system (MDM). Our recommendation:</p>
<table>
  <tr><th></th><th>One iPad</th><th>Several iPads without MDM</th><th>Many iPads with MDM</th></tr>
  <tr><td>Typical for</td><td>reception, intake desk, one location</td>
      <td>several rooms or locations, no in-house IT</td><td>companies with Intune, Jamf or Mosyle</td></tr>
  <tr><td>Also required</td><td>nothing</td>
      <td>a shared folder on SharePoint, a network share or an FTP/SFTP server</td>
      <td>the shared folder, supervised iPads in the MDM, Apple Business Manager recommended</td></tr>
  <tr><td>Install the app</td><td>App Store</td><td>App Store, on each iPad</td>
      <td>via the MDM, even without an Apple ID on the iPad (<a href="mdm-intune.html#app">how to</a>)</td></tr>
  <tr><td>Set up</td><td>with the <a href="#the-setup-guide">setup guide</a></td>
      <td>set up one iPad completely, all others adopt it via QR code (<a href="fleet.html#qr">path A</a>)</td>
      <td>configuration profile into the MDM's app configuration, the iPad sets itself up (<a href="mdm-intune.html">path B</a>)</td></tr>
  <tr><td>Change forms</td><td>directly on the iPad</td>
      <td>change and distribute on one iPad or on the Mac, the others fetch the state at the set interval; PDFs can also be put into the folder from a PC</td>
      <td>as without MDM</td></tr>
  <tr><td>Keep it in the kiosk</td><td>Guided Access</td><td>Guided Access, on each iPad</td>
      <td>Single App Mode via MDM, stays on after a restart</td></tr>
  <tr><td>Admin PIN, name, location</td><td>on the iPad</td><td>on the iPad, on each device separately</td>
      <td>set centrally via MDM, the serial number only this way</td></tr>
  <tr><td>Tier after the launch phase</td><td>Free (1 active form); Pro for more forms, server destinations, scanning, flows</td><td>Max</td>
      <td>Max, as a <a href="license.html#company-license">company license</a> for iPads without an Apple ID</td></tr>
</table>
<p>The launch phase is currently running: every device has Max for free, and whoever starts now keeps Max afterwards
(terms under <a href="license.html">License</a>).</p>
<h3>Rules of thumb</h3>
<ul>
  <li><strong>Starting small always works.</strong> A single iPad simply becomes the first iPad of the fleet later: you set up
      <a href="fleet.html#sync">central management</a> on it, and further iPads adopt it via QR code. iPads already set up by
      hand can join later too (see <a href="fleet.html#good-to-know">Good to know</a>).</li>
  <li><strong>From the second iPad on, central management pays off.</strong> Otherwise you maintain every form twice, and the iPads
      drift apart.</li>
  <li><strong>If you already have an MDM, take path B</strong>, even for a few iPads. Only then does the kiosk stay locked after a
      restart, and nobody has to type anything on the iPad.</li>
  <li><strong>If you work on forms a lot, use a Mac.</strong> The <a href="fleet.html#mac">management station on the Mac</a> needs
      no license, does not count as a device and works with both fleet paths.</li>
  <li><strong>Personally used iPads</strong> (e.g. in field service) usually don't need Guided Access. There,
      {ui("Allow drafts")} helps so a form can be completed later (see <a href="forms.html#drafts">Drafts</a>).</li>
  <li><strong>In any case, back up</strong> the configuration under {ui("Settings")} › {ui("Export configuration")}.
      Passwords are not included.</li>
</ul>

<h2>First-run setup: set the admin PIN</h2>
<p>On first launch the app shows {ui("Welcome to FormsAutomator")}. At the bottom you set the admin PIN. It protects the
admin area with forms, connections and the queue.</p>
<ol class="steps">
  <li>Enter the PIN twice ({ui("PIN")} and {ui("Repeat PIN")}). The PIN consists of digits only, at least 4. The app opens
      its own number pad for this (see below).</li>
  <li>Tap {ui("Finish setup")}.</li>
  <li>Confirm the {ui("Remember your PIN!")} notice with {ui("PIN memorized – finish setup")}. The admin area opens.</li>
</ol>
<div class="box warn"><p><strong>The PIN cannot be recovered.</strong> If it is forgotten, the only way out is to delete and reinstall
the app. All forms, connections and undelivered documents on this iPad are lost. On devices your IT manages via MDM, the PIN can be set
centrally (see <a href="mdm-intune.html">MDM with Intune</a>).</p></div>
<p>The setup screen also names the way back out of the kiosk right away: tap the top right 5 times in quick succession, then enter the PIN
(see <a href="#start-and-leave-kiosk-mode">Start and leave kiosk mode</a>).</p>
<h3>The number pad</h3>
<p>All PIN fields (setup, unlock, change PIN) show their own number pad with 0 to 9, a delete key and a confirm key instead of the iPad keyboard. Depending on the field,
the confirm key is labeled {ui("Next")}, {ui("Done")}, {ui("Unlock")} or {ui("Save PIN")}.
This way nobody types letters by accident. Input from a connected keyboard or the clipboard is accepted by the field as digits only.</p>
<p>You can change the PIN later under {ui("Settings")} › {ui("Security")} › {ui("Change admin PIN")}. There you enter {ui("Current PIN")}, {ui("New PIN (at least 4 digits)")}
and {ui("Confirm new PIN")} and tap {ui("Save PIN")}. The app then reports {ui("PIN changed.")}</p>
<p>Is there already a configured iPad? Then tap {ui("Adopt from another device")} before setting the PIN and scan its QR code.
Connections including passwords are transferred; the forms follow via synchronization (see <a href="fleet.html">Multiple iPads</a>).</p>
{fig("en", "einrichtung-start", "First-run setup with admin PIN", "First-run setup: the admin PIN at the bottom, adopting from another device above it.")}

<h2>The setup guide</h2>
<p>If no form exists yet, the guide {ui("Step 1 of 3")} starts by itself, once. Later you start it under
{ui("Settings")} › {ui("Help")} › {ui("Start setup guide")}, with {ui("Set up step by step")} in the empty workflow list, or via
<kbd>+</kbd> › {ui("Assistant: Set up a PDF form …")}.</p>
<ol class="steps">
  <li><strong>Choose a PDF form.</strong> {ui("Choose PDF")} opens the file picker. To try things out,
      {ui("Use the demo form instead")} is enough. A PDF without form fields can only be signed
      (see <a href="fillable-pdf.html">Make a PDF fillable</a>).</li>
  <li><strong>Where should the finished PDF go?</strong> Under {ui("Tile name")} enter the name shown in the kiosk.
      {ui("Folder on this iPad")} is the easiest start: finished PDFs then appear in the Files app under
      {ui("On My iPad › FormsAutomator › Delivered")}. With {ui("Email, server or cloud")} you continue to
      <a href="connections.html">Connections</a> after the guide.</li>
  <li><strong>Almost done.</strong> {ui("Show tile in the kiosk")} activates the form. Then choose
      {ui("Start kiosk mode and try it out")}, {ui("Done, stay in the admin area")} or {ui("Fine-tune in the editor")}.</li>
</ol>
{fig("en", "assistent-1", "Setup guide, step 1", "Step 1: choose your own PDF or use the demo form.", kind="sheet")}
{fig("en", "assistent-3", "Setup guide, step 3", "Step 3: turn on the tile and try the kiosk. With the demo form, step 2 is skipped.", kind="sheet")}
<p>The guide sets up PDF forms. Scan workflows, attendance lists and flows with conditions are created in the workflow list via
<kbd>+</kbd> at the top right (see <a href="forms.html">Forms</a>, <a href="flows.html">Flows</a>,
<a href="scanning.html">Scanning</a>, <a href="attendance.html">Attendance</a>).</p>

<h2>Start and leave kiosk mode</h2>
<p>In the kiosk, visitors and staff only see the active forms as tiles. Start the kiosk at the bottom of the sidebar with
{ui("Start kiosk mode")}.</p>
{fig("en", "kiosk-start", "Kiosk start screen with tiles", "The kiosk shows each active form as a tile.")}
<div class="box"><p><strong>Back to the admin area:</strong> tap the top right corner of the screen 5 times in quick succession
(within 3 seconds) and enter the admin PIN. This works on every kiosk screen, including an open form.</p></div>
<h3>Hint after leaving the admin area</h3>
<p>As long as {ui("Show setup hints")} is turned on (the default; {ui("Settings")} › {ui("Help")}), the following happens:</p>
<ul>
  <li><strong>One-time question:</strong> The first time you tap {ui("Start kiosk mode")}, the app asks {ui("Start kiosk mode?")} and explains the way back.
      {ui("Start kiosk")} takes you to the kiosk, {ui("Cancel")} keeps you in the admin area. After that it does not ask again.</li>
  <li><strong>Hint in the kiosk:</strong> After you leave the admin area, the kiosk shows {ui("Back to the admin area")} at the top right for 8 seconds:
      “Tap here at the top right 5 times in quick succession, then enter the admin PIN.” It disappears by itself or as soon as someone taps the corner.</li>
  <li>{ui("Reset hints")} (also under {ui("Help")}) shows the question and the hints again. If you turn {ui("Show setup hints")} off,
      neither the question nor the hint appears.</li>
</ul>

<h3>Lock after wrong PINs</h3>
<p>After 5 wrong PINs, input is locked. The lock grows longer with each further series of 5 failed attempts:</p>
<table>
  <tr><th>Lock</th><th>Duration</th></tr>
  <tr><td>1st</td><td>1 minute</td></tr>
  <tr><td>2nd</td><td>5 minutes</td></tr>
  <tr><td>3rd</td><td>15 minutes</td></tr>
  <tr><td>4th</td><td>30 minutes</td></tr>
  <tr><td>5th and every further one</td><td>60 minutes</td></tr>
</table>
<p>The level stays until the correct PIN is entered; only then does it start again at 1 minute. It is stored in the iPad's keychain: restarting the app
and {ui("Reset all data")} do not clear it, and setting the clock back does not shorten the lock. Only deleting and reinstalling the app resets it.</p>
<ul>
  <li>An unused admin area closes by itself after 10 minutes (never sooner than the kiosk reset time).</li>
  <li>If no form is active, the kiosk shows {ui("No offers available")} and, while setup hints are on, the hint about the
      5 taps at the top right.</li>
</ul>

<h2>Keep the iPad in the kiosk</h2>
<p>FormsAutomator hides the status bar in the kiosk, but it cannot stop anyone from leaving the app by itself. Apple offers two ways
for that:</p>
<table>
  <tr><th></th><th>Guided Access</th><th>Single App Mode via MDM</th></tr>
  <tr><td>Setup</td><td>on the iPad itself: Settings › Accessibility › Guided Access</td>
      <td>centrally in your MDM, e.g. Intune (supervised iPad required)</td></tr>
  <tr><td>Start</td><td>triple-click the side button in FormsAutomator (the Home button on iPads that have one)</td><td>automatic</td></tr>
  <tr><td>After a restart</td><td>must be started again</td><td>stays active</td></tr>
  <tr><td>Suited for</td><td>single iPads</td><td>fleets, permanent kiosk devices</td></tr>
</table>
<p>Choose a Guided Access passcode that differs from the admin PIN. How to set Single App Mode in Intune is described under
<a href="mdm-intune.html#single-app-mode">MDM with Intune</a>.</p>

<h2>The admin area at a glance</h2>
<table>
  <tr><th>Section</th><th>Used for</th></tr>
  <tr><td>{ui("Workflows")}</td><td>create and activate forms, scans, flows and attendance lists</td></tr>
  <tr><td>{ui("Connections")}</td><td>destinations for finished PDFs: SharePoint, network share, FTP/SFTP, email, webhook, local folder</td></tr>
  <tr><td>{ui("Synchronization")}</td><td>supply several iPads from a shared management folder</td></tr>
  <tr><td>{ui("Device status")}</td><td>overview of all iPads (appears once synchronization is set up)</td></tr>
  <tr><td>{ui("Queue")}</td><td>what is still being delivered and what has arrived</td></tr>
  <tr><td>{ui("Settings")}</td><td>kiosk, screensaver, language, font size, PIN, export and reset</td></tr>
  <tr><td>{ui("Help &amp; support")}</td><td>feedback, report a bug, suggest an idea</td></tr>
  <tr><td>{ui("License: …")}</td><td>current tier and company license</td></tr>
</table>
"""

PAGE = {
    "order": 10,
    "slug": {"de": "erste-schritte.html", "en": "getting-started.html"},
    "de": {"nav": "Erste Schritte", "title": "Erste Schritte mit FormsAutomator",
           "desc": "Welche Einrichtung zu Ihnen passt, Admin-PIN festlegen, erstes Formular mit dem Einrichtungsassistenten anlegen, Kiosk-Modus starten und verlassen, iPad mit Geführtem Zugriff sichern.",
           "lead": '<p class="lead">In wenigen Minuten vom frisch installierten iPad zum ersten Formular im Kiosk.</p>',
           "body": DE},
    "en": {"nav": "Getting started", "title": "Getting started with FormsAutomator",
           "desc": "Which setup fits you, set the admin PIN, create your first form with the setup guide, start and leave kiosk mode, lock the iPad with Guided Access.",
           "lead": '<p class="lead">From a freshly installed iPad to your first form in the kiosk in a few minutes.</p>',
           "body": EN},
}
