from common import ui


def qa(q, a, qid=""):
    i = f' id="{qid}"' if qid else ""
    return f"<details{i}><summary>{q}</summary>{a}</details>"


DE = f"""
<h2>Allgemein</h2>
{qa("Was kostet FormsAutomator?",
    '<p>In der Startphase sind alle Funktionen kostenlos. Wer die App jetzt lädt, behält sie auch danach dauerhaft kostenlos '
    '(je Apple-ID bzw. Gerät). Mehr unter <a href="lizenz.html">Lizenz</a>.</p>')}
{qa("Welche Geräte brauche ich?",
    "<p>Ein iPad mit iPadOS 17 oder neuer. Zur Verwaltung können Sie zusätzlich einen Mac mit Apple-Chip nutzen "
    '(<a href="flotte.html#mac">Verwaltungsstation</a>). Ein iPhone wird nicht unterstützt.</p>')}
{qa("Brauche ich einen Server oder eine Cloud?",
    "<p>Nein. Zum Ausprobieren legt die App fertige PDFs in einem Ordner auf dem iPad ab. Für den Betrieb schicken Sie sie an Ihre "
    'eigenen Ziele: SharePoint, Netzlaufwerk, FTP/SFTP, E-Mail oder Webhook (siehe <a href="verbindungen.html">Verbindungen</a>).</p>')}
{qa("Wo landen meine Daten? Bekommt der Anbieter etwas zu sehen?",
    "<p>Formulare und Dokumente bleiben auf dem iPad, bis die App sie an die Ziele schickt, die Sie selbst eingerichtet haben. "
    "Einen eigenen Server oder eine Cloud des Anbieters gibt es nicht. Texterkennung und Prüfungen laufen auf dem iPad. Passwörter liegen "
    'nur im Schlüsselbund des iPads. Details in der <a href="../privacy.html">Datenschutzerklärung</a>.</p>')}
{qa("Funktioniert die App ohne Internet?",
    "<p>Ja. Jedes Dokument wird zuerst auf dem iPad gespeichert. Ist das Ziel nicht erreichbar, versucht die App es automatisch "
    'weiter, bis es klappt (siehe <a href="verbindungen.html#warteschlange">Warteschlange</a>).</p>')}
{qa("In welchen Sprachen gibt es die App?",
    "<p>Die Oberfläche gibt es auf Deutsch und Englisch, umschaltbar unter Einstellungen › Sprache. In Abläufen können Sie Texte "
    'zusätzlich in weiteren Sprachen hinterlegen, die Besucher selbst wählen (siehe <a href="ablaeufe.html">Abläufe</a>).</p>')}

<h2>Kiosk und Sicherheit</h2>
{qa("Wie komme ich aus dem Kiosk zurück in die Verwaltung?",
    "<p>Tippen Sie fünfmal schnell hintereinander oben rechts auf den Bildschirm und geben Sie die Admin-PIN ein.</p>")}
{qa("Ich habe die Admin-PIN vergessen. Was nun?",
    "<p>Die PIN lässt sich nicht wiederherstellen. Es hilft nur, die App zu löschen und neu zu installieren. Dabei gehen alle "
    "Formulare, Verbindungen und noch nicht zugestellten Dokumente auf diesem iPad verloren. Auf MDM-verwalteten iPads gibt Ihre IT "
    "die PIN nach der Neuinstallation wieder vor.</p>")}
{qa("Wie verhindere ich, dass Besucher die App verlassen?",
    '<p>Mit dem Geführten Zugriff von iOS oder, auf betreuten iPads, mit dem Einzel-App-Modus per MDM (siehe '
    '<a href="erste-schritte.html#das-ipad-im-kiosk-festhalten">Erste Schritte</a> und '
    '<a href="mdm-intune.html#einzel-app-modus">MDM und Intune</a>).</p>')}

<h2>Verbindungen</h2>
{qa("Warum brauche ich für SharePoint eine eigene App-Registrierung?",
    "<p>Die App meldet sich als Anwendung Ihres eigenen Microsoft-365-Mandanten an. So behalten Sie die Kontrolle: Sie legen fest, "
    "auf welche Websites sie zugreifen darf, und können den Zugang jederzeit sperren. Am iPad meldet sich niemand an; Mehrfaktor-Abfragen "
    'und Richtlinien für bedingten Zugriff stören deshalb nicht. Anleitung unter <a href="verbindungen.html#sharepoint">SharePoint</a>.</p>')}
{qa("Kann FormsAutomator Dokumente an Paperless-ngx liefern?",
    "<p>Ja, über die Wege, die Paperless-ngx selbst anbietet. Empfohlen: eine Verbindung <b>Netzlaufwerk (SMB)</b> oder <b>SFTP</b> "
    "auf den Eingangsordner (Consume-Ordner) von Paperless. Liegt dieser Ordner auf einem eingebundenen NAS, schalten Sie in Paperless "
    "die regelmäßige Abfrage ein (<code>PAPERLESS_CONSUMER_POLLING</code>). Unterordner kann Paperless als Tags übernehmen "
    "(<code>PAPERLESS_CONSUMER_RECURSIVE</code> und <code>PAPERLESS_CONSUMER_SUBDIRS_AS_TAGS</code>).</p>"
    "<p>Alternativ per E-Mail an ein Postfach, das Paperless abruft. Nicht geeignet ist der Webhook: Die Upload-Schnittstelle von "
    "Paperless erwartet ein anderes Format.</p>", "paperless")}
{qa("Kann ich Empfänger aus einem Formularfeld übernehmen?",
    "<p>Noch nicht. Empfänger sind feste Adressen am Ziel oder an der Verbindung. Mit „Nach zusätzlichem Empfänger fragen“ kann die "
    "Person im Kiosk eine weitere Adresse angeben; sie bekommt das Dokument als Blindkopie (BCC).</p>")}

<h2>Mehrere iPads und MDM</h2>
{qa("Kann ich Formulare am PC pflegen?",
    "<p>Ja, auf zwei Wegen: Legen Sie PDFs direkt in den gemeinsamen Verwaltungsordner, dann kommen sie als neue Formulare auf allen "
    'iPads an. Oder Sie nutzen FormsAutomator auf einem Mac als <a href="flotte.html#mac">Verwaltungsstation</a>.</p>')}
{qa("Warum soll ich die Seriennummer per MDM mitgeben?",
    "<p>Sie müssen nicht, die App funktioniert ohne sie genauso. Die Seriennummer (Schlüssel <code>deviceSerial</code>) hilft nur, "
    "einen Eintrag im Geräte-Status einem bestimmten iPad zuzuordnen: Dieselbe Nummer steht auf dem iPad, in Ihrem MDM und in Apple "
    "Business Manager.</p><p>iOS erlaubt Apps nicht, die Seriennummer selbst zu lesen. Ihr MDM setzt sie über eine Variable ein: in "
    "Intune <code>{{{{serialnumber}}}}</code> (klein geschrieben), in Jamf Pro <code>$SERIALNUMBER</code>.</p>", "seriennummer")}
{qa("Werden Passwörter über den gemeinsamen Ordner verteilt?",
    "<p>Nicht im Klartext. Passwörter kommen über den verschlüsselten QR-Code oder das MDM-Profil auf neue iPads. Ändert sich später "
    'ein Passwort, können Sie es verschlüsselt an die Flotte verteilen (siehe <a href="flotte.html#secrets">Passwörter zentral erneuern</a>).</p>')}

<h2>Formulare</h2>
{qa("Kann ich in der App eigene Textfelder auf ein PDF setzen?",
    '<p>Nein. FormsAutomator füllt die Felder aus, die das PDF mitbringt. Werte, die nicht im PDF stehen sollen, fragen Sie über '
    'Eingaben beim Laufstart oder in einem Ablauf ab. Hat Ihr PDF keine Felder, lesen Sie '
    '<a href="pdf-ausfuellbar.html">PDF ausfüllbar machen</a>; auf Wunsch übernehmen wir das für Sie.</p>')}

<h2>Scannen</h2>
{qa("Erkennt die App Handschrift?",
    "<p>Nicht zuverlässig. Die Texterkennung ist für gedruckte Angaben gedacht. Legen Sie Zonen deshalb auf gedruckte Nummern und "
    "Überschriften.</p>")}
{qa("Kann ich einen Scan ohne Kamera testen?",
    '<p>Ja. Im Scan-Schritt unter „Test“ wählen Sie eine PDF- oder Bilddatei aus (siehe <a href="scannen.html#testen">Scannen</a>).</p>')}

<h2>Noch eine Frage?</h2>
<p>Schreiben Sie uns über {ui("Hilfe &amp; Support")} in der App oder an
<a href="mailto:nils@supplymarket.de">nils@supplymarket.de</a>.</p>
"""

