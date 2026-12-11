from common import fig, ui

DE = f"""
<h2>Überblick</h2>
<p>Sobald mehr als ein iPad im Einsatz ist, wollen Sie Formulare und Einstellungen nicht auf jedem Gerät einzeln pflegen.
FormsAutomator nutzt dafür einen gemeinsamen <b>Verwaltungsordner</b> auf SharePoint, einem Netzlaufwerk oder einem
FTP/SFTP-Server. Ein iPad verteilt seinen Stand dorthin, alle anderen holen ihn sich in festen Abständen ab.</p>
<p>Neue iPads richten Sie auf zwei Wegen ein:</p>
<div class="cards">
  <a class="card" href="#qr"><b>Weg A: Von iPad zu iPad</b><span>Ein eingerichtetes iPad zeigt einen verschlüsselten QR-Code,
  das neue iPad scannt ihn. Ohne MDM, ideal für wenige Geräte.</span></a>
  <a class="card" href="mdm-intune.html"><b>Weg B: Zentral per MDM</b><span>App und Konfiguration kommen über Intune, Jamf oder
  Mosyle. Auspacken, fertig. Ideal für viele Geräte.</span></a>
</div>
<p>Welcher Weg zu Ihnen passt, zeigt die Übersicht <a href="erste-schritte.html#szenarien">Welche Einrichtung passt zu Ihnen?</a>
Die Flottenfunktionen gehören zur Stufe Max (in der Startphase hat jeder Max, siehe <a href="lizenz.html">Lizenz</a>).</p>
{fig("de", "flotte-anleitung", "Anleitung Weitere iPads einrichten mit Weg A und Weg B", "Die Anleitung in der App: Synchronisation › Weitere iPads einrichten (Anleitung).")}

<h2 id="sync">Zentrale Verwaltung einrichten</h2>
<ol class="steps">
  <li>Legen Sie unter <a href="verbindungen.html">Verbindungen</a> eine Verbindung zum gemeinsamen Ordner an (SharePoint, SMB,
      FTP oder SFTP).</li>
  <li>{ui("Synchronisation")} › {ui("Zentrale Verwaltung einrichten (Assistent)")}.</li>
  <li>Wählen Sie die Verbindung, dann mit {ui("Ordner durchsuchen")} den Ordner und den Takt, z.&nbsp;B. alle 15 Minuten.</li>
  <li>Zum Schluss verteilen Sie Ihre Formulare und Einstellungen ein erstes Mal.</li>
</ol>
{fig("de", "flotte-sync-assistent", "Assistent Zentrale Verwaltung einrichten", "Der Assistent erklärt die drei Schritte Verbindung, Ordner und Takt, Verteilen.", kind="sheet")}

<h3>Was übertragen wird</h3>
<ul>
  <li>Workflows mit ihren PDFs, Verbindungen (ohne Passwörter), Microsoft-Anmeldungen (ohne Schlüssel) und die Kiosk-Einstellungen.</li>
  <li>PDFs, die Sie direkt in den Ordner legen, kommen als neue, inaktive Formulare an. CSV-Dateien werden zu Datenlisten. So kann
      die IT Formulare auch vom PC aus pflegen.</li>
  <li><b>Nicht</b> übertragen werden Passwörter, die Admin-PIN, Gerätename und Standort sowie das Video des Bildschirmschoners.</li>
</ul>

<h3>Verteilen und Abrufen</h3>
<p>Kein iPad ist „Chef“: Der Ordner ist der gemeinsame Stand. Nach eigenen Änderungen tippen Sie in der Quelle einmal auf
{ui("Meine Formulare verteilen (hochladen)")}. Die anderen iPads holen sich den Stand im eingestellten Takt; mit
{ui("Neuesten Stand abrufen (herunterladen)")} geht es sofort.</p>
{fig("de", "flotte-sync", "Bildschirm Synchronisation mit einer Quelle", "Die Synchronisation mit Assistent, Anleitung, QR-Übernahme und der Quelle „Flotte“.")}
<div class="box"><b>Der Ordner gewinnt.</b> Holt ein iPad einen neuen Stand ab, ersetzt er Änderungen, die auf diesem iPad nicht
verteilt wurden. Liegt im Ordner ein neuerer Stand als auf dem iPad, verweigert die App das Verteilen, bis Sie abgerufen haben.
So überschreibt niemand versehentlich die Arbeit eines anderen.</div>

<h3>Signierte Konfiguration</h3>
<p>Jede Flotte hat einen eigenen Signaturschlüssel. Das erste iPad erzeugt ihn, alle weiteren bekommen ihn nur über den QR-Code oder
das MDM-Profil, nie über den Ordner. Jedes iPad prüft die Signatur, bevor es einen Stand übernimmt. Hat jemand den Ordner
verändert, übernimmt die App nichts und meldet „nicht gültig signiert“.</p>

<h3 id="secrets">Passwörter zentral erneuern</h3>
<p>Läuft z.&nbsp;B. der geheime Schlüssel einer Microsoft-Anmeldung ab, müssen Sie ihn nicht auf jedem iPad neu eingeben. Tragen
Sie ihn auf einem iPad ein und wählen Sie in der Quelle {ui("Secrets verschlüsselt an Flotte verteilen")}. Die anderen iPads
übernehmen ihn beim nächsten Abruf. Die Datei im Ordner ist mit dem Flottenschlüssel verschlüsselt.</p>

<h2 id="qr">Weg A: Neues iPad per QR-Code</h2>
<ol class="steps">
  <li>Richten Sie ein iPad vollständig ein, mit Verbindungen und zentraler Verwaltung.</li>
  <li>Dort: {ui("Einstellungen")} › {ui("Weiteres Gerät einrichten (QR)")}. Das Gerät zeigt einen QR-Code und, getrennt davon, einen
      Bestätigungscode. Beide sind nie gleichzeitig zu sehen.</li>
  <li>Am neuen iPad: App installieren und öffnen, in der Ersteinrichtung {ui("Von anderem Gerät übernehmen")} wählen, den QR-Code
      scannen und den Bestätigungscode eingeben.</li>
  <li>Fertig: Verbindungen samt Passwörtern und der Flottenschlüssel sind übernommen, die Formulare kommen über die Synchronisation.
      Das neue iPad legt seine eigene Admin-PIN fest.</li>
</ol>
{fig("de", "flotte-qr", "Bildschirm Weiteres Gerät einrichten mit QR-Code", "Große Konfigurationen werden auf mehrere QR-Codes verteilt, die automatisch wechseln. Das neue iPad braucht alle.")}
<p>Ohne den Bestätigungscode ist der QR-Code wertlos. Notieren Sie den Code, blenden Sie ihn aus und lassen Sie dann den QR-Code
scannen.</p>

<h2 id="beitreten">Nachträglich beitreten</h2>
<p>Ein iPad, das schon in Benutzung ist, kann jederzeit in die Flotte kommen. Sie müssen es dafür nicht zurücksetzen.</p>
<ol class="steps">
  <li>Auf einem eingerichteten Gerät (iPad oder Mac): {ui("Einstellungen")} › {ui("Weiteres Gerät einrichten (QR)")}.</li>
  <li>Auf dem iPad, das beitreten soll: {ui("Synchronisation")} › {ui("Von anderem Gerät übernehmen (QR)")}, den Hinweis bestätigen,
      den QR-Code scannen und den Bestätigungscode eingeben.</li>
  <li>Danach in der Quelle {ui("Neuesten Stand abrufen (herunterladen)")}. Die Formulare der Flotte kommen auf das iPad.</li>
</ol>
<div class="box"><b>Was mit den vorhandenen Daten passiert.</b>
<ul>
  <li>Gelöscht wird nichts. Ersetzt wird nur der Flottenschlüssel des iPads.</li>
  <li>Verbindungen, Anmeldungen und Sync-Quellen des anderen Geräts kommen dazu. War das iPad von Hand eingerichtet, stehen danach
      manche doppelt in der Liste. Die überzähligen können Sie löschen.</li>
  <li>Beim Abrufen ersetzt die Flotte Formulare mit gleichem Namen durch ihren Stand. Formulare, die es nur auf diesem iPad
      gibt, bleiben erhalten.</li>
  <li>Sollen diese Formulare auch auf die anderen Geräte, tippen Sie nach dem Abrufen auf {ui("Meine Formulare verteilen (hochladen)")}.</li>
</ul></div>

<h2 id="geraete">Geräte-Status</h2>
<p>Unter {ui("Geräte-Status")} sehen Sie alle iPads, die in den Ordner berichten: Name, Standort, Seriennummer, Version, letzte
Synchronisation, offene Dokumente und Fehler. Oben zählt die App, wie viele Geräte aktuell, veraltet oder fehlerhaft sind.</p>
{fig("de", "flotte-geraete", "Geräte-Status mit acht iPads", "Der Geräte-Status: zwei iPads haben noch nicht zugestellte Dokumente, eines ist veraltet.")}
<p>Name und Standort stellen Sie am iPad unter Einstellungen › Gerät ein oder geben sie per MDM vor. Die Seriennummer kann iOS einer
App nicht verraten; sie kommt nur per MDM (siehe <a href="mdm-intune.html#schluessel">MDM-Schlüssel</a>).</p>

<h2 id="mac">Verwaltung am Mac</h2>
<p>Auf einem Mac mit Apple-Chip läuft FormsAutomator als Verwaltungsstation: voller Admin-Bereich ohne Lizenz, aber ohne
Kiosk-Modus. Dort pflegen Sie Formulare bequem mit Maus und Tastatur, verteilen sie an die Flotte, behalten den Geräte-Status im
Blick und kopieren das MDM-Profil direkt in die Intune-Konsole. Die Verwaltungsstation zählt nicht als Gerät.</p>
<p>Am einfachsten richten Sie den Mac als erstes Gerät ein: Verbindungen und {ui("Zentrale Verwaltung einrichten (Assistent)")} am Mac
anlegen. Die iPads übernehmen danach vom Mac: Am Mac {ui("Einstellungen")} › {ui("Weiteres Gerät einrichten (QR)")} öffnen und den Code
mit dem iPad vom Bildschirm scannen. Für viele iPads ist <a href="mdm-intune.html">Weg B über MDM</a> bequemer; das Profil dafür
exportieren Sie auch am Mac.</p>

<h2>Gut zu wissen</h2>
<ul>
  <li>Nehmen Sie für die Verwaltung einen eigenen, leeren Ordner, in den nur die Verwaltung schreiben darf, keine bestehende Ablage.
      Jede PDF darin wird auf allen Geräten zum Formular, jede CSV zur Datenliste. Liegen schon Dateien im gewählten Ordner, warnt die App (ab 1.1.3).</li>
  <li>Ein von Hand eingerichtetes iPad hat einen eigenen Flottenschlüssel und darf nicht verteilen.
      <a href="#beitreten">Nachträglich beitreten</a> beschreibt, wie es in die Flotte kommt.</li>
  <li>Zwei Quellen sollten nie auf denselben Ordner zeigen.</li>
  <li>Als Sicherung legen Sie unter Einstellungen › {ui("Konfiguration exportieren")} eine Datei ab. Passwörter sind darin nicht
      enthalten und müssen nach dem Import neu eingegeben werden.</li>
</ul>
"""

