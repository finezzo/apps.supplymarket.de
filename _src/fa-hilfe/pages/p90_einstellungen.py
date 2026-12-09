from common import fig, ui

DE = f"""
<p>Die Einstellungen finden Sie im Admin-Bereich unter {ui("Einstellungen")}. Alle Änderungen wirken sofort.</p>
{fig("de", "einstellungen", "Einstellungen mit Kiosk und Bildschirmschoner", "Die Einstellungen: Kiosk, Bildschirmschoner, Sprache, Darstellung, Gerät und Archiv.")}

<h2>Kiosk</h2>
<ul>
  <li>{ui("Titel auf dem Startbildschirm")}: steht über den Kacheln, ohne Eintrag „Willkommen“.</li>
  <li>{ui("Zurücksetzen nach N Minuten Inaktivität")} (Standard 3 Minuten): Rührt niemand das iPad an, fragt die App
      {ui("Sind Sie noch da?")} und kehrt nach 20 Sekunden zum Startbildschirm zurück. Angefangene Eingaben bleiben als Entwurf auf dem
      iPad. Mit {ui("Kein Timeout (nie zurücksetzen)")} schalten Sie das ab. Einzelne Workflows können eine eigene Zeit haben.</li>
  <li>{ui("Einziges aktives Formular automatisch öffnen")}: Gibt es nur eine Kachel, startet sie direkt.</li>
</ul>

<h2>Bildschirmschoner</h2>
<p>Zeigt nach einer einstellbaren Ruhezeit einen Schriftzug, Uhr, Datum, Ihr Logo oder ein Video, auf Wunsch nachts stärker
abgedunkelt. Der Inhalt wandert langsam, damit sich nichts ins Display einbrennt. Er erscheint nur auf dem Startbildschirm und auf
einem automatisch geöffneten Formular, solange noch nichts eingegeben wurde. Das Video wird nicht an andere iPads verteilt.</p>

<h2>Sprache und Darstellung</h2>
<ul>
  <li>{ui("Sprache")}: {ui("Wie iOS-System")}, Deutsch oder English. Tastatur und Systemdialoge folgen erst nach einem Neustart der App.</li>
  <li>{ui("Schriftgröße")}: von Klein bis Maximal, für die ganze App und unabhängig von der Einstellung des iPads.</li>
</ul>

<h2>Gerät, Archiv und Entwürfe</h2>
<ul>
  <li>{ui("Gerätename")} und {ui("Standort")} erscheinen im <a href="flotte.html#geraete">Geräte-Status</a>.</li>
  <li>{ui("Archiv")}: Zugestellte Dokumente bleiben als Beleg 30 Tage auf dem iPad (1 bis 365 Tage).</li>
  <li>{ui("Entwürfe")}: Angefangene Formulare werden nach der eingestellten Zahl von Tagen verworfen, bei 0 nie.</li>
</ul>

<h2>Konfiguration sichern und übertragen</h2>
<ul>
  <li>{ui("Konfiguration exportieren")} / {ui("Konfiguration importieren")}: Formulare mit PDFs, Verbindungen und Einstellungen als
      Datei. Passwörter und Microsoft-Anmeldungen sind nicht enthalten. Gut als Sicherung.</li>
  <li>{ui("Weiteres iPad")}: {ui("Neues iPad einrichten (QR)")} und {ui("provisioningProfile für MDM exportieren")}, siehe
      <a href="flotte.html#qr">Mehrere iPads</a> und <a href="mdm-intune.html#profil">MDM und Intune</a>.</li>
</ul>

<h2>Hilfe und Sicherheit</h2>
<ul>
  <li>{ui("Einrichtungshilfen anzeigen")}, {ui("Einrichtungsassistent starten")} und {ui("Hinweise zurücksetzen")} gelten nur für
      dieses iPad.</li>
  <li>{ui("Admin-PIN ändern")}: aktuelle PIN, dann zweimal die neue PIN (nur Ziffern, mindestens 4).</li>
  <li>Unter {ui("Info")} stehen die Version und der Hinweis zum Geführten Zugriff, unter {ui("Rechtliches")} Impressum,
      Datenschutzerklärung und Nutzungsbedingungen.</li>
</ul>

<h2 id="zuruecksetzen">Alle Daten zurücksetzen</h2>
<p>{ui("Alle Daten zurücksetzen")} löscht Formulare, Verbindungen, Anmeldungen, die Admin-PIN und noch nicht zugestellte Dokumente.
Das iPad startet danach mit der Ersteinrichtung. Vorher nennt die App, was verloren ginge (offene Dokumente, anwesende Personen,
Entwürfe). Leeren Sie deshalb zuerst die <a href="verbindungen.html#warteschlange">Warteschlange</a>. Läuft gerade eine Zustellung,
bricht die App ab und löscht nichts.</p>
<p>Auf MDM-verwalteten iPads wird die per MDM vorgegebene Konfiguration samt PIN danach automatisch wieder angewendet.</p>
"""

