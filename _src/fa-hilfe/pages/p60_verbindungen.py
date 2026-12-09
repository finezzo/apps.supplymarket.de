from common import fig, ui


def ext(text):
    """Beschriftung aus einem fremden Portal (Entra, SharePoint), nicht aus der App."""
    return f'<span class="ui">{text}</span>'


DE = f"""
<h2>Was eine Verbindung ist</h2>
<p>Eine Verbindung (Konnektor) ist ein Ziel, an das die App fertige Dokumente schickt: eine SharePoint-Bibliothek, ein Netzlaufwerk,
ein FTP- oder SFTP-Server, ein E-Mail-Postfach oder ein Webhook. Sie legen jede Verbindung einmal unter {ui("Verbindungen")} an
und wählen sie danach in beliebig vielen Workflows als Ziel aus.</p>
{fig("de", "verbindungen", "Liste der Verbindungen", "Unter Verbindungen: oben die Microsoft-Anmeldungen, darunter die Konnektoren.")}
<table>
  <tr><th>Typ</th><th>Geeignet für</th><th>Stufe</th></tr>
  <tr><td>{ui("Lokaler Ordner")}</td><td>Ablage auf dem iPad (Dateien-App), zum Testen</td><td>Free</td></tr>
  <tr><td>SharePoint Online</td><td>Dokumentbibliotheken und Listen in Microsoft 365</td><td>Pro</td></tr>
  <tr><td>{ui("SMB-Freigabe")}</td><td>Windows-Server oder NAS im Firmennetz</td><td>Pro</td></tr>
  <tr><td>FTP / FTPS, SFTP (SSH)</td><td>Webspace, Hoster, Dateiserver</td><td>Pro</td></tr>
  <tr><td>{ui("E-Mail (SMTP)")}, {ui("E-Mail über Microsoft 365")}</td><td>Versand als Anhang an feste Adressen</td><td>Pro</td></tr>
  <tr><td>Webhook (HTTP)</td><td>Power Automate, n8n oder eine eigene Schnittstelle</td><td>Pro</td></tr>
</table>

<h2>Für alle Verbindungen gilt</h2>
<ul>
  <li><b>Testen:</b> {ui("Verbindung testen")} speichert und probiert die Verbindung sofort aus. Bei E-Mail-Verbindungen geht dabei
      eine echte Testnachricht an den Standard-Empfänger.</li>
  <li><b>Passwörter:</b> Passwörter, Tokens und Schlüssel liegen nur im Schlüsselbund des iPads. Sie stehen nicht in der
      exportierten Konfigurationsdatei und kommen nur über den verschlüsselten QR-Code, das MDM-Profil oder die zentrale Verteilung
      auf andere iPads (siehe <a href="flotte.html">Mehrere iPads</a>).</li>
  <li><b>Netz im Haus:</b> Für Server mit privater Adresse fragt iOS einmal nach der Berechtigung „Lokales Netzwerk“. Wurde sie
      abgelehnt, schalten Sie sie unter iOS-Einstellungen › Datenschutz &amp; Sicherheit › Lokales Netzwerk › FormsAutomator wieder ein.</li>
</ul>

<h2 id="sharepoint">SharePoint Online</h2>
<p>Die App meldet sich als Anwendung an, nicht mit einem Benutzerkonto. Es gibt also keine Anmeldung am iPad, keine
Mehrfaktor-Abfrage und keine Probleme mit Richtlinien für bedingten Zugriff. Dafür braucht jede Firma eine eigene
App-Registrierung in ihrem Microsoft-365-Mandanten.</p>

<h3>1. App-Registrierung in Microsoft Entra anlegen</h3>
<ol class="steps">
  <li>Im Entra Admin Center (entra.microsoft.com): {ext("App-Registrierungen")} › {ext("Neue Registrierung")}, Kontotyp
      „Nur Konten in diesem Organisationsverzeichnis“.</li>
  <li>Notieren Sie von der Übersichtsseite die {ext("Anwendungs-ID (Client)")} und die {ext("Verzeichnis-ID (Mandant)")}.</li>
  <li>{ext("Zertifikate &amp; Geheimnisse")} › {ext("Neuer geheimer Clientschlüssel")}. Kopieren Sie sofort den <b>Wert</b>
      (er wird nur einmal angezeigt) und notieren Sie das Ablaufdatum.</li>
  <li>{ext("API-Berechtigungen")} › {ext("Berechtigung hinzufügen")} › Microsoft Graph › {ext("Anwendungsberechtigungen")}:
      <ul>
        <li>empfohlen <code>Sites.Selected</code>: Die App sieht nur Websites, die Sie ausdrücklich freigeben;</li>
        <li>oder für einen schnellen Start <code>Sites.ReadWrite.All</code>: Zugriff auf alle Websites.</li>
      </ul>
      Danach {ext("Administratorzustimmung erteilen")}.</li>
  <li>Nur bei <code>Sites.Selected</code>: Geben Sie jede Ziel-Website für die App frei, z.&nbsp;B. mit PnP PowerShell
      (braucht ein Konto mit <code>Sites.FullControl.All</code>):
      <pre>Grant-PnPAzureADAppSitePermission -AppId &lt;Client-ID&gt; -DisplayName FormsAutomator -Site &lt;Website-URL&gt; -Permissions Write</pre></li>
</ol>

<h3>2. Microsoft-Anmeldung in der App</h3>
<ol class="steps">
  <li>{ui("Verbindungen")} › <kbd>+</kbd> › {ui("Microsoft-Anmeldung")}.</li>
  <li>{ui("Anwendungs-ID (Client)")}, {ui("Verzeichnis-ID (Mandant)")} und {ui("Geheimer Clientschlüssel (Wert)")} eintragen.</li>
  <li>{ui("Ablaufdatum aus Entra abrufen")} holt das Ablaufdatum des Schlüssels. 30 Tage vorher warnt die App im Admin-Bereich,
      damit Sie rechtzeitig einen neuen Schlüssel anlegen.</li>
</ol>
<p>Eine Anmeldung reicht für beliebig viele Websites, Bibliotheken und Listen. Die Schritte aus Teil 1 stehen auch in der App unter
{ui("Einrichtungsanleitung")}.</p>

<h3>3. SharePoint-Verbindung anlegen</h3>
<ol class="steps">
  <li><kbd>+</kbd> › SharePoint Online, unter {ui("Anmeldung")} die eben angelegte Microsoft-Anmeldung wählen.</li>
  <li>{ui("Site-URL")} eintragen, z.&nbsp;B. <code>https://firma.sharepoint.com/sites/Formulare</code>. Eine aus dem Browser kopierte
      Adresse einer Bibliothek kürzt die App selbst auf die Website.</li>
  <li>{ui("Bibliothek wählen …")} lädt die Dokumentbibliotheken der Website; wählen Sie das Ziel.</li>
  <li>{ui("Verbindung testen")}. Meldet die App „Zugriff verweigert“, fehlt bei <code>Sites.Selected</code> meist die Freigabe aus Schritt 1.5.</li>
</ol>
<p>Neben Dateien kann ein Workflow seine Werte auch in eine SharePoint-Liste schreiben (Bereich {ui("Listen-Export")} im
Workflow). Für die Anwesenheit siehe <a href="anwesenheit.html#sharepoint-liste">Anwesenheit</a>.</p>

<h2>E-Mail über Microsoft 365</h2>
<p>Nutzt dieselbe Microsoft-Anmeldung. Zusätzlich braucht die App-Registrierung die Anwendungsberechtigung <code>Mail.Send</code>
mit Administratorzustimmung, und als {ui("Absender-Postfach")} ein echtes, lizenziertes Postfach. Ohne weitere Einschränkung darf
die App aus jedem Postfach senden. Wir empfehlen, sie per Exchange-Online-Richtlinie auf ein Postfach zu beschränken:</p>
<pre>New-ApplicationAccessPolicy -AppId &lt;Client-ID&gt; -PolicyScopeGroupId &lt;Absender-Postfach&gt; -AccessRight RestrictAccess</pre>
<div class="box warn"><b>Höchstens 3 MB pro Anhang.</b> Größere Dokumente schickt die App nicht über Microsoft 365. Nehmen Sie dafür
SMTP, SharePoint oder ein Netzlaufwerk.</div>

<h2>Netzlaufwerk (SMB)</h2>
<p>Für eine Freigabe auf einem Windows-Server oder NAS (SMB 2/3). Sie tragen {ui("Host")}, Port (Standard 445),
{ui("Freigabename")} und optional einen Unterordner ein, dazu Benutzername, Passwort und bei Bedarf die Domäne. Fehlende Ordner
legt die App an. Eine Datei mit gleichem Namen wird überschrieben.</p>

<h2>FTP, FTPS und SFTP</h2>
<ul>
  <li><b>FTP / FTPS:</b> Wählen Sie die Verschlüsselung (Standard: explizites FTPS mit AUTH TLS, Port 21). Die App arbeitet nur im
      passiven Modus. Server, die TLS-Sitzungswiederverwendung auf der Datenverbindung verlangen (z.&nbsp;B. manche vsftpd- oder
      FileZilla-Einstellungen), funktionieren nicht.</li>
  <li><b>SFTP (SSH):</b> Viele Hoster bieten nur SFTP an (meist Port 22, Hetzner Storage Box Port 23). Anmeldung nur mit Passwort,
      nicht mit Schlüsseldatei. Beim ersten {ui("Verbindung testen")} zeigt die App den Fingerabdruck des Servers. Vergleichen Sie ihn
      mit den Angaben Ihres Anbieters und tippen Sie auf {ui("Vertrauen und testen")}. Ändert sich der Fingerabdruck später, sendet
      die App nichts mehr an diesen Server.</li>
</ul>

<h2 id="email">E-Mail (SMTP)</h2>
<p>Server, Port (Standard 587 mit STARTTLS), Benutzername und Passwort Ihres Mail-Anbieters, dazu die Absenderadresse. Optional
legen Sie einen Standard-Empfänger, Betreff und Text fest.</p>
<p>Empfänger, Betreff und Text können Sie zusätzlich in jedem Workflow-Ziel einzeln festlegen; leere Felder nehmen den Standard der
Verbindung. Empfänger sind immer feste Adressen. Ohne Empfänger an Ziel oder Verbindung bleibt der Workflow deaktiviert.
Mit {ui("Nach zusätzlichem Empfänger fragen")} kann die Person im Kiosk eine weitere Adresse angeben, die eine Kopie erhält.</p>

<h2 id="platzhalter">Dateinamen, Ordner und Platzhalter</h2>
<p>In Dateiname, Unterordner, Betreff und Text setzen Sie Platzhalter über das <kbd>+</kbd>-Menü ein:</p>
<table>
  <tr><th>Platzhalter</th><th>wird zu</th></tr>
  <tr><td><code>{{workflowName}}</code></td><td>Name des Workflows</td></tr>
  <tr><td><code>{{stepName}}</code></td><td>Name des Schritts</td></tr>
  <tr><td><code>{{var:Name}}</code></td><td>ein erfasster Wert, z.&nbsp;B. Kennzeichen oder Lieferscheinnummer</td></tr>
  <tr><td><code>{{yyyy-MM-dd}}</code>, <code>{{yyyy-MM-dd_HHmmss}}</code></td><td>Datum und Uhrzeit, zu der das Dokument entstanden ist</td></tr>
</table>
<p>Beispiel: Unterordner <code>Übergaben/{{yyyy}}</code>, Dateiname <code>{{var:Kennzeichen}}_{{yyyy-MM-dd}}.pdf</code>. Zeichen, die in Dateinamen nicht erlaubt sind,
ersetzt die App durch einen Bindestrich. Ohne Datum oder Variable im Namen ersetzt jedes neue Dokument das vorige; die App weist
darauf hin.</p>

<h2>Webhook</h2>
<p>Schickt das fertige PDF zusammen mit den erfassten Werten per HTTP POST an eine Adresse, z.&nbsp;B. Power Automate, n8n oder
Ihre eigene Schnittstelle. Wählbar sind Multipart (Datei und JSON) oder ein JSON-Objekt mit dem PDF in Base64, als Anmeldung
keine, Bearer-Token oder Basic Auth. Ins Internet nur über https.</p>

<h2 id="ersatzziel">Ersatzziel</h2>
<p>In jedem Ziel eines Workflows können Sie ein {ui("Ersatzziel")} wählen. Schlägt die Zustellung dreimal hintereinander oder
endgültig fehl, geht dieselbe Datei dorthin, z.&nbsp;B. per E-Mail, wenn das NAS nicht erreichbar ist.</p>

<h2 id="warteschlange">Warteschlange: wenn das Netz weg ist</h2>
<p>Jedes Dokument wird zuerst auf dem iPad gespeichert und dann zugestellt. Ist ein Ziel nicht erreichbar, versucht die App es in
wachsenden Abständen erneut (bis zu einmal pro Stunde) und sofort, wenn das Netz zurück ist. Nichts geht verloren.</p>
<p>Unter {ui("Warteschlange")} im Admin-Bereich sehen Sie alle Dokumente mit Status. Bei Problemen helfen:</p>
<ul>
  <li>{ui("Jetzt erneut versuchen")}: z.&nbsp;B. nachdem Sie ein Passwort korrigiert haben.</li>
  <li>{ui("Dokument teilen")}: das PDF von Hand weitergeben.</li>
  <li>{ui("Löschen")}: verwirft das Dokument, es wird <b>nicht</b> zugestellt.</li>
</ul>
{fig("de", "warteschlange", "Warteschlange mit einem wartenden Dokument", "Die Warteschlange: Das NAS war nicht erreichbar, die App versucht es selbst erneut.")}
<p>Zugestellte Dokumente bleiben als Beleg 30 Tage erhalten; die Dauer stellen Sie unter Einstellungen ein.</p>
"""

