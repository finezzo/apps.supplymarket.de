from common import fig, ui


def ext(text):
    """Beschriftung aus einem fremden Portal (Entra, SharePoint), nicht aus der App."""
    return f'<span class="ui">{text}</span>'


DE = f"""
<h2>Was eine Verbindung ist</h2>
<p>Eine Verbindung (Konnektor) ist ein Ziel, an das die App fertige Dokumente schickt: eine SharePoint-Bibliothek, ein Netzlaufwerk,
ein FTP- oder SFTP-Server, ein E-Mail-Postfach oder ein Webhook. Sie legen jede Verbindung einmal unter {ui("Verbindungen")} an
und wählen sie danach in beliebig vielen Workflows und Abläufen als Ziel aus. Dort heißt die Auswahl {ui("Konnektor")}, der Dialog
{ui("Zustellziel")}.</p>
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
<p>Auch eine {ui("Microsoft-Anmeldung")} anzulegen gehört zu Pro.</p>

<h2>Eine Verbindung anlegen und verwalten</h2>
<ol class="steps">
  <li>{ui("Verbindungen")} › <kbd>+</kbd> ({ui("Hinzufügen")}) und den Typ wählen. Die neue Verbindung heißt zunächst
      „Neu: Typname“, z.&nbsp;B. „Neu: SMB-Freigabe“.</li>
  <li>Tippen Sie die Verbindung an. Unter {ui("Allgemein")} ändern Sie den {ui("Name")}. Vergeben Sie sprechende Namen, denn nur an ihnen
      erkennen Sie die Verbindungen später in der Zielauswahl.</li>
  <li>Füllen Sie die Felder des Typs aus (siehe unten) und tippen Sie auf {ui("Verbindung testen")}.</li>
</ol>
<ul>
  <li><b>Speichern:</b> Die App speichert beim Verlassen des Dialogs und vor jedem Test. {ui("Speichern")} oben rechts schließt den Dialog.</li>
  <li><b>Löschen:</b> Wischen Sie die Zeile nach links oder halten Sie sie gedrückt. Wird die Verbindung noch von Workflows,
      Synchronisations-Quellen oder wartenden Dokumenten verwendet, meldet die App {ui("Verbindung wird noch verwendet")} und löscht nichts.
      Beim Löschen entfernt die App auch die gespeicherten Zugangsdaten. Dasselbe gilt für Microsoft-Anmeldungen
      ({ui("Anmeldung wird noch verwendet")}, solange ein Konnektor sie nutzt).</li>
  <li><b>Fehlende Passwörter:</b> Fehlt einer Verbindung das Passwort auf diesem iPad, z.&nbsp;B. nach einer Wiederherstellung aus einem Backup oder
      nach einem Import, steht in der Liste eine orange Zeile: {ui("Passwort fehlt — bitte neu eingeben")}. Bei Microsoft-Anmeldungen heißt sie
      {ui("Secret fehlt — bitte neu eingeben")}, am SharePoint- oder Microsoft-365-Konnektor {ui("Secret der Microsoft-Anmeldung fehlt — bitte dort neu eingeben")}.
      Solange das Passwort fehlt, schlägt die Zustellung dauerhaft fehl. Geben Sie es in der Verbindung neu ein und tippen Sie in der
      Warteschlange auf {ui("Alle fehlgeschlagenen erneut versuchen")}. Kein Passwort ist nötig bei FTP mit Benutzer <code>anonymous</code> oder
      <code>ftp</code>, SMB mit Benutzer <code>guest</code>, SMTP ohne Benutzername und Webhook ohne Anmeldung.</li>
</ul>

<h2 id="testen">Verbindung testen</h2>
<p>{ui("Verbindung testen")} speichert die Verbindung und probiert sie sofort aus. Das Ergebnis erscheint im Dialog {ui("Testergebnis")}:
{ui("Verbindung erfolgreich. ✓")} oder „Fehler:“ mit der Meldung des Servers. Was der Test prüft:</p>
{fig("de", "verbindung-neu", "Verbindungen mit geöffnetem Menü zum Anlegen", "Über „+“ unter Verbindungen wählen Sie den Typ: Lokaler Ordner, Microsoft-Anmeldung, SharePoint Online, FTP/FTPS, SFTP, SMB-Freigabe, E-Mail (SMTP), E-Mail über Microsoft 365 oder Webhook.", kind="crop")}
<table>
  <tr><th>Typ</th><th>Der Test</th></tr>
  <tr><td>{ui("Lokaler Ordner")}</td><td>Legt den Unterordner an.</td></tr>
  <tr><td>SharePoint Online</td><td>Löst die Site auf und liest die gewählte Bibliothek. Ohne {ui("Site-URL")} meldet die App
      „Bitte zuerst die Site-URL eintragen.“ Bei Zugriffsfehlern erscheint „Zugriff verweigert“ (siehe SharePoint).</td></tr>
  <tr><td>{ui("SMB-Freigabe")}</td><td>Verbindet sich mit der Freigabe, liest ihr Stammverzeichnis und legt einen angegebenen Basis-Pfad an.</td></tr>
  <tr><td>FTP / FTPS</td><td>Meldet sich an und legt ein angegebenes Basis-Verzeichnis an.</td></tr>
  <tr><td>SFTP (SSH)</td><td>Beim ersten Mal zuerst die Bestätigung des Fingerabdrucks, danach Anmeldung (siehe SFTP).</td></tr>
  <tr><td>E-Mail (SMTP und Microsoft 365)</td><td>Sendet eine <b>echte Testnachricht</b> an den {ui("Standard-Empfänger")}. Ist keiner eingetragen,
      geht sie an die Absenderadresse; das vermerkt die App im Testergebnis. Betreff: „FormsAutomator: Testnachricht“.</td></tr>
  <tr><td>Webhook (HTTP)</td><td>Sendet einen POST mit <code>{{"test":true,"app":"FormsAutomator","sentAt":"…"}}</code>. Jede Antwort außer 2xx gilt als Fehler.</td></tr>
</table>
<p>Nach einem erfolgreichen Test gleicht die App Synchronisations-Quellen dieser Verbindung, deren letzter Abgleich fehlgeschlagen war, sofort neu ab.</p>

<h2>Für alle Verbindungen gilt</h2>
<ul>
  <li><b>Passwörter:</b> Passwörter, Tokens und Schlüssel liegen nur im Schlüsselbund des iPads. Sie stehen nicht in der
      exportierten Konfigurationsdatei und kommen nur über den verschlüsselten QR-Code, das MDM-Profil oder die zentrale Verteilung
      auf andere iPads (siehe <a href="flotte.html">Mehrere iPads</a>). Die Microsoft-Anmeldung selbst (Name, Anwendungs-ID,
      Verzeichnis-ID, Ablaufdatum) ist dagegen Teil der Konfiguration; nur der geheime Clientschlüssel fehlt.</li>
  <li><b>Ports:</b> Erlaubt sind 1 bis 65535. Bei anderen Werten zeigt die App {ui("Ungültiger Port — erlaubt sind 1 bis 65535.")}.</li>
  <li><b>Netz im Haus:</b> Für Server mit privater Adresse fragt iOS einmal nach der Berechtigung „Lokales Netzwerk“. Wurde sie
      abgelehnt, schalten Sie sie unter iOS-Einstellungen › Datenschutz &amp; Sicherheit › Lokales Netzwerk › FormsAutomator wieder ein.
      Bis dahin bleiben die Dokumente in der Warteschlange und die App versucht es weiter. Die Zeile enthält den Knopf
      {ui("Einstellungen öffnen")}.</li>
  <li><b>Zugestellte Dokumente</b> bleiben als Beleg auf dem iPad (siehe <a href="#warteschlange">Warteschlange</a>).</li>
</ul>

<h2 id="lokal">Lokaler Ordner</h2>
<p>Ein einziges Feld: {ui("Unterordner in Documents")}, Standard <code>Delivered</code>. Bleibt es leer, verwendet die App ebenfalls
<code>Delivered</code>. Die Dokumente liegen in der Dateien-App unter „Auf meinem iPad › FormsAutomator“ im angegebenen Unterordner.
Dieser Typ braucht keine Zugangsdaten, ist in der Free-Stufe nutzbar und taugt zum Testen. Er liegt nur auf diesem iPad und eignet sich
deshalb nicht als Quelle für die zentrale Verteilung der Konfiguration (die geht über SharePoint, FTP, SFTP oder SMB).</p>

<h2 id="sharepoint">SharePoint Online</h2>
<p>Die App meldet sich als Anwendung an, nicht mit einem Benutzerkonto. Es gibt also keine Anmeldung am iPad, keine
Mehrfaktor-Abfrage und keine Probleme mit Richtlinien für bedingten Zugriff. Dafür braucht jede Firma eine eigene
App-Registrierung in ihrem Microsoft-365-Mandanten.</p>
{fig("de", "verbindung-anmeldung", "Microsoft-Anmeldung mit Anwendungs-ID, Verzeichnis-ID und Clientschlüssel", "Die Microsoft-Anmeldung enthält die App-Registrierung aus Entra ID: Anwendungs-ID, Verzeichnis-ID und geheimen Clientschlüssel. Alle Werte im Bild sind Beispiele.", kind="crop")}
{fig("de", "verbindung-sharepoint", "SharePoint-Konnektor mit Anmeldung, Site-URL und Bibliothek", "Der SharePoint-Konnektor nutzt eine Microsoft-Anmeldung und zeigt auf eine Site und eine Dokumentbibliothek. Mit „Verbindung testen“ prüfen Sie die Einstellungen.", kind="crop")}

<h3>1. App-Registrierung in Microsoft Entra anlegen</h3>
<ol class="steps">
  <li>Im Entra Admin Center (entra.microsoft.com): {ext("App-Registrierungen")} › {ext("Neue Registrierung")}, Kontotyp
      „Nur Konten in diesem Organisationsverzeichnis“.</li>
  <li>Notieren Sie von der Übersichtsseite die {ext("Anwendungs-ID (Client)")} und die {ext("Verzeichnis-ID (Mandant)")}.</li>
  <li>{ext("Zertifikate &amp; Geheimnisse")} › {ext("Neuer geheimer Clientschlüssel")}. Kopieren Sie sofort den <b>Wert</b>
      (er wird nur einmal angezeigt) und notieren Sie das Ablaufdatum.</li>
  <li>{ext("API-Berechtigungen")} › {ext("Berechtigung hinzufügen")} › Microsoft Graph › {ext("Anwendungsberechtigungen")}
      (nicht „Delegiert“):
      <ul>
        <li>empfohlen <code>Sites.Selected</code>: Die App sieht nur Websites, die Sie ausdrücklich freigeben;</li>
        <li>oder für einen schnellen Start <code>Sites.ReadWrite.All</code>: Zugriff auf alle Websites. Geht der Schlüssel verloren, ist das
            Risiko höher.</li>
      </ul>
      Danach {ext("Administratorzustimmung erteilen")}.</li>
  <li>Nur bei <code>Sites.Selected</code>: Geben Sie jede Ziel-Website für die App frei, z.&nbsp;B. mit PnP PowerShell
      (braucht ein Konto mit <code>Sites.FullControl.All</code>):
      <pre>Grant-PnPAzureADAppSitePermission -AppId &lt;Client-ID&gt; -DisplayName FormsAutomator -Site &lt;Website-URL&gt; -Permissions Write</pre></li>
</ol>

<h3>2. Microsoft-Anmeldung in der App</h3>
<ol class="steps">
  <li>{ui("Verbindungen")} › <kbd>+</kbd> › {ui("Microsoft-Anmeldung")}. Die neue Anmeldung heißt {ui("Neue Anmeldung")}; ändern Sie
      den {ui("Name")}.</li>
  <li>{ui("Anwendungs-ID (Client)")}, {ui("Verzeichnis-ID (Mandant)")} und {ui("Geheimer Clientschlüssel (Wert)")} eintragen.
      Leerzeichen und Zeilenumbrüche am Rand des Schlüssels entfernt die App beim Speichern.</li>
  <li>{ui("Ablaufdatum aus Entra abrufen")} liest das Ablaufdatum des Schlüssels aus. Eine App darf in der Regel ihr eigenes
      Registrierungsobjekt lesen. Meldet die App „Zugriff verweigert“, ergänzen Sie in Entra die Anwendungsberechtigung
      <code>Application.Read.All</code> oder tragen das Datum von Hand ein: Schalter {ui("Ablaufdatum hinterlegen (Warnung)")}, Feld
      {ui("Läuft ab am")}.</li>
  <li>Tauschen Sie später den Schlüssel aus, verwirft die App beim Speichern das alte Ablaufdatum und ruft das neue nach Möglichkeit selbst ab.
      Sonst tragen Sie es ein.</li>
</ol>
<p>Eine Anmeldung reicht für beliebig viele Websites, Bibliotheken und Listen; das Feld {ui("Verwendet von")} zeigt, wie viele Konnektoren sie
nutzen. Die Schritte aus Teil 1 stehen auch in der App unter {ui("Einrichtungsanleitung")}.</p>
<p><b>Ablauf des Schlüssels:</b> 30 Tage vor dem Ablaufdatum zeigt die App Warnungen: an der Anmeldung (Warnsymbol in der Liste), in den
SharePoint- und Microsoft-365-Verbindungen und als Hinweis für Besucher im Kiosk („Bitte Administrator kontaktieren …“). Nach dem
Ablauf schlagen Übertragungen fehl, bis Sie in Entra einen neuen Schlüssel anlegen und in der Anmeldung eintragen. Sind mehrere iPads
im Einsatz, verteilen Sie den erneuerten Schlüssel mit {ui("Erneuertes Secret an die Flotte verteilen")} (siehe
<a href="flotte.html">Mehrere iPads</a>).</p>

<h3>3. SharePoint-Verbindung anlegen</h3>
<ol class="steps">
  <li><kbd>+</kbd> › SharePoint Online, unter {ui("Anmeldung")} die eben angelegte Microsoft-Anmeldung wählen. Ist noch keine vorhanden,
      weist die App darauf hin. Gibt es schon welche, trägt die App die erste vorab ein.</li>
  <li>{ui("Site-URL")} eintragen, z.&nbsp;B. <code>https://example.sharepoint.com/sites/Formulare</code>. Eine aus dem Browser kopierte
      Adresse einer Bibliothek kürzt die App selbst auf die Website.</li>
  <li>{ui("Bibliothek wählen …")} lädt die Dokumentbibliotheken der Website; wählen Sie das Ziel. Später heißt der Knopf
      {ui("Bibliothek ändern …")}.</li>
  <li>{ui("Verbindung testen")}. Meldet die App „Zugriff verweigert“, fehlt bei <code>Sites.Selected</code> meist die Freigabe aus Schritt 1.5.</li>
</ol>
<p><b>Unterordner:</b> Die Verbindung legt nur Website und Bibliothek fest. In welchen Ordner der Bibliothek ein Dokument kommt,
stellen Sie je Zustellziel im Workflow unter {ui("Unterordner")} ein, z.&nbsp;B. <code>Wareneingang/2026</code>; Ebenen trennen Sie mit
<code>/</code>. Der Pfad zählt ab der obersten Ebene der Bibliothek (siehe <a href="formulare.html#eingaben-beim-start-und-dateinamen">Formulare</a>).</p>
<p>Ändern Sie später die Site-URL auf eine andere Website, verwirft die App die gewählte Bibliothek; wählen Sie sie neu. Tippen Sie die
alte URL wieder ein, stellt die App die Bibliothek wieder her. Listen-Exporte, die noch die alte Website gespeichert haben, ändert die App nicht
von selbst: Wählen Sie dort {ui("Listen laden")} und die Liste neu.</p>
<p>Gleicht eine hochgeladene Datei im Namen einer vorhandenen, ersetzt SharePoint sie und behält die frühere Fassung im Versionsverlauf.
Dateien über 4&nbsp;MB lädt die App in Blöcken von 5&nbsp;MB hoch.</p>
<p>Neben Dateien kann ein Workflow seine Werte auch in eine SharePoint-Liste schreiben (Bereich {ui("Listen-Export")} im
Workflow). Für die Anwesenheit siehe <a href="anwesenheit.html#sharepoint-liste">Anwesenheit</a>.</p>

<h2 id="graphmail">E-Mail über Microsoft 365</h2>
<p>Nutzt dieselbe Microsoft-Anmeldung, aber ohne Postfach-Passwort auf dem Gerät und ohne SMTP. Zusätzlich braucht die App-Registrierung die
Anwendungsberechtigung <code>Mail.Send</code> mit Administratorzustimmung (Schritt 4 aus Teil 1, dort <code>Mail.Send</code> wählen),
und als {ui("Absender-Postfach")} ein echtes, lizenziertes Postfach. Es gibt keinen angemeldeten Benutzer, die App sendet immer aus
diesem Postfach. Ohne weitere Einschränkung darf sie aus jedem Postfach senden. Wir empfehlen, sie per Exchange-Online-Richtlinie auf
ein Postfach zu beschränken:</p>
<pre>New-ApplicationAccessPolicy -AppId &lt;Client-ID&gt; -PolicyScopeGroupId &lt;Absender-Postfach&gt; -AccessRight RestrictAccess</pre>
<p>Die Felder: {ui("Anmeldung")}, {ui("Absender-Postfach")}, {ui("Standard-Empfänger (optional, Komma oder Semikolon)")}, {ui("Standard-Betreff")},
{ui("Standard-Text")} und der Schalter {ui("Nach zusätzlichem Empfänger fragen")} (wie bei SMTP, siehe unten). Dieselbe Kurzanleitung
steht in der App unter {ui("Einrichtung in Microsoft 365 (Anleitung)")}.</p>
<div class="box warn"><b>Höchstens 3 MB pro Anhang.</b> Größere Dokumente schickt die App nicht über Microsoft 365; sie werden dauerhaft
abgelehnt und nicht wiederholt. Nehmen Sie dafür SMTP, SharePoint oder ein Netzlaufwerk, oder teilen Sie das PDF aus der
Warteschlange von Hand. Auch die Antworten 401, 403 und 404 von Microsoft gelten als dauerhafte Fehler, 429 und 5xx als
vorübergehend.</div>

<h2 id="smb">Netzlaufwerk (SMB)</h2>
<p>Für eine Freigabe auf einem Windows-Server oder NAS (SMB 2/3).</p>
<table>
  <tr><th>Feld</th><th>Standard / Hinweis</th></tr>
  <tr><td>{ui("Host")}</td><td>Name oder Adresse des Servers</td></tr>
  <tr><td>{ui("Port")}</td><td>445</td></tr>
  <tr><td>{ui("Freigabename")}</td><td>Name der Freigabe</td></tr>
  <tr><td>{ui("Basis-Pfad in der Freigabe (optional)")}</td><td>Ordner innerhalb der Freigabe, in den alle Dokumente dieser Verbindung gehen</td></tr>
  <tr><td>{ui("Domäne (optional)")}, {ui("Benutzername")}, {ui("Passwort")}</td><td>Anmeldung. Für Gastzugriff Benutzer <code>guest</code>.</td></tr>
</table>
<p>Fehlende Ordner legt die App an. Eine Datei mit gleichem Namen wird überschrieben (die App löscht sie und schreibt sie neu).
Eine Versionshistorie gibt es nicht.</p>

<h2 id="ftp">FTP, FTPS und SFTP</h2>
<h3>FTP / FTPS</h3>
<table>
  <tr><th>Feld</th><th>Standard / Hinweis</th></tr>
  <tr><td>{ui("Host")}, {ui("Port")}</td><td>Port 21. Beim Wechsel der Verschlüsselung auf implizit setzt die App 990, zurück auf 21, aber nur,
      solange der Port noch dem Standard der bisherigen Einstellung entspricht. Einen eigenen Port (z.&nbsp;B. 2121) lässt sie stehen.</td></tr>
  <tr><td>{ui("Verschlüsselung")}</td><td>{ui("Explizites FTPS (AUTH TLS)")} (Standard), {ui("Implizites FTPS (Port 990)")} oder
      {ui("Unverschlüsselt (FTP)")}. Bei „Unverschlüsselt“ warnt die App: Benutzername, Passwort und PDFs gehen im Klartext über das Netz.</td></tr>
  <tr><td>{ui("Basis-Verzeichnis (optional)")}</td><td>Startordner für alle Dokumente; fehlt er, legt die App ihn an.</td></tr>
  <tr><td>{ui("Benutzername")}, {ui("Passwort")}</td><td>Anmeldung. Anonym mit <code>anonymous</code> oder <code>ftp</code> ohne Passwort.</td></tr>
</table>
<p>Die App arbeitet nur im passiven Modus. Antworten des Servers im Bereich 4xx behandelt sie als vorübergehend (neuer Versuch), 5xx
als dauerhaft. Die Verbindung zur Steuerung hat 20 Sekunden Zeit, Auflisten und Download 60, ein Upload 300 Sekunden.
Bei FTPS gibt es keinen Fingerabdruck-Abgleich wie bei SFTP; die App nutzt dafür die TLS-Verschlüsselung des Systems.</p>

<h3 id="sftp">SFTP (SSH)</h3>
<p>Viele Hoster bieten nur SFTP an. Legen Sie dann eine Verbindung vom Typ {ui("SFTP (SSH)")} an, nicht FTP. SFTP ist nicht dasselbe
wie FTPS.</p>
<table>
  <tr><th>Feld</th><th>Standard / Hinweis</th></tr>
  <tr><td>{ui("Host")}, {ui("Port")}</td><td>Port 22; bei der Hetzner Storage Box 23. Ändern Sie Host oder Port, verwirft die App den gespeicherten Fingerabdruck.</td></tr>
  <tr><td>{ui("Basis-Verzeichnis (optional)")}</td><td>Relativ zum Startordner der Anmeldung, ohne führenden Schrägstrich. Leer = Startordner des Benutzers.</td></tr>
  <tr><td>{ui("Benutzername")}, {ui("Passwort")}</td><td>Nur Anmeldung mit Passwort.</td></tr>
</table>
<p>Anbieter-Hinweise der App: Bei IONOS ist das Verzeichnis abgeschottet, geben Sie Pfade relativ und ohne führenden Schrägstrich an.
Bei Strato, all-inkl und anderen stehen die SFTP-Zugangsdaten im Kundenbereich des Anbieters.
<b>Nicht unterstützt</b> sind die Anmeldung per Schlüsseldatei und Server, die nur ältere SSH-Verfahren (RSA-Host-Schlüssel) anbieten. Die
App bietet Schlüsselaustausch mit curve25519/ECDH, Host-Schlüssel ed25519/ECDSA und Verschlüsselung AES-GCM an.</p>

<h4>Server-Identität und Fingerabdruck</h4>
<p>Damit niemand der App einen falschen Server unterschiebt, merkt sie sich den Fingerabdruck (SHA256) des Servers. Der Ablauf:</p>
<ol class="steps">
  <li>Beim ersten {ui("Verbindung testen")} liest die App den Fingerabdruck, ohne Zugangsdaten zu senden. Der Abschnitt
      {ui("Server-Identität bestätigen")} zeigt ihn an.</li>
  <li>Vergleichen Sie ihn mit den Angaben Ihres Anbieters (Kundenbereich oder Support) und tippen Sie auf {ui("Vertrauen und testen")}.
      {ui("Abbrechen")} verwirft ihn.</li>
  <li>Danach zeigt der Abschnitt {ui("Server-Identität")} den gespeicherten {ui("Fingerabdruck")}. Bis zur Bestätigung
      ({ui("Noch nicht bestätigt")}) sendet die App nichts an diesen Server, auch nicht im Hintergrund; Dokumente warten in der Warteschlange.</li>
  <li>Ändert sich der Fingerabdruck später, stoppt der Versand an diesen Server. Mit {ui("Fingerabdruck zurücksetzen")} und einer neuen
      Bestätigung geht es weiter. Setzen Sie ihn nur zurück, wenn Ihr Anbieter den Server tatsächlich gewechselt hat.</li>
</ol>
<p>Der Fingerabdruck ist kein Geheimnis und wandert mit der Konfiguration auf andere iPads. Die Fehler „Anmeldung abgelehnt“, „Host-Schlüssel
nicht bestätigt“ und „Host-Schlüssel geändert“ gelten als dauerhaft, Zeitüberschreitungen und Verbindungsabbrüche als vorübergehend. Zeitlimits:
Verbindungsaufbau 15 Sekunden, Anfragen 30 Sekunden Leerlauf.</p>

<h2 id="email">E-Mail (SMTP)</h2>
<table>
  <tr><th>Feld</th><th>Standard / Hinweis</th></tr>
  <tr><td>{ui("Host")}, {ui("Port")}</td><td>Server Ihres Mail-Anbieters, Port 587. Die App passt den Port <b>nicht</b> automatisch an die Verschlüsselung an.</td></tr>
  <tr><td>{ui("Verschlüsselung")}</td><td>{ui("STARTTLS")} (Standard), {ui("TLS/SSL")} oder {ui("Unverschlüsselt")}. Bei „Unverschlüsselt“ warnt die App.</td></tr>
  <tr><td>{ui("Benutzername")}, {ui("Passwort")}</td><td>Anmeldung beim Mail-Server. Ohne Benutzername ist kein Passwort nötig.</td></tr>
  <tr><td>{ui("Absenderadresse")}</td><td>Ist das Feld leer, nimmt die App den Benutzernamen als Absender.</td></tr>
  <tr><td>{ui("Absendername (optional)")}</td><td>Anzeigename des Absenders</td></tr>
  <tr><td>{ui("Standard-Empfänger (optional, Komma oder Semikolon)")}</td><td>Auch Leerraum trennt Adressen. Ungültige Adressen markiert die App rot ({ui("Ungültige Adresse(n)")}), die Zustellung bräche dauerhaft ab.</td></tr>
  <tr><td>{ui("Standard-Betreff")}</td><td><code>Neues Formular: {{formName}}</code></td></tr>
  <tr><td>{ui("Standard-Text")}</td><td><code>Im Anhang finden Sie das ausgefüllte Formular „{{formName}}“ vom {{yyyy-MM-dd}}.</code></td></tr>
  <tr><td>{ui("Nach zusätzlichem Empfänger fragen")}</td><td>Aus. Siehe unten.</td></tr>
</table>
<p>Nachrichten sind reiner Text, kein HTML. Das PDF hängt als Anhang an. Bei großen Anhängen verlängert die App das Zeitlimit. SMTP-Fehler gelten als vorübergehend (neuer Versuch), eine ungültige Empfängeradresse als
dauerhaft.</p>

<h3 id="mailziel">Empfänger, Betreff und Text pro Ziel</h3>
<p>Die Werte der Verbindung sind Standardwerte. Im Zustelldialog eines Workflows (Abschnitt {ui("E-Mail")}) können Sie für jedes Ziel einen
eigenen {ui("Empfänger")}, {ui("Betreff")} und {ui("Text")} eintragen. Leere Felder nehmen den Standard der Verbindung; er steht grau als Vorschlag
im Feld („Standard: …“ bzw. „Pflicht: a@firma.de, b@firma.de“, wenn die Verbindung keinen Standard-Empfänger hat). So können mehrere Ziele
dieselbe Mail-Verbindung mit verschiedenen Empfängern nutzen. In Ziellisten steht dann „E-Mail an …“ mit der Adresse.</p>
<ul>
  <li><b>Empfänger sind immer feste Adressen.</b> Platzhalter wie <code>{{var:E-Mail}}</code> sind im Feld {ui("Empfänger")} nicht möglich; die App
      weist sie mit einer roten Meldung zurück. Mehrere Adressen trennen Sie mit Komma, Semikolon oder Leerraum.</li>
  <li><b>Betreff und Text</b> dürfen Platzhalter enthalten (siehe <a href="#platzhalter">Platzhalter</a>). Variablenwerte bleiben darin
      unverändert, auch Sonderzeichen wie „&amp;“ oder „:“. Der Betreff ist eine einzige Zeile mit höchstens 200 Zeichen; Zeilenumbrüche
      werden zu Leerzeichen. Am Ziel sind Vorlagen bis 500 Zeichen (Betreff) bzw. 10&nbsp;000 Zeichen (Text) möglich.</li>
  <li>Ohne Empfänger am Ziel <b>und</b> ohne Standard-Empfänger in der Verbindung bleibt der Workflow deaktiviert. Löschen Sie den
      Standard-Empfänger einer Verbindung, setzt die App betroffene aktive Workflows auf inaktiv und meldet das ({ui("Workflows deaktiviert")}).
      Wählen Sie ein Mail-Ersatzziel, braucht auch dessen Verbindung einen Standard-Empfänger.</li>
  <li>Wechseln Sie das Ziel auf eine Verbindung, die kein E-Mail-Typ ist, löscht die App die E-Mail-Angaben des Ziels.</li>
  <li>Die Ziel-Felder gelten erst ab dieser App-Version. Bringen Sie vor dem Verteilen alle iPads auf die aktuelle Version. Eine ältere App
      lehnt eine Konfiguration von einer neueren Version mit dem Hinweis ab, die App zu aktualisieren.</li>
</ul>
<p><b>Nach zusätzlichem Empfänger fragen:</b> Ist der Schalter an (SMTP und Microsoft 365), kann die Person im Kiosk beim Absenden optional
eine weitere Adresse eintragen. Sie erhält das Dokument als <b>Blindkopie (BCC)</b>; die anderen Empfänger sehen die Adresse nicht. Im Ablauf
gibt es am Baustein {ui("Senden")} außerdem das Feld {ui("Zusätzliche Empfänger als Blindkopie (BCC) — optional")} mit Platzhaltern, z.&nbsp;B.
<code>{{var:E-Mail}}</code>.</p>
<p><b>Senden ohne Dokument:</b> Hat ein Ablauf an einem {ui("Senden")}-Baustein kein Dokument, gehen an E-Mail-Ziele nur Betreff und
Text (aus Ziel oder Verbindung, mit <code>{{var:…}}</code>), an Webhooks die erfassten Werte (siehe Webhook).</p>

<h2 id="platzhalter">Dateinamen, Ordner und Platzhalter</h2>
<p>In {ui("Unterordner")}, {ui("Dateiname")} (bei Mail-Zielen {ui("Name des Anhangs")}), Betreff und Text setzen Sie Platzhalter über das
<kbd>+</kbd>-Menü ein. Die Vorschau unter dem Feld zeigt das Ergebnis mit Beispielwerten. Standard-Dateiname:
<code>{{workflowName}}_{{stepName}}_{{yyyy-MM-dd_HHmmss}}.pdf</code>.</p>
{fig("de", "zustellziel", "Zustellziel mit Unterordner, „Ordner durchsuchen“ und Dateiname", "Am Zustellziel legen Sie Unterordner und Dateinamen fest, gern mit Platzhaltern. Darunter zeigt eine Vorschau das Ergebnis. „Ordner durchsuchen“ wählt den Unterordner direkt auf dem Ziel.", kind="crop")}
<table>
  <tr><th>Platzhalter</th><th>wird zu</th></tr>
  <tr><td><code>{{workflowName}}</code></td><td>Name des Workflows</td></tr>
  <tr><td><code>{{formName}}</code></td><td>dasselbe wie <code>{{workflowName}}</code> (Betreff und Text bieten es im Menü an; vorhandene Vorlagen nutzen es)</td></tr>
  <tr><td><code>{{stepName}}</code></td><td>Name des Schritts. Im Ablauf steht es für den Namen des Dokuments.</td></tr>
  <tr><td><code>{{var:Name}}</code></td><td>ein erfasster Wert, z.&nbsp;B. Kennzeichen oder Lieferscheinnummer. Das Menü listet die Variablen des Workflows unter {ui("Variablen")}.</td></tr>
  <tr><td><code>{{field:Name}}</code></td><td>dasselbe wie <code>{{var:Name}}</code> (für ältere Vorlagen)</td></tr>
  <tr><td><code>{{yyyy-MM-dd}}</code>, <code>{{yyyy-MM-dd_HHmmss}}</code>, <code>{{yyyy-MM}}</code>, <code>{{HHmmss}}</code></td><td>Datum und Uhrzeit, zu der das Dokument gesendet wurde. Das Menü bietet diese vier unter {ui("Datum/Uhrzeit")} an.</td></tr>
  <tr><td>jedes andere Datumsmuster, z.&nbsp;B. <code>{{yyyy}}</code>, <code>{{MM}}</code>, <code>{{dd}}</code>, <code>{{HH}}</code></td><td>der entsprechende Teil des Datums</td></tr>
</table>
<p>Die Variablen eines Ablaufs und Formulars, ihre Namen und woher ihre Werte kommen, beschreibt die Seite <a href="variablen.html">Variablen</a>.</p>
<ul>
  <li><b>Jede Angabe in geschweiften Klammern, die kein Platzhalter von oben ist, liest die App als Datumsmuster.</b> Aus <code>{{Kennzeichen}}</code> wird
      dann kein leerer Text, sondern ein Datumsstück aus Buchstaben. Schreiben Sie Variablen immer als <code>{{var:Name}}</code>. Bei
      <code>{{var:…}}</code> mit unbekanntem Namen warnt die App („Unbekannte Variable“); der Platzhalter bleibt leer.</li>
  <li><b>Unerlaubte Zeichen</b> in eingesetzten Werten (Workflow-, Schritt- und Variablenwerte) ersetzt die App durch einen Bindestrich:
      <code>/ \\ : * ? " &lt; &gt; | # % &amp; {{ }}</code> sowie Zeilenumbrüche. Beim Betreff und Text gilt das nicht.</li>
  <li><b>Unterordner:</b> Mit <code>/</code> bilden Sie mehrere Ebenen, z.&nbsp;B. <code>Übergaben/{{yyyy}}</code>. Führende, abschließende und doppelte
      Schrägstriche entfallen, Segmente nur aus Punkten (<code>.</code>, <code>..</code>) werden zu <code>-</code>. Ein Feldwert kann den Zielordner
      so nicht aus der Basis herausschieben. Mail- und Webhook-Ziele kennen keinen Unterordner.</li>
  <li><b>Dateiname:</b> Ist er leer, nimmt die App den Workflow-Namen. Fehlt <code>.pdf</code>, ergänzt sie es.</li>
  <li><b>Leere Variable:</b> Ergibt eine <code>{{var:…}}</code> im Unterordner oder Dateinamen einen leeren Wert, hängt die App <code>_HHmmss_</code> und
      6&nbsp;Zeichen der Lauf-Kennung an den Namen an, damit verschiedene Läufe nicht dieselbe Datei erzeugen.</li>
  <li><b>Gleicher Name, gleiche Datei:</b> Ohne Datum oder Variable im Namen ersetzt jedes neue Dokument das vorige im Ziel. Die App zeigt dazu
      eine orange Warnung (nur bei Ordner- und Server-Zielen).</li>
</ul>
<p>Beispiel: Unterordner <code>Übergaben/{{yyyy}}</code>, Dateiname <code>{{var:Kennzeichen}}_{{yyyy-MM-dd}}.pdf</code> ergibt
<code>Übergaben/2026/B-AB-123_2026-12-10.pdf</code>.</p>

<h3 id="konflikt">Bei vorhandener Datei</h3>
<p>Was geschieht, wenn eine Datei gleichen Namens im Ziel schon liegt, hängt vom Ziel ab:</p>
<ul>
  <li><b>Im Ablauf</b> (Baustein {ui("Senden")}): Auswahl {ui("Bei vorhandener Datei")}. {ui("Überschreiben")} (Standard): Sendet der Ablauf dasselbe
      Dokument im selben Lauf später erneut an diese Verbindung, ersetzt er die Datei vom ersten Senden, auch wenn die Vorlage eine Uhrzeit enthält.
      {ui("Neue Datei anlegen")}: Jedes Senden erzeugt eine eigene Datei. Dafür muss der Name ein Zeit-Token oder eine Variable enthalten,
      sonst zeigt die App eine orange Warnung.</li>
  <li><b>Im mehrphasigen Workflow</b> (Abschnitt {ui("Mehrphasig")}, sichtbar bei aktivierter Mehrphasigkeit oder Entwürfen): {ui("Upload-Phase")}
      ({ui("Beide")}, {ui("Zwischenstand")}, {ui("Abschluss")}) und {ui("Bei erneutem Upload")}: {ui("Original überschreiben")} (Standard) oder
      {ui("Versionen behalten")}. Die erste Einstellung friert den Namen beim ersten Upload ein, der Abschluss ersetzt dieselbe Datei. Die zweite löst pro Phase
      einen neuen Namen auf und braucht ebenfalls ein Zeit-Token oder eine Variable.</li>
  <li><b>Technisch:</b> SharePoint ersetzt die Datei und behält frühere Fassungen im SharePoint-Versionsverlauf. FTP, SFTP, SMB und der lokale
      Ordner überschreiben ohne Verlauf.</li>
</ul>

<h2 id="webhook">Webhook</h2>
<p>Schickt das fertige PDF zusammen mit den erfassten Werten per HTTP <b>POST</b> an eine Adresse, z.&nbsp;B. Power Automate, n8n oder
Ihre eigene Schnittstelle.</p>
<table>
  <tr><th>Feld</th><th>Standard / Hinweis</th></tr>
  <tr><td>{ui("URL")}</td><td>Adresse des Empfängers. Eine Adresse ohne <code>http</code> oder <code>https</code> lehnt die App als ungültig ab. Bei <code>http://</code> warnt sie; ins Internet nur über https. Nur im lokalen Netz ist <code>http://</code> vertretbar.</td></tr>
  <tr><td>{ui("Format")}</td><td>{ui("Multipart (Datei + JSON)")} (Standard) oder JSON (PDF base64)</td></tr>
  <tr><td>{ui("Methode")}</td><td>{ui("Keine")} (Standard), Bearer-Token (Header <code>Authorization: Bearer …</code>) oder Basic Auth (Benutzername und Passwort)</td></tr>
</table>

<h3>Inhalt bei einem Dokument</h3>
<pre>{{
  "formName": "Fahrzeugübergabe",
  "fileName": "Fahrzeugübergabe_2026-12-10_142305.pdf",
  "remotePath": "Übergaben/2026",
  "submittedAt": "2026-12-10T14:23:05Z",
  "fields": {{ "Kennzeichen": "B-AB-123", "Kilometerstand": "48210" }}
}}</pre>
<ul>
  <li><code>formName</code> ist der Name des Workflows, <code>remotePath</code> der aufgelöste Unterordner, <code>submittedAt</code> der Zeitpunkt der Zustellung (ISO&nbsp;8601),
      <code>fields</code> enthält alle erfassten Variablen (Name → Wert).</li>
  <li><b>Multipart (Datei + JSON):</b> Zwei Teile. <code>metadata</code> mit obigem JSON (<code>application/json</code>) und <code>file</code> mit dem PDF unter dem
      Dateinamen.</li>
  <li><b>JSON (PDF base64):</b> Ein JSON-Objekt (<code>Content-Type: application/json</code>) mit denselben Feldern und zusätzlich
      <code>pdfBase64</code> (das PDF, Base64-codiert).</li>
</ul>

<h3>Inhalt ohne Dokument</h3>
<p>Ein Ablauf ohne Dokument am {ui("Senden")}-Baustein schickt ein JSON-Ereignis:</p>
<pre>{{ "event": "flow.send", "workflow": "…", "runID": "…", "timestamp": "2026-12-10T14:23:05Z", "values": {{ "Name": "Wert" }} }}</pre>

<h3>Anwesenheit</h3>
<p>Für Anwesenheitslisten kann die App jede Buchung per Webhook melden (Schalter {ui("An REST-Backend übertragen")}, Auswahl
{ui("Webhook-Verbindung")}, Pro). Es ist ein JSON-Ereignis ohne PDF; es wird auch nachgeholt, wenn das Netz fehlte:</p>
<pre>{{
  "event": "checkin",            // oder "checkout"
  "bookingId": "…",              // eindeutig je Buchung, zum Zuordnen im Backend
  "list": "Besucherliste",
  "firstName": "Erika", "lastName": "Muster",
  "arrivedAt": "…", "departedAt": "…",   // departedAt nur beim Check-out
  "autoClosed": false,
  "fields": {{ "Firma": "Beispiel GmbH" }},
  "signaturePngBase64": "…"      // nur Check-out, nur mit {ui("Unterschrift mitschicken")} und vorhandener Unterschrift
}}</pre>
<p>Bei automatisch abgeschlossenen Buchungen gibt es keine Unterschrift. Mehr dazu unter <a href="anwesenheit.html">Anwesenheit</a>.</p>

<h3>Antworten des Empfängers</h3>
<table>
  <tr><th>Antwort</th><th>Bedeutung für die App</th></tr>
  <tr><td>2xx</td><td>zugestellt</td></tr>
  <tr><td>429, 500 bis 599</td><td>vorübergehend: neuer Versuch später</td></tr>
  <tr><td>alle übrigen Codes</td><td>dauerhaft: Fehler mit den ersten 200 Zeichen der Antwort, keine Wiederholung</td></tr>
  <tr><td>Netzfehler</td><td>immer neuer Versuch</td></tr>
</table>
<p>Der Empfänger sollte also zügig mit 2xx antworten und doppelte Zustellungen vertragen (<code>bookingId</code> bzw. <code>runID</code> helfen beim Erkennen).
Ein Ersatzziel gibt es für Webhook-Ereignisse nicht.</p>

<h2 id="ersatzziel">Ersatzziel</h2>
<p>In jedem Ziel eines Workflows können Sie ein {ui("Ersatzziel")} wählen (Standard: {ui("Keines")}). Es darf nicht dieselbe Verbindung
sein. Schlägt die Zustellung dauerhaft oder beim dritten erfolglosen Versuch fehl, geht dieselbe Datei an das Ersatzziel, z.&nbsp;B. per
E-Mail, wenn das NAS nicht erreichbar ist. In der Warteschlange steht dann „… nicht erreichbar, weiter an Ersatzziel“.</p>
<ul>
  <li>Eigene E-Mail-Angaben des Ziels (Empfänger, Betreff, Text) gelten nur, wenn Ziel und Ersatzziel beide E-Mail sind. Wechselt der Typ
      (z.&nbsp;B. NAS zu E-Mail), gelten die Standardwerte der Ersatz-Verbindung.</li>
  <li>Nur Datei-Zustellungen haben ein Ersatzziel. Nicht für Listeneinträge und Webhook-Ereignisse.</li>
  <li>Auch das Ersatzziel wird bei vorübergehenden Fehlern wiederholt; für das Ersatzziel gibt es keinen weiteren Ersatz.</li>
</ul>

<h2 id="warteschlange">Warteschlange: wenn das Netz weg ist</h2>
<p>Jedes Dokument wird zuerst auf dem iPad gespeichert und dann zugestellt. Die Besucher im Kiosk warten nicht auf den Server.</p>
<h3>Wiederholungen</h3>
<ul>
  <li><b>Vorübergehende Fehler</b> (Server oder Netz nicht erreichbar, Zeitüberschreitung, Webhook 429/5xx, FTP 4xx): Die App versucht es erneut,
      zuerst nach 30 Sekunden, dann mit jeweils doppeltem Abstand, ab dem achten Versuch höchstens einmal pro Stunde (plus bis zu 10 Sekunden
      Zufall). Kehrt das Netz zurück oder tippen Sie auf {ui("Jetzt übertragen")}, entfällt die Wartezeit.</li>
  <li><b>Dauerhafte Fehler</b> (abgelehnte SFTP-Anmeldung, FTP-Antwort 5xx, Anhang über 3&nbsp;MB bei Microsoft 365, nicht bestätigter SFTP-Fingerabdruck,
      ungültige URL oder Adresse, Webhook-Antwort außerhalb von 2xx, 429 und 5xx, fehlendes Passwort): Der Status wird {ui("Fehlgeschlagen")}. Die App wiederholt nicht von selbst. Beheben Sie die Ursache und
      tippen Sie auf {ui("Jetzt erneut versuchen")}.</li>
  <li>Vorübergehende Fehler führen nie dazu, dass ein Dokument verworfen wird. Bei dauerhaften Fehlern bleibt das Dokument erhalten, wird aber
      nicht zugestellt, bis Sie eingreifen.</li>
</ul>

<h3>Die Ansicht</h3>
<p>Unter {ui("Warteschlange")} im Admin-Bereich sehen Sie alle Dokumente, das neueste oben, mit Workflow, Zeitpunkt, dem Status und je Ziel dem
letzten Fehler. Der Status eines Dokuments:</p>
<table>
  <tr><th>Status</th><th>Bedeutung</th></tr>
  <tr><td>{ui("Wartend")}</td><td>noch nicht zugestellt oder wartet auf den nächsten Versuch</td></tr>
  <tr><td>{ui("Wird übertragen")}</td><td>läuft gerade; Löschen und erneutes Versuchen sind solange gesperrt</td></tr>
  <tr><td>{ui("Teilweise zugestellt")}</td><td>ein Ziel ist angekommen, ein anderes noch nicht</td></tr>
  <tr><td>{ui("Zugestellt")}</td><td>an allen Zielen angekommen (grün)</td></tr>
  <tr><td>{ui("Fehlgeschlagen")}</td><td>dauerhafter Fehler, kein automatischer neuer Versuch</td></tr>
</table>
<p>Der Filter {ui("Anzeige")} schaltet zwischen {ui("Alle")} und {ui("Probleme")} (fehlgeschlagen, teilweise zugestellt oder mit fehlerhaftem Ziel) um.</p>
<ul>
  <li>{ui("Jetzt übertragen")} (oben rechts): versucht alle wartenden Dokumente sofort, ohne Wartezeit.</li>
  <li>{ui("Alle fehlgeschlagenen erneut versuchen")}: erscheint, sobald fehlgeschlagene Dokumente da sind, z.&nbsp;B. nach einem korrigierten Passwort.</li>
  <li>{ui("Jetzt erneut versuchen")}: dasselbe für ein einzelnes Dokument.</li>
  <li>{ui("Dokument teilen")}: gibt das PDF von Hand weiter, z.&nbsp;B. bei einem zu großen Anhang oder einer gelöschten Verbindung.</li>
  <li>{ui("Löschen")}: verwirft das Dokument nach Rückfrage ({ui("Diesen Job endgültig löschen?")}), es wird <b>nicht</b> zugestellt. So leeren Sie die Warteschlange von Hand.</li>
  <li>Bei Zugestellten: {ui("Beleg öffnen / teilen")} zeigt das archivierte PDF.</li>
  <li>Bei einer verweigerten Berechtigung „Lokales Netzwerk“: {ui("Einstellungen öffnen")}.</li>
</ul>
{fig("de", "warteschlange", "Warteschlange mit einem wartenden Dokument", "Die Warteschlange: Das NAS war nicht erreichbar, die App versucht es selbst erneut.")}
<h3>Was die Person im Kiosk sieht</h3>
<p>Der Kiosk zeigt nur kurz eine Rückmeldung zum Upload, und nur für das Dokument der gerade abgeschlossenen Sitzung (innerhalb von zwei Minuten
nach dem Senden), wenn es zugestellt wurde oder endgültig fehlschlug. Wiederholungen alter Dokumente im Hintergrund melden sich dort nicht;
Probleme sehen nur Sie in der Warteschlange. Bei einem Ziel „Lokaler Ordner“ spricht die Meldung nicht von einem Upload.</p>
<h3>Aufbewahrung</h3>
<p>Zugestellte Dokumente bleiben als Beleg 30 Tage lokal archiviert und werden danach gelöscht. Die Dauer (1 bis 365 Tage, ab dem
Zeitpunkt der Zustellung) stellen Sie unter Einstellungen im Abschnitt {ui("Archiv")} ein.</p>
"""

