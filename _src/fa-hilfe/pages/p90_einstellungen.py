from common import fig, ui

DE = f"""
<p>Die Einstellungen finden Sie im Admin-Bereich unter {ui("Einstellungen")}. Alle Änderungen wirken sofort. Oben rechts erscheint
nach einer Änderung {ui("Speichern")}. Das Antippen speichert nichts zusätzlich. Es bestätigt nur kurz mit {ui("Gespeichert")}
(etwa 2 Sekunden), danach verschwindet der Knopf wieder. Wer die Einstellungen ohne Antippen verlässt, verliert also nichts.</p>
{fig("de", "einstellungen", "Einstellungen mit Kiosk und Bildschirmschoner", "Die Einstellungen: Kiosk, Bildschirmschoner, Sprache, Darstellung, Gerät und Archiv.")}

<h2>Kiosk</h2>
<ul>
  <li>{ui("Titel auf dem Startbildschirm")}: steht über den Kacheln, ohne Eintrag „Willkommen“.</li>
  <li>{ui("Zurücksetzen nach N Minuten Inaktivität")} (Standard 3 Minuten, einstellbar von 1 bis 30): Rührt niemand das iPad an,
      fragt die App {ui("Sind Sie noch da?")} und kehrt nach 20 Sekunden zum Startbildschirm zurück. Angefangene Eingaben bleiben als
      Entwurf auf dem iPad. Mit {ui("Kein Timeout (nie zurücksetzen)")} schalten Sie das ab. Schalten Sie es wieder aus, steht der Wert
      auf 3 Minuten.</li>
  <li>Einzelne Workflows können eine eigene Zeit haben, und die hat Vorrang vor der globalen Einstellung. Bei normalen Workflows
      stellen Sie sie in den Workflow-Einstellungen unter {ui("Kiosk-Verhalten")} ein (0 bis 60 Minuten; bei 0 gilt die globale
      Einstellung). Bei einer Anwesenheitsliste gibt es im Editor den Abschnitt {ui("Inaktivität")}: {ui("Eigener Timeout")}
      (1 bis 120 Minuten) oder {ui("Kein Timeout (nie zurücksetzen)")}, dann bleibt die Station offen, bis sie von Hand geschlossen wird.</li>
  <li>{ui("Einziges aktives Formular automatisch öffnen")} (Standard an): Gibt es nur eine Kachel, startet sie direkt, und der
      Auswahl-Bildschirm entfällt. Solange dort noch nichts eingegeben wurde, läuft kein Inaktivitäts-Timer. Der Admin-Einstieg
      (fünfmal oben rechts tippen) funktioniert auf allen Kiosk-Bildschirmen.</li>
</ul>

<h2>Bildschirmschoner</h2>
<p>Zeigt nach einer einstellbaren Ruhezeit einen Schriftzug, Uhr, Datum und Ihr Logo, auf Wunsch vor einem Video und nachts stärker
abgedunkelt. Der Inhalt wandert langsam, damit sich nichts ins Display einbrennt. Er erscheint nur auf dem Startbildschirm und auf
dem automatisch geöffneten Einzel-Workflow, solange dort noch nichts eingegeben wurde. Dazu zählt auch die Anwesenheits-Station,
wenn sie der einzige aktive Workflow ist und automatisch öffnet. Mitten in einer Eingabe erscheint er nie. Auf einer
Verwaltungsstation am Mac und im Admin-Bereich erscheint er nie. Die Berührung, die ihn beendet, weckt nur das Display und
zählt noch nicht als Eingabe.</p>
<p>Der Bildschirmschoner ist standardmäßig aus. Nach {ui("Bildschirmschoner aktiv")} stellen Sie ein:</p>
<ul>
  <li>{ui("Nach N Minuten Ruhe")}: 1 bis 60 Minuten, Standard 10.</li>
  <li>{ui("Schriftzug")}: freier Text, standardmäßig leer.</li>
  <li>{ui("Uhr anzeigen")} (Standard an) mit {ui("Uhr-Format")}: {ui("24 Stunden")} (Standard) oder {ui("12 Stunden (AM/PM)")}.</li>
  <li>{ui("Datum anzeigen")} (Standard an).</li>
  <li>{ui("Logo anzeigen")} (Standard aus): {ui("Logo wählen")} bzw. {ui("Logo ändern")} nimmt ein Bild aus Fotos, {ui("Logo entfernen")}
      löscht es. Das Logo wird mit der Konfiguration exportiert und verteilt.</li>
  <li>{ui("Video anzeigen")} (Standard aus): {ui("Video wählen")} bzw. {ui("Video ändern")} nimmt eine Videodatei aus Dateien (.mov oder
      .mp4), {ui("Video entfernen")} löscht sie. Das Video bleibt auf diesem iPad und wird nicht verteilt. Es läuft stumm über den ganzen
      Bildschirm, Schriftzug, Uhr, Datum und Logo liegen darüber. Im Stromsparmodus spielt das Video nicht ab. Empfohlen ist ein kurzer,
      dunkler Loop.</li>
  <li>{ui("Abdunkeln")}: Regler von 0 bis 100 %, Standard 60 %.</li>
  <li>{ui("Nachts stärker abdunkeln")} (Standard aus): dunkelt nachts zusätzlich ab, statt mit einem festen Wert.</li>
</ul>

<h2>Sprache und Darstellung</h2>
<ul>
  <li>{ui("Sprache")}: {ui("Wie iOS-System")}, Deutsch oder English. Die Oberfläche wechselt sofort. Tastatur und Systemdialoge folgen
      erst nach einem Neustart der App.</li>
  <li>{ui("Schriftgröße")}: {ui("Klein")}, {ui("Standard")}, {ui("Groß")}, {ui("Sehr groß")} oder {ui("Maximal")}. Sie wirkt sofort auf die ganze
      App und ist unabhängig von der Einstellung des iPads.</li>
</ul>

<h2>Gerät, Archiv und Entwürfe</h2>
<ul>
  <li>{ui("Gerätename")} und {ui("Standort")} erscheinen im <a href="flotte.html#geraete">Geräte-Status</a>, damit Sie Ihre iPads
      eindeutig zuordnen können. Per <a href="mdm-intune.html#anwendung">MDM</a> lassen sich beide Werte ebenfalls vorgeben.</li>
  <li>{ui("Zugestellte Dokumente N Tage aufbewahren")} (Abschnitt {ui("Archiv")}): Erfolgreich zugestellte PDFs bleiben zur Sicherheit
      lokal archiviert und werden danach automatisch gelöscht. Standard 30 Tage, einstellbar von 1 bis 365 Tage.</li>
  <li>{ui("Entwürfe automatisch verwerfen")} (Abschnitt {ui("Entwürfe")}): Gespeicherte Entwürfe enthalten Eingaben, Unterschriften und
      Fotos. Ohne Änderung seit der eingestellten Zahl von Tagen werden sie samt Dateien gelöscht. Standard 30 Tage, einstellbar von 0
      bis 365. Bei 0 steht dort {ui("Entwürfe nie automatisch verwerfen")}. Das gilt nicht für offene Anwesenheits-Buchungen und nicht
      für mehrphasige Workflows, die eine eigene Aufbewahrung haben.</li>
</ul>

<h2>Konfiguration sichern und übertragen</h2>
<ul>
  <li>{ui("Konfiguration exportieren")} / {ui("Konfiguration importieren")}: Formulare mit PDFs, Verbindungen und Kiosk-Einstellungen als
      Datei (JSON). Passwörter und der geheime Clientschlüssel der Microsoft-Anmeldungen sind aus Sicherheitsgründen nicht enthalten
      und müssen je iPad neu erfasst werden. Die übrigen Angaben der Microsoft-Anmeldungen (Name, Mandant, Client-ID) sind dabei. Gut als Sicherung. Nach dem Import zeigt die App eine Zusammenfassung und übernimmt die importierten Einstellungen in die
      Ansicht.</li>
  <li>{ui("Weiteres Gerät")}: {ui("Weiteres Gerät einrichten (QR)")} und {ui("provisioningProfile für MDM exportieren")}, siehe
      <a href="flotte.html#qr">Mehrere iPads</a> und <a href="mdm-intune.html#profil">MDM und Intune</a>.</li>
</ul>

<h2>Hilfe und Sicherheit</h2>
<ul>
  <li>{ui("Einrichtungshilfen anzeigen")}, {ui("Einrichtungsassistent starten")} und {ui("Hinweise zurücksetzen")} gelten nur für
      dieses iPad. Die Hilfen zeigen den Einrichtungsassistenten und kurze Hinweise zum nächsten Schritt. {ui("Hinweise zurücksetzen")}
      zeigt ausgeblendete Hinweise und die Rückfrage vor dem Kiosk-Start erneut.</li>
  <li>{ui("Admin-PIN ändern")}: Im Fenster {ui("PIN ändern")} geben Sie die aktuelle PIN und zweimal die neue PIN ein (nur Ziffern,
      mindestens 4), mit einem eigenen Ziffernblock. {ui("PIN speichern")} schließt die Änderung ab, die App meldet {ui("PIN geändert.")}
      und schließt das Fenster. Bei falscher aktueller PIN, zu kurzer oder nicht übereinstimmender neuer PIN zeigt die App eine
      Meldung. Nach zu vielen Fehlversuchen sperrt sie die Eingabe vorübergehend.</li>
  <li>Unter {ui("Info")} stehen die Version mit Build-Nummer und der Hinweis zum Geführten Zugriff (aktivieren unter iOS-Einstellungen
      › Bedienungshilfen › Geführter Zugriff, starten per Dreifachklick auf die Seitentaste). Der Code des Geführten Zugriffs sollte
      nicht mit der Admin-PIN identisch sein. Unter {ui("Rechtliches")} öffnen {ui("Impressum")}, {ui("Datenschutzerklärung")} und
      {ui("Nutzungsbedingungen (EULA)")} die jeweilige Seite im Browser.</li>
</ul>
<div class="box warn"><b>Die PIN kann nicht wiederhergestellt werden.</b> Bei Verlust ist der Admin-Bereich gesperrt. Nur Löschen und
Neuinstallieren der App setzt die PIN zurück, dabei gehen alle Formulare, Verbindungen und wartenden Dokumente auf diesem iPad
verloren. Sichern Sie die Konfiguration deshalb vorab per Export.</div>

<h2 id="zuruecksetzen">Alle Daten zurücksetzen</h2>
<p>{ui("Alle Daten zurücksetzen")} löscht Formulare, Verbindungen, Anmeldungen, die Admin-PIN und noch nicht zugestellte Dokumente.
Das iPad startet danach mit der Ersteinrichtung. Vor dem Zurücksetzen fragt die App {ui("Wirklich alles zurücksetzen?")} und nennt,
was verloren ginge (nicht zugestellte Dokumente, noch eingecheckte Personen, Entwürfe bzw. offene Läufe). Erst
{ui("Endgültig zurücksetzen")} löscht. Leeren Sie deshalb zuerst die <a href="verbindungen.html#warteschlange">Warteschlange</a>. Läuft
gerade eine Zustellung, wartet die App bis zu 20 Sekunden ({ui("Wird zurückgesetzt …")}). Kommt die Zustellung nicht zur Ruhe,
meldet sie {ui("Zurücksetzen nicht möglich")} und löscht nichts.</p>
<p>Auf MDM-verwalteten iPads wird die per MDM vorgegebene Konfiguration samt PIN danach automatisch wieder angewendet.</p>
"""