EN = f"""
<h2>General</h2>
{qa("What does FormsAutomator cost?",
    "<p>During the launch phase all features are free. Everyone who downloads the app now keeps it free permanently afterwards too "
    '(per Apple ID or device). More under <a href="license.html">License</a>.</p>')}
{qa("Which devices do I need?",
    "<p>An iPad with iPadOS 17 or later. For management you can also use a Mac with Apple silicon "
    '(<a href="fleet.html#mac">management station</a>). iPhone is not supported.</p>')}
{qa("Do I need a server or a cloud?",
    "<p>No. For trying it out, the app saves finished PDFs to a folder on the iPad. In operation you send them to your own destinations: "
    'SharePoint, network share, FTP/SFTP, email or webhook (see <a href="connections.html">Connections</a>).</p>')}
{qa("Where does my data go? Does the vendor see anything?",
    "<p>Forms and documents stay on the iPad until the app sends them to the destinations you set up yourself. There is no vendor server "
    "or cloud. Text recognition and checks run on the iPad. Passwords are kept only in the iPad's keychain. Details in the "
    '<a href="../privacy.html">privacy policy</a>.</p>')}
{qa("Does the app work without internet?",
    "<p>Yes. Every document is first saved on the iPad. If the destination is unreachable, the app keeps retrying automatically until it "
    'succeeds (see <a href="connections.html#queue">Queue</a>).</p>')}
{qa("Which languages does the app support?",
    "<p>The interface is available in German and English, switchable under Settings › Language. In flows you can also add texts in further "
    'languages that visitors choose themselves (see <a href="flows.html">Flows</a>).</p>')}

<h2>Kiosk and security</h2>
{qa("How do I get from the kiosk back to the admin area?",
    "<p>Tap the top right of the screen five times in quick succession and enter the admin PIN.</p>")}
{qa("I forgot the admin PIN. What now?",
    "<p>The PIN cannot be recovered. The only way is to delete and reinstall the app. All forms, connections and undelivered documents on "
    "this iPad are lost in the process. On MDM-managed iPads your IT sets the PIN again after reinstalling.</p>")}
{qa("How do I stop visitors from leaving the app?",
    "<p>With iOS Guided Access or, on supervised iPads, with single app mode via MDM (see "
    '<a href="getting-started.html#keep-the-ipad-in-the-kiosk">Getting started</a> and '
    '<a href="mdm-intune.html#single-app-mode">MDM and Intune</a>).</p>')}

<h2>Connections</h2>
{qa("Why do I need my own app registration for SharePoint?",
    "<p>The app signs in as an application of your own Microsoft 365 tenant. That keeps you in control: you decide which sites it may "
    "access and can revoke access at any time. Nobody signs in on the iPad, so multi-factor prompts and Conditional Access policies don't "
    'get in the way. Instructions under <a href="connections.html#sharepoint">SharePoint</a>.</p>')}
{qa("Can FormsAutomator deliver documents to Paperless-ngx?",
    "<p>Yes, through the channels Paperless-ngx itself offers. Recommended: a <b>network share (SMB)</b> or <b>SFTP</b> connection to the "
    "Paperless consume folder. If that folder is on a mounted NAS, turn on polling in Paperless (<code>PAPERLESS_CONSUMER_POLLING</code>). "
    "Paperless can use subfolders as tags (<code>PAPERLESS_CONSUMER_RECURSIVE</code> and <code>PAPERLESS_CONSUMER_SUBDIRS_AS_TAGS</code>).</p>"
    "<p>Alternatively by email to a mailbox that Paperless fetches. The webhook is not suitable: the Paperless upload API expects a "
    "different format.</p>", "paperless")}
{qa("Can recipients come from a form field?",
    "<p>Not yet. Recipients are fixed addresses on the destination or the connection. With “Ask for an additional recipient” the person at "
    "the kiosk can enter one more address; it receives the document as a blind copy (BCC).</p>")}

<h2>Multiple iPads and MDM</h2>
{qa("Can I maintain forms on a PC?",
    "<p>Yes, in two ways: put PDFs directly into the shared management folder and they arrive as new forms on all iPads. Or use "
    'FormsAutomator on a Mac as a <a href="fleet.html#mac">management station</a>.</p>')}
{qa("Why should I pass the serial number via MDM?",
    "<p>You don't have to; the app works the same without it. The serial number (key <code>deviceSerial</code>) only helps match an entry "
    "in device status to a specific iPad: the same number is on the iPad, in your MDM and in Apple Business Manager.</p>"
    "<p>iOS does not let apps read the serial number themselves. Your MDM inserts it with a variable: in Intune "
    "<code>{{{{serialnumber}}}}</code> (lowercase), in Jamf Pro <code>$SERIALNUMBER</code>.</p>", "serial-number")}
{qa("Are passwords distributed through the shared folder?",
    "<p>Not in clear text. Passwords reach new iPads via the encrypted QR code or the MDM profile. If a password changes later, you can "
    'distribute it encrypted to the fleet (see <a href="fleet.html#secrets">Renew passwords centrally</a>).</p>')}

<h2>Forms</h2>
{qa("Can I add my own text fields to a PDF in the app?",
    '<p>No. FormsAutomator fills in the fields the PDF brings along. Ask for values that should not be in the PDF through '
    'inputs at run start or in a flow. If your PDF has no fields, see '
    '<a href="fillable-pdf.html">Make a PDF fillable</a>; we can also do it for you.</p>')}

<h2>Scanning</h2>
{qa("Does the app recognize handwriting?",
    "<p>Not reliably. Text recognition is meant for printed details. So place zones on printed numbers and headings.</p>")}
{qa("Can I test a scan without a camera?",
    '<p>Yes. In the scan step, under “Test”, choose a PDF or image file (see <a href="scanning.html#testing">Scanning</a>).</p>')}

<h2>Another question?</h2>
<p>Write to us via {ui("Help &amp; support")} in the app or at
<a href="mailto:nils@supplymarket.de">nils@supplymarket.de</a>.</p>
"""

PAGE = {
    "order": 110,
    "slug": {"de": "faq.html", "en": "faq.html"},
    "de": {"nav": "Häufige Fragen", "title": "Häufige Fragen",
           "desc": "Antworten zu Kosten, Datenschutz, Offline-Betrieb, Admin-PIN, SharePoint, Paperless-ngx, Seriennummer per MDM und Texterkennung.",
           "body": DE},
    "en": {"nav": "FAQ", "title": "Frequently asked questions",
           "desc": "Answers about cost, privacy, offline use, admin PIN, SharePoint, Paperless-ngx, serial number via MDM and text recognition.",
           "body": EN},
}