EN = f"""
<h2>Overview</h2>
<p>As soon as more than one iPad is in use, you don't want to maintain forms and settings on each device separately. FormsAutomator
uses a shared <b>management folder</b> on SharePoint, a network share or an FTP/SFTP server for this. One iPad distributes its
setup there, all others fetch it at fixed intervals.</p>
<p>There are two ways to set up new iPads:</p>
<div class="cards">
  <a class="card" href="#qr"><b>Path A: iPad to iPad</b><span>A configured iPad shows an encrypted QR code, the new iPad scans it.
  No MDM needed, ideal for a few devices.</span></a>
  <a class="card" href="mdm-intune.html"><b>Path B: Centrally via MDM</b><span>App and configuration arrive via Intune, Jamf or
  Mosyle. Unbox and done. Ideal for many devices.</span></a>
</div>
<p>Which path fits you is shown in the overview <a href="getting-started.html#scenarios">Which setup fits you?</a>
The fleet features are part of the Max tier (during the launch phase everyone has Max, see <a href="license.html">License</a>).</p>
{fig("en", "flotte-anleitung", "Guide Set up more iPads with path A and path B", "The guide in the app: Synchronization › Set up more iPads (guide).")}

<h2 id="sync">Set up central management</h2>
<ol class="steps">
  <li>Under <a href="connections.html">Connections</a>, create a connection to the shared folder (SharePoint, SMB, FTP or SFTP).</li>
  <li>{ui("Synchronization")} › {ui("Set up central management (assistant)")}.</li>
  <li>Choose the connection, then the folder and the interval, e.g. every 15 minutes.</li>
  <li>Finally, distribute your forms and settings for the first time.</li>
</ol>
{fig("en", "flotte-sync-assistent", "Assistant Set up central management", "The assistant explains the three steps: connection, folder and interval, distribute.", kind="sheet")}

<h3>What is transferred</h3>
<ul>
  <li>Workflows with their PDFs, connections (without passwords), Microsoft credentials (without secrets) and the kiosk settings.</li>
  <li>PDFs you put directly into the folder arrive as new, inactive forms. CSV files become data lists. So IT can also maintain forms
      from a PC.</li>
  <li><b>Not</b> transferred: passwords, the admin PIN, device name and location, and the screensaver video.</li>
</ul>

<h3>Distribute and fetch</h3>
<p>No iPad is the “master”: the folder is the shared state. After your own changes, tap
{ui("Distribute my forms (upload)")} once in the source. The other iPads fetch the state at the set interval; with
{ui("Fetch latest (download)")} it happens right away.</p>
{fig("en", "flotte-sync", "Synchronization screen with one source", "Synchronization with assistant, guide, QR adoption and the source “Fleet”.")}
<div class="box"><b>The folder wins.</b> When an iPad fetches a new state, it replaces changes that were not distributed from this
iPad. If the folder holds a newer state than the iPad, the app refuses to distribute until you have fetched. So nobody accidentally
overwrites someone else's work.</div>

<h3>Signed configuration</h3>
<p>Each fleet has its own signing key. The first iPad creates it; all others receive it only via the QR code or the MDM profile,
never via the folder. Every iPad checks the signature before it applies a state. If someone tampered with the folder, the app
applies nothing and reports “not validly signed”.</p>

<h3 id="secrets">Renew passwords centrally</h3>
<p>If, for example, the client secret of a Microsoft credential expires, you don't have to re-enter it on every iPad. Enter it on one
iPad and choose {ui("Distribute secrets to the fleet (encrypted)")} in the source. The other iPads take it over at their next fetch.
The file in the folder is encrypted with the fleet key.</p>

<h2 id="qr">Path A: New iPad via QR code</h2>
<ol class="steps">
  <li>Set up one iPad completely, with connections and central management.</li>
  <li>There: {ui("Settings")} › {ui("Set up another device (QR)")}. The device shows a QR code and, separately, a confirmation code. The two
      are never visible at the same time.</li>
  <li>On the new iPad: install and open the app, choose {ui("Adopt from another device")} during first-run setup, scan the QR code and
      enter the confirmation code.</li>
  <li>Done: connections including passwords and the fleet key are adopted, the forms arrive via synchronization. The new iPad sets
      its own admin PIN.</li>
</ol>
{fig("en", "flotte-qr", "Set up another device screen with QR code", "Large configurations are split across several QR codes that change automatically. The new iPad needs all of them.")}
<p>Without the confirmation code the QR code is worthless. Note the code, hide it, and then let the QR code be scanned.</p>

<h2 id="join">Joining later</h2>
<p>An iPad that is already in use can join the fleet at any time. You don't need to reset it.</p>
<ol class="steps">
  <li>On a configured device (iPad or Mac): {ui("Settings")} › {ui("Set up another device (QR)")}.</li>
  <li>On the iPad that should join: {ui("Synchronization")} › {ui("Adopt from another device (QR)")}, confirm the notice, scan the
      QR code and enter the confirmation code.</li>
  <li>Then {ui("Fetch latest (download)")} in the source. The fleet's forms arrive on the iPad.</li>
</ol>
<div class="box"><b>What happens to existing data.</b>
<ul>
  <li>Nothing is deleted. Only the iPad's fleet key is replaced.</li>
  <li>The other device's connections, credentials and sync sources are added. If the iPad was set up by hand, some of them appear
      twice afterwards. You can delete the extra ones.</li>
  <li>When fetching, the fleet replaces forms with the same name with its version. Forms that exist only on this iPad are
      kept.</li>
  <li>To make those forms available on the other devices too, tap {ui("Distribute my forms (upload)")} after fetching.</li>
</ul></div>

<h2 id="devices">Device status</h2>
<p>Under {ui("Device status")} you see all iPads that report to the folder: name, location, serial number, version, last sync,
pending documents and errors. At the top the app counts how many devices are up to date, outdated or have errors.</p>
{fig("en", "flotte-geraete", "Device status with eight iPads", "Device status: two iPads still have undelivered documents, one is outdated.")}
<p>You set name and location on the iPad under Settings › Device or provide them via MDM. iOS does not reveal the serial number to
apps; it only comes via MDM (see <a href="mdm-intune.html#keys">MDM keys</a>).</p>

<h2 id="mac">Management on the Mac</h2>
<p>On a Mac with Apple silicon, FormsAutomator runs as a management station: full admin area without a license, but no kiosk mode.
There you maintain forms comfortably with mouse and keyboard, distribute them to the fleet, keep an eye on device status and copy the
MDM profile straight into the Intune console. The management station does not count as a device.</p>
<p>The easiest way is to set up the Mac as the first device: create the connections and {ui("Set up central management (assistant)")}
on the Mac. The iPads then adopt from the Mac: open {ui("Settings")} › {ui("Set up another device (QR)")} on the Mac and scan the code
from the screen with the iPad. For many iPads, <a href="mdm-intune.html">path B via MDM</a> is more convenient; you can export the
profile for it on the Mac as well.</p>

<h2>Good to know</h2>
<ul>
  <li>Use a separate, empty folder for management that only administrators can write to, not an existing file share.
      Every PDF in it becomes a form on all devices, every CSV a data list. If the chosen folder already contains files, the app warns you (from 1.1.3).</li>
  <li>An iPad set up by hand has its own fleet key and is not allowed to distribute.
      <a href="#join">Joining later</a> describes how to bring it into the fleet.</li>
  <li>Two sources should never point to the same folder.</li>
  <li>As a backup, save a file under Settings › {ui("Export configuration")}. Passwords are not included and must be re-entered after
      the import.</li>
</ul>
"""

PAGE = {
    "order": 70,
    "slug": {"de": "flotte.html", "en": "fleet.html"},
    "de": {"nav": "Mehrere iPads", "title": "Mehrere iPads zentral verwalten",
           "desc": "Formulare und Einstellungen über einen gemeinsamen Ordner an alle iPads verteilen, neue iPads per QR-Code einrichten und den Geräte-Status im Blick behalten.",
           "body": DE},
    "en": {"nav": "Multiple iPads", "title": "Manage multiple iPads centrally",
           "desc": "Distribute forms and settings to all iPads through a shared folder, set up new iPads by QR code and keep track of device status.",
           "body": EN},
}