EN = f"""
<p>You find the settings in the admin area under {ui("Settings")}. All changes take effect immediately. After a change,
{ui("Save")} appears at the top right. Tapping it does not save anything extra. It only confirms briefly with {ui("Saved")}
(about 2 seconds), then the button disappears again. So nothing is lost if you leave the settings without tapping it.</p>
{fig("en", "einstellungen", "Settings with kiosk and screensaver", "The settings: kiosk, screensaver, language, appearance, device and archive.")}

<h2>Kiosk</h2>
<ul>
  <li>{ui("Start screen title")}: shown above the tiles, “Welcome” if empty.</li>
  <li>{ui("Reset after N minutes of inactivity")} (default 3 minutes, adjustable from 1 to 30): if nobody touches the iPad, the app asks
      {ui("Are you still there?")} and returns to the start screen after 20 seconds. Unfinished input stays on the iPad as a draft.
      {ui("No timeout (never reset)")} turns this off. If you turn it off again, the value is set to 3 minutes.</li>
  <li>Individual workflows can have their own time, which takes precedence over the global setting. For regular workflows you set it in
      the workflow settings under {ui("Kiosk behavior")} (0 to 60 minutes; at 0 the global setting applies). An attendance list has the
      section {ui("Inactivity")} in its editor: {ui("Custom timeout")} (1 to 120 minutes) or {ui("No timeout (never reset)")}, in which case
      the station stays open until it is closed by hand.</li>
  <li>{ui("Automatically open the only active form")} (default on): if there is only one tile, it starts directly and the selection
      screen is skipped. As long as nothing has been entered there, no inactivity timer runs. The admin entry (five taps at the top
      right) works on all kiosk screens.</li>
</ul>

<h2>Screensaver</h2>
<p>After an adjustable idle time it shows a text, clock, date and your logo, optionally in front of a video and dimmed more at night. The content
drifts slowly so nothing burns into the display. It appears only on the start screen and on the automatically opened single workflow
as long as nothing has been entered there. That includes the attendance station if it is the only active workflow and opens
automatically. It never appears in the middle of an entry. It never appears on a management station on the Mac or in the admin area.
The touch that ends it only wakes the display and does not yet count as input.</p>
<p>The screensaver is off by default. After {ui("Screensaver enabled")} you set:</p>
<ul>
  <li>{ui("After N minutes idle")}: 1 to 60 minutes, default 10.</li>
  <li>{ui("Custom text")}: free text, empty by default.</li>
  <li>{ui("Show clock")} (default on) with {ui("Clock format")}: {ui("24-hour")} (default) or {ui("12-hour (AM/PM)")}.</li>
  <li>{ui("Show date")} (default on).</li>
  <li>{ui("Show logo")} (default off): {ui("Choose logo")} or {ui("Change logo")} picks an image from Photos, {ui("Remove logo")} deletes it.
      The logo is exported and distributed with the configuration.</li>
  <li>{ui("Show video")} (default off): {ui("Choose video")} or {ui("Change video")} picks a video file from Files (.mov or .mp4),
      {ui("Remove video")} deletes it. The video stays on this iPad and is not distributed. It plays muted across the whole screen;
      text, clock, date and logo appear on top of it. In Low Power Mode the video does not play. A short, dark loop is recommended.</li>
  <li>{ui("Dimming")}: slider from 0 to 100%, default 60%.</li>
  <li>{ui("Dim more at night")} (default off): dims additionally at night instead of using a fixed value.</li>
</ul>

<h2>Language and appearance</h2>
<ul>
  <li>{ui("Language")}: {ui("Same as iOS system")}, German or English. The interface changes immediately. Keyboard and system dialogs
      follow only after restarting the app.</li>
  <li>{ui("Font size")}: {ui("Small")}, {ui("Standard")}, {ui("Large")}, {ui("Very large")} or {ui("Maximum")}. It takes effect immediately for
      the whole app and is independent of the iPad setting.</li>
</ul>

<h2>Device, archive and drafts</h2>
<ul>
  <li>{ui("Device name")} and {ui("Location")} appear in <a href="fleet.html#devices">device status</a> so you can tell your iPads
      apart. Both values can also be preset via <a href="mdm-intune.html#applying">MDM</a>.</li>
  <li>{ui("Keep delivered documents for N days")} (section {ui("Archive")}): successfully delivered PDFs stay archived locally for safety
      and are then deleted automatically. Default 30 days, adjustable from 1 to 365 days.</li>
  <li>{ui("Discard drafts automatically")} (section {ui("Drafts")}): saved drafts contain entries, signatures and photos. Without a change
      for the set number of days they are deleted together with their files. Default 30 days, adjustable from 0 to 365. At 0 it reads
      {ui("Never discard drafts automatically")}. This does not apply to open attendance entries or to multi-phase workflows, which have
      their own retention.</li>
</ul>

<h2>Back up and transfer the configuration</h2>
<ul>
  <li>{ui("Export configuration")} / {ui("Import configuration")}: forms with PDFs, connections and kiosk settings as a file (JSON).
      Passwords and the client secret of Microsoft credentials are not included for security reasons and must be entered again on
      each iPad. The other details of the Microsoft credentials (name, tenant, client ID) are included. Good as a
      backup. After the import the app shows a summary and adopts the imported settings in the view.</li>
  <li>{ui("Additional device")}: {ui("Set up another device (QR)")} and {ui("Export provisioningProfile for MDM")}, see
      <a href="fleet.html#qr">Multiple iPads</a> and <a href="mdm-intune.html#profile">MDM and Intune</a>.</li>
</ul>

<h2>Help and security</h2>
<ul>
  <li>{ui("Show setup hints")}, {ui("Start setup guide")} and {ui("Reset hints")} apply to this iPad only. The hints show the setup guide
      and short notes on the next step. {ui("Reset hints")} shows hidden hints and the confirmation before kiosk start again.</li>
  <li>{ui("Change admin PIN")}: in the {ui("Change PIN")} window you enter the current PIN and the new PIN twice (digits only, at least 4),
      using a dedicated number pad. {ui("Save PIN")} completes the change, the app reports {ui("PIN changed.")} and closes the window. If the
      current PIN is wrong, or the new PIN is too short or does not match, the app shows a message. After too many failed attempts it
      locks the input temporarily.</li>
  <li>{ui("About")} shows the version with build number and the Guided Access hint (enable it under iOS Settings › Accessibility › Guided
      Access, start it with a triple click on the side button). The Guided Access code should not be identical to the admin PIN.
      Under {ui("Legal")}, {ui("Legal notice")}, {ui("Privacy Policy")} and {ui("Terms of Use (EULA)")} each open their page in the browser.</li>
</ul>
<div class="box warn"><b>The PIN cannot be recovered.</b> If it is lost, the admin area is locked. Only deleting and reinstalling the
app resets the PIN, and all forms, connections and pending documents on this iPad are lost. So back up the configuration beforehand
with the export.</div>

<h2 id="reset">Reset all data</h2>
<p>{ui("Reset all data")} deletes forms, connections, credentials, the admin PIN and undelivered documents. The iPad then starts with
first-run setup. Before resetting, the app asks {ui("Really reset everything?")} and lists what would be lost (undelivered documents,
people still checked in, drafts or open runs). Only {ui("Reset permanently")} deletes. So empty the
<a href="connections.html#queue">queue</a> first. If a delivery is running, the app waits up to 20 seconds ({ui("Resetting …")}). If the
delivery does not come to rest, it reports {ui("Reset not possible")} and deletes nothing.</p>
<p>On MDM-managed iPads, the configuration set via MDM, including the PIN, is applied again automatically afterwards.</p>
"""

PAGE = {
    "order": 90,
    "slug": {"de": "einstellungen.html", "en": "settings.html"},
    "de": {"nav": "Einstellungen", "title": "Einstellungen",
           "desc": "Kiosk-Timeout, Bildschirmschoner, Sprache, Schriftgröße, Sicherung der Konfiguration, Admin-PIN und Zurücksetzen.",
           "body": DE},
    "en": {"nav": "Settings", "title": "Settings",
           "desc": "Kiosk timeout, screensaver, language, font size, configuration backup, admin PIN and reset.",
           "body": EN},
}