EN = f"""
<p>You find the settings in the admin area under {ui("Settings")}. All changes take effect immediately.</p>
{fig("en", "einstellungen", "Settings with kiosk and screensaver", "The settings: kiosk, screensaver, language, appearance, device and archive.")}

<h2>Kiosk</h2>
<ul>
  <li>{ui("Start screen title")}: shown above the tiles, “Welcome” if empty.</li>
  <li>{ui("Reset after N minutes of inactivity")} (default 3 minutes): if nobody touches the iPad, the app asks
      {ui("Are you still there?")} and returns to the start screen after 20 seconds. Unfinished input stays on the iPad as a draft.
      {ui("No timeout (never reset)")} turns this off. Individual workflows can have their own time.</li>
  <li>{ui("Automatically open the only active form")}: if there is only one tile, it starts directly.</li>
</ul>

<h2>Screensaver</h2>
<p>After an adjustable idle time it shows a text, clock, date, your logo or a video, optionally dimmed more at night. The content
drifts slowly so nothing burns into the display. It appears only on the start screen and on an automatically opened form as long as
nothing has been entered. The video is not distributed to other iPads.</p>

<h2>Language and appearance</h2>
<ul>
  <li>{ui("Language")}: {ui("Same as iOS system")}, German or English. Keyboard and system dialogs follow only after restarting the app.</li>
  <li>{ui("Font size")}: from Small to Maximum, for the whole app and independent of the iPad setting.</li>
</ul>

<h2>Device, archive and drafts</h2>
<ul>
  <li>{ui("Device name")} and {ui("Location")} appear in <a href="fleet.html#devices">device status</a>.</li>
  <li>{ui("Archive")}: delivered documents stay on the iPad as a receipt for 30 days (1 to 365 days).</li>
  <li>{ui("Drafts")}: unfinished forms are discarded after the set number of days, never at 0.</li>
</ul>

<h2>Back up and transfer the configuration</h2>
<ul>
  <li>{ui("Export configuration")} / {ui("Import configuration")}: forms with PDFs, connections and settings as a file. Passwords and
      Microsoft credentials are not included. Good as a backup.</li>
  <li>{ui("Additional iPad")}: {ui("Set up new iPad (QR)")} and {ui("Export provisioningProfile for MDM")}, see
      <a href="fleet.html#qr">Multiple iPads</a> and <a href="mdm-intune.html#profile">MDM and Intune</a>.</li>
</ul>

<h2>Help and security</h2>
<ul>
  <li>{ui("Show setup hints")}, {ui("Start setup guide")} and {ui("Reset hints")} apply to this iPad only.</li>
  <li>{ui("Change admin PIN")}: current PIN, then the new PIN twice (digits only, at least 4).</li>
  <li>{ui("About")} shows the version and the Guided Access hint, {ui("Legal")} the legal notice, privacy policy and terms of use.</li>
</ul>

<h2 id="reset">Reset all data</h2>
<p>{ui("Reset all data")} deletes forms, connections, credentials, the admin PIN and undelivered documents. The iPad then starts with
first-run setup. Beforehand the app lists what would be lost (pending documents, people checked in, drafts). So empty the
<a href="connections.html#queue">queue</a> first. If a delivery is running, the app aborts and deletes nothing.</p>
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