EN = f"""
<h2>What a connection is</h2>
<p>A connection (connector) is a destination the app sends finished documents to: a SharePoint library, a network share, an FTP or
SFTP server, an email mailbox or a webhook. You create each connection once under {ui("Connections")} and then pick it as a
destination in as many workflows as you like.</p>
{fig("en", "verbindungen", "List of connections", "Under Connections: Microsoft credentials at the top, connectors below.")}
<table>
  <tr><th>Type</th><th>Suitable for</th><th>Tier</th></tr>
  <tr><td>{ui("Local folder")}</td><td>storage on the iPad (Files app), for testing</td><td>Free</td></tr>
  <tr><td>SharePoint Online</td><td>document libraries and lists in Microsoft 365</td><td>Pro</td></tr>
  <tr><td>{ui("SMB share")}</td><td>Windows server or NAS on the company network</td><td>Pro</td></tr>
  <tr><td>FTP / FTPS, SFTP (SSH)</td><td>web space, hosting providers, file servers</td><td>Pro</td></tr>
  <tr><td>{ui("Email (SMTP)")}, {ui("Email via Microsoft 365")}</td><td>sending as an attachment to fixed addresses</td><td>Pro</td></tr>
  <tr><td>Webhook (HTTP)</td><td>Power Automate, n8n or your own API</td><td>Pro</td></tr>
</table>

<h2>For all connections</h2>
<ul>
  <li><b>Testing:</b> {ui("Test connection")} saves and tries the connection right away. For email connections a real test message
      goes to the default recipient.</li>
  <li><b>Passwords:</b> passwords, tokens and secrets are kept only in the iPad's keychain. They are not in the exported configuration
      file and reach other iPads only via the encrypted QR code, the MDM profile or central distribution (see
      <a href="fleet.html">Multiple iPads</a>).</li>
  <li><b>Local network:</b> for servers with a private address, iOS asks once for the “Local Network” permission. If it was denied,
      turn it back on under iOS Settings › Privacy &amp; Security › Local Network › FormsAutomator.</li>
</ul>

<h2 id="sharepoint">SharePoint Online</h2>
<p>The app signs in as an application, not with a user account. So there is no sign-in on the iPad, no multi-factor prompt and no
trouble with Conditional Access policies. In return, each company needs its own app registration in its Microsoft 365 tenant.</p>

<h3>1. Create an app registration in Microsoft Entra</h3>
<ol class="steps">
  <li>In the Entra admin center (entra.microsoft.com): {ext("App registrations")} › {ext("New registration")}, account type
      “Accounts in this organizational directory only”.</li>
  <li>From the overview page, note the {ext("Application (client) ID")} and the {ext("Directory (tenant) ID")}.</li>
  <li>{ext("Certificates &amp; secrets")} › {ext("New client secret")}. Copy the <b>Value</b> right away (it is shown only once) and
      note the expiry date.</li>
  <li>{ext("API permissions")} › {ext("Add a permission")} › Microsoft Graph › {ext("Application permissions")}:
      <ul>
        <li>recommended <code>Sites.Selected</code>: the app only sees sites you explicitly grant;</li>
        <li>or for a quick start <code>Sites.ReadWrite.All</code>: access to all sites.</li>
      </ul>
      Then {ext("Grant admin consent")}.</li>
  <li>Only with <code>Sites.Selected</code>: grant the app access to each target site, e.g. with PnP PowerShell (requires an
      account with <code>Sites.FullControl.All</code>):
      <pre>Grant-PnPAzureADAppSitePermission -AppId &lt;Client-ID&gt; -DisplayName FormsAutomator -Site &lt;Site-URL&gt; -Permissions Write</pre></li>
</ol>

<h3>2. Microsoft credential in the app</h3>
<ol class="steps">
  <li>{ui("Connections")} › <kbd>+</kbd> › {ui("Microsoft credential")}.</li>
  <li>Enter {ui("Application (client) ID")}, {ui("Directory (tenant) ID")} and {ui("Client secret (value)")}.</li>
  <li>{ui("Fetch expiry date from Entra")} reads the secret's expiry date. 30 days before, the app warns in the admin area so you can
      create a new secret in time.</li>
</ol>
<p>One credential serves any number of sites, libraries and lists. The steps from part 1 are also in the app under
{ui("Setup guide")}.</p>

<h3>3. Create the SharePoint connection</h3>
<ol class="steps">
  <li><kbd>+</kbd> › SharePoint Online, then under {ui("Sign-in")} choose the Microsoft credential you just created.</li>
  <li>Enter the {ui("Site URL")}, e.g. <code>https://company.sharepoint.com/sites/Forms</code>. If you paste a library address
      copied from the browser, the app shortens it to the site.</li>
  <li>{ui("Choose library …")} loads the site's document libraries; pick the destination.</li>
  <li>{ui("Test connection")}. If the app reports “access denied”, with <code>Sites.Selected</code> the grant from step 1.5 is usually missing.</li>
</ol>
<p>Besides files, a workflow can also write its values to a SharePoint list ({ui("List export")} section in the workflow). For
attendance see <a href="attendance.html#sharepoint-list">Attendance</a>.</p>

<h2>Email via Microsoft 365</h2>
<p>Uses the same Microsoft credential. In addition, the app registration needs the application permission <code>Mail.Send</code>
with admin consent, and a real, licensed mailbox as {ui("Sender mailbox")}. Without further restriction the app may send from any
mailbox. We recommend restricting it to one mailbox with an Exchange Online policy:</p>
<pre>New-ApplicationAccessPolicy -AppId &lt;Client-ID&gt; -PolicyScopeGroupId &lt;sender mailbox&gt; -AccessRight RestrictAccess</pre>
<div class="box warn"><b>At most 3 MB per attachment.</b> The app does not send larger documents via Microsoft 365. Use SMTP, SharePoint
or a network share for those.</div>

<h2>Network share (SMB)</h2>
<p>For a share on a Windows server or NAS (SMB 2/3). Enter {ui("Host")}, port (default 445), {ui("Share name")} and optionally a
subfolder, plus username, password and the domain if needed. The app creates missing folders. A file with the same name is
overwritten.</p>

<h2>FTP, FTPS and SFTP</h2>
<ul>
  <li><b>FTP / FTPS:</b> choose the encryption (default: explicit FTPS with AUTH TLS, port 21). The app works in passive mode only.
      Servers that require TLS session reuse on the data connection (e.g. some vsftpd or FileZilla settings) do not work.</li>
  <li><b>SFTP (SSH):</b> many hosting providers offer only SFTP (usually port 22, Hetzner Storage Box port 23). Password login only,
      no key files. On the first {ui("Test connection")} the app shows the server's fingerprint. Compare it with your provider's
      details and tap {ui("Trust and test")}. If the fingerprint changes later, the app stops sending to this server.</li>
</ul>

<h2 id="email">Email (SMTP)</h2>
<p>Server, port (default 587 with STARTTLS), username and password of your mail provider, plus the sender address. Optionally set a
default recipient, subject and text.</p>
<p>You can also set recipients, subject and text for each workflow destination; empty fields use the connection's default.
Recipients are always fixed addresses. Without a recipient on the destination or the connection, the workflow stays deactivated.
With {ui("Ask for an additional recipient")}, the person at the kiosk can enter one more address that receives a copy.</p>

<h2 id="placeholders">File names, folders and placeholders</h2>
<p>In the file name, subfolder, subject and text you insert placeholders from the <kbd>+</kbd> menu:</p>
<table>
  <tr><th>Placeholder</th><th>becomes</th></tr>
  <tr><td><code>{{workflowName}}</code></td><td>name of the workflow</td></tr>
  <tr><td><code>{{stepName}}</code></td><td>name of the step</td></tr>
  <tr><td><code>{{var:Name}}</code></td><td>a captured value, e.g. license plate or delivery note number</td></tr>
  <tr><td><code>{{yyyy-MM-dd}}</code>, <code>{{yyyy-MM-dd_HHmmss}}</code></td><td>date and time the document was created</td></tr>
</table>
<p>Example: subfolder <code>Handovers/{{yyyy}}</code>, file name <code>{{var:Plate}}_{{yyyy-MM-dd}}.pdf</code>. Characters not allowed in file names are replaced by a
hyphen. Without a date or variable in the name, each new document replaces the previous one; the app points this out.</p>

<h2>Webhook</h2>
<p>Sends the finished PDF together with the captured values via HTTP POST to an address, e.g. Power Automate, n8n or your own API.
You choose multipart (file and JSON) or one JSON object with the PDF in Base64, and as authentication none, bearer token or basic
auth. Over the internet, https only.</p>

<h2 id="fallback">Fallback destination</h2>
<p>In each destination of a workflow you can choose a {ui("Fallback destination")}. If delivery fails three times in a row or
permanently, the same file goes there, e.g. by email when the NAS is not reachable.</p>

<h2 id="queue">Queue: when the network is down</h2>
<p>Every document is first saved on the iPad and then delivered. If a destination is unreachable, the app retries at growing
intervals (up to once an hour) and immediately when the network is back. Nothing is lost.</p>
<p>Under {ui("Queue")} in the admin area you see all documents with their status. If there are problems:</p>
<ul>
  <li>{ui("Retry now")}: e.g. after you corrected a password.</li>
  <li>{ui("Share document")}: pass the PDF on by hand.</li>
  <li>{ui("Delete")}: discards the document, it is <b>not</b> delivered.</li>
</ul>
{fig("en", "warteschlange", "Queue with a waiting document", "The queue: the NAS was unreachable, the app retries on its own.")}
<p>Delivered documents are kept as a receipt for 30 days; you set the duration under Settings.</p>
"""

PAGE = {
    "order": 60,
    "slug": {"de": "verbindungen.html", "en": "connections.html"},
    "de": {"nav": "Verbindungen", "title": "Verbindungen: wohin die Dokumente gehen",
           "desc": "SharePoint mit eigener App-Registrierung, Netzlaufwerk, FTP/SFTP, E-Mail und Webhook einrichten, Dateinamen mit Platzhaltern bauen und die Warteschlange verstehen.",
           "body": DE},
    "en": {"nav": "Connections", "title": "Connections: where documents go",
           "desc": "Set up SharePoint with your own app registration, network shares, FTP/SFTP, email and webhooks, build file names with placeholders and understand the queue.",
           "body": EN},
}