EN = f"""
<h2>What a connection is</h2>
<p>A connection (connector) is a destination the app sends finished documents to: a SharePoint library, a network share, an FTP or
SFTP server, an email mailbox or a webhook. You create each connection once under {ui("Connections")} and then pick it as a
destination in as many workflows and flows as you like. There the choice is called {ui("Connector")}, the dialog
{ui("Delivery destination")}.</p>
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
<p>Creating a {ui("Microsoft credential")} is also part of Pro.</p>

<h2>Create and manage a connection</h2>
<ol class="steps">
  <li>{ui("Connections")} › <kbd>+</kbd> ({ui("Add")}) and choose the type. The new connection is first called
      “New: type name”, e.g. “New: SMB share”.</li>
  <li>Tap the connection. Under {ui("General")} change the {ui("Name")}. Use descriptive names, because the name is all you have to tell
      connections apart in the destination picker later.</li>
  <li>Fill in the fields of the type (see below) and tap {ui("Test connection")}.</li>
</ol>
<ul>
  <li><b>Saving:</b> The app saves when you leave the dialog and before every test. {ui("Save")} at the top right closes the dialog.</li>
  <li><b>Deleting:</b> Swipe the row to the left or press and hold it. If workflows, sync sources or waiting documents still use the
      connection, the app says {ui("Connection still in use")} and deletes nothing. Deleting also removes the stored credentials. The same
      applies to Microsoft credentials ({ui("Login still in use")} as long as a connector uses one).</li>
  <li><b>Missing passwords:</b> If a connection has no password on this iPad, e.g. after a restore from a backup or after an import, the list shows an
      orange line: {ui("Password missing — please re-enter")}. For Microsoft credentials it reads {ui("Secret missing — please re-enter")}, and on the
      SharePoint or Microsoft 365 connector it points to the credential. While the password is missing, delivery fails permanently. Enter it again in the
      connection and tap {ui("Retry all failed")} in the queue. No password is needed for FTP with user <code>anonymous</code> or <code>ftp</code>,
      SMB with user <code>guest</code>, SMTP without a username and a webhook without authentication.</li>
</ul>

<h2 id="test">Test the connection</h2>
<p>{ui("Test connection")} saves the connection and tries it right away. The result appears in the {ui("Test result")} dialog:
{ui("Connection successful. ✓")} or “Error:” with the server's message. What the test checks:</p>
{fig("en", "verbindung-neu", "Connections with the add menu open", "Use “+” under Connections to choose the type: local folder, Microsoft credential, SharePoint Online, FTP/FTPS, SFTP, SMB share, email (SMTP), email via Microsoft 365 or webhook.", kind="crop")}
<table>
  <tr><th>Type</th><th>The test</th></tr>
  <tr><td>{ui("Local folder")}</td><td>Creates the subfolder.</td></tr>
  <tr><td>SharePoint Online</td><td>Resolves the site and reads the chosen library. Without a {ui("Site URL")} the app says
      “Please enter the site URL first.” For access errors it shows “Access denied” (see SharePoint).</td></tr>
  <tr><td>{ui("SMB share")}</td><td>Connects to the share, reads its root and creates a given base path.</td></tr>
  <tr><td>FTP / FTPS</td><td>Signs in and creates a given base directory.</td></tr>
  <tr><td>SFTP (SSH)</td><td>The first time, the fingerprint confirmation comes first, then the sign-in (see SFTP).</td></tr>
  <tr><td>Email (SMTP and Microsoft 365)</td><td>Sends a <b>real test message</b> to the {ui("Default recipient")}. If none is set, it goes to the
      sender address; the app notes this in the test result. Subject: “FormsAutomator: Testnachricht”.</td></tr>
  <tr><td>Webhook (HTTP)</td><td>Sends a POST with <code>{{"test":true,"app":"FormsAutomator","sentAt":"…"}}</code>. Any response other than 2xx counts as an error.</td></tr>
</table>
<p>After a successful test, the app immediately retries sync sources of this connection whose last sync failed.</p>

<h2>For all connections</h2>
<ul>
  <li><b>Passwords:</b> passwords, tokens and secrets are kept only in the iPad's keychain. They are not in the exported configuration
      file and reach other iPads only via the encrypted QR code, the MDM profile or central distribution (see
      <a href="fleet.html">Multiple iPads</a>). The Microsoft credential itself (name, application ID, directory ID, expiry date) is part of the
      configuration; only the client secret is missing.</li>
  <li><b>Ports:</b> 1 to 65535 are allowed. For other values the app shows {ui("Invalid port — allowed values are 1 to 65535.")}.</li>
  <li><b>Local network:</b> for servers with a private address, iOS asks once for the “Local Network” permission. If it was denied,
      turn it back on under iOS Settings › Privacy &amp; Security › Local Network › FormsAutomator. Until then the documents stay in the queue and
      the app keeps trying. The row has the button {ui("Open Settings")}.</li>
  <li><b>Delivered documents</b> stay on the iPad as a receipt (see <a href="#queue">Queue</a>).</li>
</ul>

<h2 id="local">Local folder</h2>
<p>One field: {ui("Subfolder in Documents")}, default <code>Delivered</code>. If left empty, the app also uses <code>Delivered</code>. The documents appear
in the Files app under “On My iPad › FormsAutomator” in the given subfolder. This type needs no credentials, works in the Free tier and is good
for testing. It exists only on this iPad, so it cannot serve as the source for central distribution of the configuration (that works via
SharePoint, FTP, SFTP or SMB).</p>

<h2 id="sharepoint">SharePoint Online</h2>
<p>The app signs in as an application, not with a user account. So there is no sign-in on the iPad, no multi-factor prompt and no
trouble with Conditional Access policies. In return, each company needs its own app registration in its Microsoft 365 tenant.</p>
{fig("en", "verbindung-anmeldung", "Microsoft credential with application ID, directory ID and client secret", "The Microsoft credential holds the app registration from Entra ID: application ID, directory ID and client secret. All values shown are examples.", kind="crop")}
{fig("en", "verbindung-sharepoint", "SharePoint connector with credential, site URL and library", "The SharePoint connector uses a Microsoft credential and points to a site and a document library. Use “Test connection” to check the settings.", kind="crop")}

<h3>1. Create an app registration in Microsoft Entra</h3>
<ol class="steps">
  <li>In the Entra admin center (entra.microsoft.com): {ext("App registrations")} › {ext("New registration")}, account type
      “Accounts in this organizational directory only”.</li>
  <li>From the overview page, note the {ext("Application (client) ID")} and the {ext("Directory (tenant) ID")}.</li>
  <li>{ext("Certificates &amp; secrets")} › {ext("New client secret")}. Copy the <b>Value</b> right away (it is shown only once) and
      note the expiry date.</li>
  <li>{ext("API permissions")} › {ext("Add a permission")} › Microsoft Graph › {ext("Application permissions")}
      (not “Delegated”):
      <ul>
        <li>recommended <code>Sites.Selected</code>: the app only sees sites you explicitly grant;</li>
        <li>or for a quick start <code>Sites.ReadWrite.All</code>: access to all sites. The risk is higher if the secret is lost.</li>
      </ul>
      Then {ext("Grant admin consent")}.</li>
  <li>Only with <code>Sites.Selected</code>: grant the app access to each target site, e.g. with PnP PowerShell (requires an
      account with <code>Sites.FullControl.All</code>):
      <pre>Grant-PnPAzureADAppSitePermission -AppId &lt;Client-ID&gt; -DisplayName FormsAutomator -Site &lt;Site-URL&gt; -Permissions Write</pre></li>
</ol>

<h3>2. Microsoft credential in the app</h3>
<ol class="steps">
  <li>{ui("Connections")} › <kbd>+</kbd> › {ui("Microsoft credential")}. The new credential is called {ui("New credential")}; change the
      {ui("Name")}.</li>
  <li>Enter {ui("Application (client) ID")}, {ui("Directory (tenant) ID")} and {ui("Client secret (value)")}. The app removes spaces and line
      breaks at the edges of the secret when saving.</li>
  <li>{ui("Fetch expiry date from Entra")} reads the secret's expiry date. An app can usually read its own registration object. If the app reports
      “Access denied”, add the application permission <code>Application.Read.All</code> in Entra or enter the date by hand: switch
      {ui("Set expiry date (warning)")}, field {ui("Expires on")}.</li>
  <li>If you replace the secret later, the app discards the old expiry date when saving and tries to fetch the new one itself. Otherwise enter it.</li>
</ol>
<p>One credential serves any number of sites, libraries and lists; the {ui("Used by")} field shows how many connectors use it. The steps from
part 1 are also in the app under {ui("Setup guide")}.</p>
<p><b>Secret expiry:</b> 30 days before the expiry date the app shows warnings: on the credential (warning symbol in the list), in the SharePoint and
Microsoft 365 connections, and as a notice for visitors at the kiosk (“Please contact the administrator …”). After expiry, transfers fail until you
create a new secret in Entra and enter it in the credential. With several iPads, distribute the renewed secret with
{ui("Distribute renewed secret to the fleet")} (see <a href="fleet.html">Multiple iPads</a>).</p>

<h3>3. Create the SharePoint connection</h3>
<ol class="steps">
  <li><kbd>+</kbd> › SharePoint Online, then under {ui("Sign-in")} choose the Microsoft credential you just created. If there is none yet, the app
      says so. If there are some, the app pre-selects the first one.</li>
  <li>Enter the {ui("Site URL")}, e.g. <code>https://example.sharepoint.com/sites/Forms</code>. If you paste a library address
      copied from the browser, the app shortens it to the site.</li>
  <li>{ui("Choose library …")} loads the site's document libraries; pick the destination. Later the button reads {ui("Change library …")}.</li>
  <li>{ui("Test connection")}. If the app reports “access denied”, with <code>Sites.Selected</code> the grant from step 1.5 is usually missing.</li>
</ol>
<p><b>Subfolder:</b> The connection only sets the site and the library. Which folder of the library a document goes to is set per
destination in the workflow under {ui("Subfolder")}, e.g. <code>Goods-in/2026</code>; separate levels with <code>/</code>. The path starts
at the top level of the library (see <a href="forms.html#inputs-at-start-and-file-names">Forms</a>).</p>
<p>If you later change the site URL to another site, the app discards the chosen library; choose it again. If you type the old URL again, the app
restores the library. List exports that still store the old site are not changed by the app: choose {ui("Load lists")} there and pick the list
again.</p>
<p>If an uploaded file has the same name as an existing one, SharePoint replaces it and keeps the earlier version in the version history. The app
uploads files over 4&nbsp;MB in 5&nbsp;MB blocks.</p>
<p>Besides files, a workflow can also write its values to a SharePoint list ({ui("List export")} section in the workflow). For
attendance see <a href="attendance.html#sharepoint-list">Attendance</a>.</p>

<h2 id="graphmail">Email via Microsoft 365</h2>
<p>Uses the same Microsoft credential, but without a mailbox password on the device and without SMTP. In addition, the app registration needs the
application permission <code>Mail.Send</code> with admin consent (step 4 of part 1, choose <code>Mail.Send</code> there), and a real, licensed mailbox
as {ui("Sender mailbox")}. There is no signed-in user; the app always sends from this mailbox. Without further restriction it may send from any
mailbox. We recommend restricting it to one mailbox with an Exchange Online policy:</p>
<pre>New-ApplicationAccessPolicy -AppId &lt;Client-ID&gt; -PolicyScopeGroupId &lt;sender mailbox&gt; -AccessRight RestrictAccess</pre>
<p>The fields: {ui("Sign-in")}, {ui("Sender mailbox")}, {ui("Default recipient (optional, comma or semicolon)")}, {ui("Default subject")},
{ui("Default text")} and the switch {ui("Ask for an additional recipient")} (as with SMTP, see below). The same short guide is in the app under
{ui("Set up in Microsoft 365 (guide)")}.</p>
<div class="box warn"><b>At most 3 MB per attachment.</b> The app does not send larger documents via Microsoft 365; they are rejected permanently and
not retried. Use SMTP, SharePoint or a network share for those, or share the PDF from the queue by hand. The responses 401, 403 and 404 from Microsoft
also count as permanent errors, 429 and 5xx as temporary.</div>

<h2 id="smb">Network share (SMB)</h2>
<p>For a share on a Windows server or NAS (SMB 2/3).</p>
<table>
  <tr><th>Field</th><th>Default / note</th></tr>
  <tr><td>{ui("Host")}</td><td>name or address of the server</td></tr>
  <tr><td>{ui("Port")}</td><td>445</td></tr>
  <tr><td>{ui("Share name")}</td><td>name of the share</td></tr>
  <tr><td>{ui("Base path within the share (optional)")}</td><td>folder inside the share that receives all documents of this connection</td></tr>
  <tr><td>{ui("Domain (optional)")}, {ui("Username")}, {ui("Password")}</td><td>sign-in. For guest access use user <code>guest</code>.</td></tr>
</table>
<p>The app creates missing folders. A file with the same name is overwritten (the app deletes it and writes it again). There is no version history.</p>

<h2 id="ftp">FTP, FTPS and SFTP</h2>
<h3>FTP / FTPS</h3>
<table>
  <tr><th>Field</th><th>Default / note</th></tr>
  <tr><td>{ui("Host")}, {ui("Port")}</td><td>Port 21. When you switch the encryption to implicit, the app sets 990, and back to 21, but only while the port
      still equals the default of the previous setting. It leaves a custom port (e.g. 2121) alone.</td></tr>
  <tr><td>{ui("Encryption")}</td><td>{ui("Explicit FTPS (AUTH TLS)")} (default), {ui("Implicit FTPS (port 990)")} or
      {ui("Unencrypted (FTP)")}. With “Unencrypted” the app warns: username, password and PDFs travel in clear text.</td></tr>
  <tr><td>{ui("Base directory (optional)")}</td><td>start folder for all documents; the app creates it if missing.</td></tr>
  <tr><td>{ui("Username")}, {ui("Password")}</td><td>sign-in. Anonymous with <code>anonymous</code> or <code>ftp</code> without a password.</td></tr>
</table>
<p>The app works in passive mode only. It treats server replies in the 4xx range as temporary (retry), 5xx as permanent. The control connection has
20 seconds, listing and download 60, an upload 300 seconds. With FTPS there is no fingerprint check as with SFTP; the app uses the system's TLS encryption for it.</p>

<h3 id="sftp">SFTP (SSH)</h3>
<p>Many hosting providers offer only SFTP. Then create a connection of type {ui("SFTP (SSH)")}, not FTP. SFTP is not the same as FTPS.</p>
<table>
  <tr><th>Field</th><th>Default / note</th></tr>
  <tr><td>{ui("Host")}, {ui("Port")}</td><td>Port 22; Hetzner Storage Box uses 23. If you change host or port, the app discards the stored fingerprint.</td></tr>
  <tr><td>{ui("Base directory (optional)")}</td><td>relative to the sign-in's start folder, without a leading slash. Empty = the user's start folder.</td></tr>
  <tr><td>{ui("Username")}, {ui("Password")}</td><td>password sign-in only.</td></tr>
</table>
<p>Provider notes from the app: with IONOS the directory is sealed off, so give paths relative and without a leading slash. With Strato, all-inkl and
others, the SFTP credentials are in the provider's customer area. <b>Not supported</b> are sign-in with a key file and servers that only offer older
SSH methods (RSA host key). The app offers key exchange with curve25519/ECDH, host keys ed25519/ECDSA and AES-GCM encryption.</p>

<h4>Server identity and fingerprint</h4>
<p>So that nobody can slip a wrong server to the app, it remembers the server's fingerprint (SHA256). The process:</p>
<ol class="steps">
  <li>On the first {ui("Test connection")} the app reads the fingerprint without sending credentials. The section {ui("Confirm server identity")}
      shows it.</li>
  <li>Compare it with your provider's details (customer area or support) and tap {ui("Trust and test")}. {ui("Cancel")} discards it.</li>
  <li>Afterwards the section {ui("Server identity")} shows the stored {ui("Fingerprint")}. Until you confirm ({ui("Not yet confirmed")}) the app
      sends nothing to this server, not even in the background; documents wait in the queue.</li>
  <li>If the fingerprint changes later, sending to this server stops. With {ui("Reset fingerprint")} and a new confirmation it continues. Reset it only if your
      provider has actually changed the server.</li>
</ol>
<p>The fingerprint is not a secret and travels with the configuration to other iPads. The errors “sign-in rejected”, “host key not confirmed” and “host key
changed” count as permanent; timeouts and dropped connections as temporary. Time limits: connecting 15 seconds, requests 30 seconds idle.</p>

<h2 id="email">Email (SMTP)</h2>
<table>
  <tr><th>Field</th><th>Default / note</th></tr>
  <tr><td>{ui("Host")}, {ui("Port")}</td><td>your mail provider's server, port 587. The app does <b>not</b> adjust the port to the encryption automatically.</td></tr>
  <tr><td>{ui("Encryption")}</td><td>{ui("STARTTLS")} (default), {ui("TLS/SSL")} or {ui("Unencrypted")}. With “Unencrypted” the app warns.</td></tr>
  <tr><td>{ui("Username")}, {ui("Password")}</td><td>sign-in to the mail server. Without a username no password is needed.</td></tr>
  <tr><td>{ui("Sender address")}</td><td>If empty, the app uses the username as sender.</td></tr>
  <tr><td>{ui("Sender name (optional)")}</td><td>display name of the sender</td></tr>
  <tr><td>{ui("Default recipient (optional, comma or semicolon)")}</td><td>Whitespace also separates addresses. The app marks invalid addresses red ({ui("Invalid address(es)")}); delivery would fail permanently.</td></tr>
  <tr><td>{ui("Default subject")}</td><td><code>New form: {{formName}}</code></td></tr>
  <tr><td>{ui("Default text")}</td><td><code>Please find attached the completed form “{{formName}}” dated {{yyyy-MM-dd}}.</code></td></tr>
  <tr><td>{ui("Ask for an additional recipient")}</td><td>Off. See below.</td></tr>
</table>
<p>Messages are plain text, not HTML. The PDF is attached. For large attachments the app extends the time limit. SMTP errors count as temporary (retry), an invalid recipient address as permanent.</p>

<h3 id="mailtarget">Recipients, subject and text per destination</h3>
<p>The connection's values are defaults. In a workflow's delivery dialog (section {ui("Email")}) you can enter a separate {ui("Recipients")},
{ui("Subject")} and {ui("Text")} for each destination. Empty fields take the connection's default; it appears grey as a suggestion in the field
(“Default: …” or “Required: a@firma.de, b@firma.de” if the connection has no default recipient). So several destinations can use the same mail
connection with different recipients. In destination lists you then see “Email to …” with the address.</p>
<ul>
  <li><b>Recipients are always fixed addresses.</b> Placeholders such as <code>{{var:Email}}</code> are not possible in the {ui("Recipients")} field; the app rejects them
      with a red message. Separate several addresses with a comma, semicolon or whitespace.</li>
  <li><b>Subject and text</b> may contain placeholders (see <a href="#placeholders">Placeholders</a>). Variable values stay unchanged in them,
      including special characters such as “&amp;” or “:”. The subject is a single line of at most 200 characters; line breaks become spaces. On a
      destination, templates of up to 500 characters (subject) or 10,000 characters (text) are possible.</li>
  <li>Without a recipient on the destination <b>and</b> without a default recipient in the connection, the workflow stays deactivated. If you clear a
      connection's default recipient, the app sets affected active workflows to inactive and tells you ({ui("Workflows deactivated")}). If you choose a
      mail fallback destination, its connection needs a default recipient too.</li>
  <li>If you switch the destination to a connection that is not an email type, the app clears the destination's email fields.</li>
  <li>The destination fields exist only from this app version on. Bring all iPads to the current version before distributing. An older app rejects a
      configuration from a newer version with the note to update the app.</li>
</ul>
<p><b>Ask for an additional recipient:</b> With the switch on (SMTP and Microsoft 365), the person at the kiosk can optionally enter one more address when sending.
It receives the document as a <b>blind copy (BCC)</b>; the other recipients do not see the address. In a flow, the {ui("Send")} block also has the field
{ui("Additional recipients as blind copy (BCC) — optional")} with placeholders, e.g. <code>{{var:Email}}</code>.</p>
<p><b>Sending without a document:</b> If a flow has no document at a {ui("Send")} block, email destinations get only subject and text (from the destination or the
connection, with <code>{{var:…}}</code>), and webhooks get the captured values (see Webhook).</p>

<h2 id="placeholders">File names, folders and placeholders</h2>
<p>In {ui("Subfolder")}, {ui("File name")} (for email destinations {ui("Attachment name")}), subject and text you insert placeholders from the
<kbd>+</kbd> menu. The preview below the field shows the result with sample values. Default file name:
<code>{{workflowName}}_{{stepName}}_{{yyyy-MM-dd_HHmmss}}.pdf</code>.</p>
{fig("en", "zustellziel", "Delivery destination with subfolder, “Browse folders” and file name", "On the delivery destination you set the subfolder and file name, optionally with placeholders. A preview below shows the result. “Browse folders” picks the subfolder directly on the destination.", kind="crop")}
<table>
  <tr><th>Placeholder</th><th>becomes</th></tr>
  <tr><td><code>{{workflowName}}</code></td><td>name of the workflow</td></tr>
  <tr><td><code>{{formName}}</code></td><td>the same as <code>{{workflowName}}</code> (subject and text offer it in the menu; existing templates use it)</td></tr>
  <tr><td><code>{{stepName}}</code></td><td>name of the step. In a flow it stands for the name of the document.</td></tr>
  <tr><td><code>{{var:Name}}</code></td><td>a captured value, e.g. license plate or delivery note number. The menu lists the workflow's variables under {ui("Variables")}.</td></tr>
  <tr><td><code>{{field:Name}}</code></td><td>the same as <code>{{var:Name}}</code> (for older templates)</td></tr>
  <tr><td><code>{{yyyy-MM-dd}}</code>, <code>{{yyyy-MM-dd_HHmmss}}</code>, <code>{{yyyy-MM}}</code>, <code>{{HHmmss}}</code></td><td>date and time the document was sent. The menu offers these four under {ui("Date/time")}.</td></tr>
  <tr><td>any other date pattern, e.g. <code>{{yyyy}}</code>, <code>{{MM}}</code>, <code>{{dd}}</code>, <code>{{HH}}</code></td><td>the corresponding part of the date</td></tr>
</table>
<p>The page <a href="variables.html">Variables</a> describes the variables of a flow or form, their names and where their values come from.</p>
<ul>
  <li><b>Anything in curly braces that is not a placeholder from above is read as a date pattern.</b> <code>{{Plate}}</code> does not become empty text but a
      piece of date made of letters. Always write variables as <code>{{var:Name}}</code>. For <code>{{var:…}}</code> with an unknown name the app warns
      (“Unknown variable”); the placeholder stays empty.</li>
  <li><b>Forbidden characters</b> in inserted values (workflow, step and variable values) are replaced by a hyphen:
      <code>/ \\ : * ? " &lt; &gt; | # % &amp; {{ }}</code> and line breaks. This does not apply to the subject and text.</li>
  <li><b>Subfolder:</b> Use <code>/</code> for several levels, e.g. <code>Handovers/{{yyyy}}</code>. Leading, trailing and doubled slashes are dropped, segments
      made only of dots (<code>.</code>, <code>..</code>) become <code>-</code>. A field value cannot push the destination folder out of the base this way.
      Email and webhook destinations have no subfolder.</li>
  <li><b>File name:</b> If empty, the app uses the workflow name. If <code>.pdf</code> is missing, it adds it.</li>
  <li><b>Empty variable:</b> If a <code>{{var:…}}</code> in the subfolder or file name resolves to an empty value, the app appends <code>_HHmmss_</code> and 6 characters of
      the run ID to the name, so different runs do not produce the same file.</li>
  <li><b>Same name, same file:</b> Without a date or variable in the name, each new document replaces the previous one at the destination. The app shows an
      orange warning for this (folder and server destinations only).</li>
</ul>
<p>Example: subfolder <code>Handovers/{{yyyy}}</code>, file name <code>{{var:Plate}}_{{yyyy-MM-dd}}.pdf</code> gives
<code>Handovers/2026/B-AB-123_2026-12-10.pdf</code>.</p>

<h3 id="conflict">If a file already exists</h3>
<p>What happens when a file of the same name already exists at the destination depends on the destination:</p>
<ul>
  <li><b>In a flow</b> ({ui("Send")} block): choice {ui("If a file already exists")}. {ui("Overwrite")} (default): if the flow sends the same document to this
      connection again in the same run, it replaces the file from the first send, even if the template contains a time. {ui("Create new file")}: every send creates its own
      file. The name must then contain a time token or a variable, otherwise the app shows an orange warning.</li>
  <li><b>In a multi-phase workflow</b> (section {ui("Multi-phase")}, visible when multi-phase or drafts are enabled): {ui("Upload phase")}
      ({ui("Both")}, {ui("Interim")}, {ui("Final")}) and {ui("On re-upload")}: {ui("Overwrite original")} (default) or {ui("Keep versions")}. The first
      freezes the name at the first upload, so the final upload replaces the same file. The second resolves a new name per phase and also needs a time token
      or a variable.</li>
  <li><b>Technically:</b> SharePoint replaces the file and keeps earlier versions in the SharePoint version history. FTP, SFTP, SMB and the local folder
      overwrite without history.</li>
</ul>

<h2 id="webhook">Webhook</h2>
<p>Sends the finished PDF together with the captured values via HTTP <b>POST</b> to an address, e.g. Power Automate, n8n or your own API.</p>
<table>
  <tr><th>Field</th><th>Default / note</th></tr>
  <tr><td>{ui("URL")}</td><td>address of the receiver. The app rejects an address without <code>http</code> or <code>https</code> as invalid. With <code>http://</code> it warns; over the internet, https only. <code>http://</code> is only acceptable on a local network.</td></tr>
  <tr><td>{ui("Format")}</td><td>{ui("Multipart (file + JSON)")} (default) or JSON (PDF base64)</td></tr>
  <tr><td>{ui("Method")}</td><td>{ui("None")} (default), bearer token (header <code>Authorization: Bearer …</code>) or basic auth (username and password)</td></tr>
</table>

<h3>Content with a document</h3>
<pre>{{
  "formName": "Vehicle handover",
  "fileName": "Vehicle handover_2026-12-10_142305.pdf",
  "remotePath": "Handovers/2026",
  "submittedAt": "2026-12-10T14:23:05Z",
  "fields": {{ "Plate": "B-AB-123", "Mileage": "48210" }}
}}</pre>
<ul>
  <li><code>formName</code> is the workflow's name, <code>remotePath</code> the resolved subfolder, <code>submittedAt</code> the time of delivery (ISO&nbsp;8601),
      <code>fields</code> holds all captured variables (name → value).</li>
  <li><b>Multipart (file + JSON):</b> Two parts. <code>metadata</code> with the JSON above (<code>application/json</code>) and <code>file</code> with the PDF under its file name.</li>
  <li><b>JSON (PDF base64):</b> One JSON object (<code>Content-Type: application/json</code>) with the same fields plus <code>pdfBase64</code> (the PDF, Base64-encoded).</li>
</ul>

<h3>Content without a document</h3>
<p>A flow without a document at the {ui("Send")} block sends a JSON event:</p>
<pre>{{ "event": "flow.send", "workflow": "…", "runID": "…", "timestamp": "2026-12-10T14:23:05Z", "values": {{ "Name": "Value" }} }}</pre>

<h3>Attendance</h3>
<p>For attendance lists the app can report each booking by webhook (switch {ui("Send to REST backend")}, choice {ui("Webhook connection")}, Pro). It is
a JSON event without a PDF; it is also sent later if the network was down:</p>
<pre>{{
  "event": "checkin",            // or "checkout"
  "bookingId": "…",              // unique per booking, for matching in the backend
  "list": "Visitor list",
  "firstName": "Erika", "lastName": "Muster",
  "arrivedAt": "…", "departedAt": "…",   // departedAt only on check-out
  "autoClosed": false,
  "fields": {{ "Company": "Example Ltd" }},
  "signaturePngBase64": "…"      // check-out only, only with {ui("Include signature")} and an existing signature
}}</pre>
<p>Automatically closed bookings have no signature. More under <a href="attendance.html">Attendance</a>.</p>

<h3>The receiver's responses</h3>
<table>
  <tr><th>Response</th><th>Meaning for the app</th></tr>
  <tr><td>2xx</td><td>delivered</td></tr>
  <tr><td>429, 500 to 599</td><td>temporary: retry later</td></tr>
  <tr><td>all other codes</td><td>permanent: error with the first 200 characters of the response, no retry</td></tr>
  <tr><td>network error</td><td>always retry</td></tr>
</table>
<p>So the receiver should answer 2xx quickly and tolerate duplicate deliveries (<code>bookingId</code> or <code>runID</code> help to spot them). There is no
fallback destination for webhook events.</p>

<h2 id="fallback">Fallback destination</h2>
<p>In each destination of a workflow you can choose a {ui("Fallback destination")} (default: {ui("None")}). It must not be the same connection. If delivery
fails permanently or on the third unsuccessful attempt, the same file goes to the fallback destination, e.g. by email when the NAS is not reachable. The
queue then shows “… unreachable, continuing with fallback destination”.</p>
<ul>
  <li>A destination's own email fields (recipients, subject, text) apply only if destination and fallback are both email. If the type changes (e.g. NAS to email),
      the defaults of the fallback connection apply.</li>
  <li>Only file deliveries have a fallback destination. Not list entries and webhook events.</li>
  <li>The fallback destination is also retried on temporary errors; there is no further fallback after it.</li>
</ul>

<h2 id="queue">Queue: when the network is down</h2>
<p>Every document is first saved on the iPad and then delivered. Visitors at the kiosk do not wait for the server.</p>
<h3>Retries</h3>
<ul>
  <li><b>Temporary errors</b> (server or network unreachable, timeout, webhook 429/5xx, FTP 4xx): The app retries, first after 30 seconds, then with a doubled
      interval each time, from the eighth attempt at most once an hour (plus up to 10 seconds of random delay). When the network returns, or when you tap
      {ui("Transfer now")}, the wait is skipped.</li>
  <li><b>Permanent errors</b> (rejected SFTP sign-in, FTP 5xx reply, attachment over 3&nbsp;MB with Microsoft 365, unconfirmed SFTP fingerprint,
      invalid URL or address, webhook response other than 2xx, 429 and 5xx, missing password): The status becomes {ui("Failed")}. The app does not retry by itself. Fix the cause and tap {ui("Retry now")}.</li>
  <li>Temporary errors never cause a document to be discarded. With permanent errors the document is kept but not delivered until you step in.</li>
</ul>

<h3>The view</h3>
<p>Under {ui("Queue")} in the admin area you see all documents, newest first, with workflow, time, status and, per destination, the last error.
A document's status:</p>
<table>
  <tr><th>Status</th><th>Meaning</th></tr>
  <tr><td>{ui("Waiting")}</td><td>not yet delivered, or waiting for the next attempt</td></tr>
  <tr><td>{ui("Transferring")}</td><td>running right now; deleting and retrying are blocked meanwhile</td></tr>
  <tr><td>{ui("Partially delivered")}</td><td>one destination has arrived, another has not yet</td></tr>
  <tr><td>{ui("Delivered")}</td><td>arrived at all destinations (green)</td></tr>
  <tr><td>{ui("Failed")}</td><td>permanent error, no automatic retry</td></tr>
</table>
<p>The {ui("Show")} filter switches between {ui("All")} and {ui("Problems")} (failed, partially delivered or with a faulty destination).</p>
<ul>
  <li>{ui("Transfer now")} (top right): tries all waiting documents immediately, without waiting.</li>
  <li>{ui("Retry all failed")}: appears as soon as failed documents exist, e.g. after a corrected password.</li>
  <li>{ui("Retry now")}: the same for a single document.</li>
  <li>{ui("Share document")}: pass the PDF on by hand, e.g. for an oversized attachment or a deleted connection.</li>
  <li>{ui("Delete")}: discards the document after confirmation ({ui("Permanently delete this job?")}), it is <b>not</b> delivered. This is how you clear the queue by hand.</li>
  <li>For delivered documents: {ui("Open / share receipt")} shows the archived PDF.</li>
  <li>For a denied “Local Network” permission: {ui("Open Settings")}.</li>
</ul>
{fig("en", "warteschlange", "Queue with a waiting document", "The queue: the NAS was unreachable, the app retries on its own.")}
<h3>What the person at the kiosk sees</h3>
<p>The kiosk shows only a brief upload message, and only for the document of the session that has just ended (within two minutes of sending), when it was
delivered or finally failed. Background retries of older documents do not report there; only you see problems in the queue. For a “Local folder”
destination the message does not talk about an upload.</p>
<h3>Retention</h3>
<p>Delivered documents stay archived locally as a receipt for 30 days and are then deleted. You set the duration (1 to 365 days, counted from the time of
delivery) under Settings in the {ui("Archive")} section.</p>
"""

PAGE = {
    "order": 60,
    "slug": {"de": "verbindungen.html", "en": "connections.html"},
    "de": {"nav": "Verbindungen", "title": "Verbindungen: wohin die Dokumente gehen",
           "desc": "SharePoint mit eigener App-Registrierung, Netzlaufwerk, FTP/SFTP, E-Mail und Webhook einrichten, Dateinamen mit Platzhaltern bauen, Ersatzziel und Warteschlange verstehen.",
           "body": DE},
    "en": {"nav": "Connections", "title": "Connections: where documents go",
           "desc": "Set up SharePoint with your own app registration, network shares, FTP/SFTP, email and webhooks, build file names with placeholders, understand fallback destinations and the queue.",
           "body": EN},
}
