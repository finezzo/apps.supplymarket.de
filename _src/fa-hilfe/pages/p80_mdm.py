from common import fig, ui


def ext(text):
    """Beschriftung aus Intune / Apple Business Manager, nicht aus der App."""
    return f'<span class="ui">{text}</span>'


XML_EXAMPLE = """&lt;dict&gt;
  &lt;key&gt;provisioningProfile&lt;/key&gt;
  &lt;string&gt;{ … exportiertes JSON … }&lt;/string&gt;
  &lt;key&gt;adminPIN&lt;/key&gt;
  &lt;string&gt;4711&lt;/string&gt;
  &lt;key&gt;deviceName&lt;/key&gt;
  &lt;string&gt;iPad Empfang&lt;/string&gt;
  &lt;key&gt;deviceLocation&lt;/key&gt;
  &lt;string&gt;Berlin&lt;/string&gt;
  &lt;key&gt;deviceSerial&lt;/key&gt;
  &lt;string&gt;{{serialnumber}}&lt;/string&gt;
&lt;/dict&gt;"""

XML_EXAMPLE_EN = (XML_EXAMPLE.replace("… exportiertes JSON …", "… exported JSON …")
                  .replace("iPad Empfang", "iPad Reception"))

DE = f"""
<h2>Bereitstellung über MDM / VPP</h2>
<p>Bei vielen iPads ist der Weg über eine Geräteverwaltung (MDM) wie Microsoft Intune, Jamf oder Mosyle am bequemsten: Sie packen
das iPad aus, es meldet sich bei Ihrer Verwaltung an, die App wird installiert und richtet sich selbst ein. Niemand muss am iPad
etwas eintippen.</p>
<p>Diese Seite zeigt den Weg am Beispiel von <b>Microsoft Intune</b>. Die Schlüssel der App-Konfiguration sind bei jedem MDM gleich.
Ob MDM, QR-Code oder ein einzelnes iPad zu Ihnen passt, zeigt <a href="erste-schritte.html#szenarien">Welche Einrichtung passt zu Ihnen?</a></p>

<h3>Was Sie brauchen</h3>
<ul>
  <li>iPads, die in Ihrem MDM registriert sind. Für den echten Kiosk-Modus (Einzel-App-Modus) müssen sie <b>betreut</b>
      (supervised) sein, in der Regel über Apple Business Manager und die automatische Geräteregistrierung.</li>
  <li>Empfohlen: Apple Business Manager mit {ext("Apps und Bücher")}, damit Sie die kostenlose App an Geräte zuweisen können, ohne
      dass auf den iPads eine Apple-ID angemeldet ist.</li>
  <li>Ein fertig eingerichtetes iPad oder eine <a href="flotte.html#mac">Verwaltungsstation am Mac</a>, auf dem Verbindungen und
      zentrale Verwaltung schon funktionieren. Von dort kommt das Konfigurationsprofil.</li>
  <li>Die Stufe Max für Flottenfunktionen (in der Startphase hat jeder Max).</li>
</ul>

<h3>Die Schritte im Überblick</h3>
<ol class="steps">
  <li><a href="#app">App an die iPads verteilen (Apple Business Manager oder App Store)</a></li>
  <li><a href="#profil">Konfigurationsprofil in der App exportieren</a></li>
  <li><a href="#konfiguration">App-Konfigurationsrichtlinie in Intune anlegen</a></li>
  <li><a href="#einzel-app-modus">Optional: Einzel-App-Modus für einen echten Kiosk</a></li>
</ol>

<h2 id="app">1. App an die iPads verteilen</h2>
<p>Dafür gibt es zwei Wege. Für Kiosk-iPads ist Weg A der richtige.</p>
<div class="cards">
  <div class="card"><b>A: Apple Business Manager (empfohlen)</b><br>Sie erwerben die App in Apple Business Manager. Intune
      installiert sie mit Gerätelizenz, das iPad braucht keine Apple-ID.</div>
  <div class="card"><b>B: App-Store-Suche in Intune</b><br>Ohne Apple Business Manager. Dann braucht jedes iPad eine angemeldete
      Apple-ID, um die App zu installieren.</div>
</div>

<h3 id="app-abm">Weg A: über Apple Business Manager (empfohlen)</h3>
<ol class="steps">
  <li>In Apple Business Manager unter {ext("Apps und Bücher")} nach „FormsAutomator“ suchen und Lizenzen erwerben: eine je iPad,
      für den Standort, der mit Intune verbunden ist (VPP-Token). Die App ist kostenlos, der „Kauf“ kostet nichts.</li>
  <li>Intune übernimmt die App über das VPP-Token automatisch. Sie finden sie danach unter {ext("Apps")} › {ext("iOS/iPadOS")}
      mit dem Typ „iOS Volume Purchase Program-App“.</li>
  <li>Öffnen Sie die App in Intune, dann {ext("Eigenschaften")} › {ext("Zuweisungen")} › {ext("Bearbeiten")}. Weisen Sie sie als
      {ext("Erforderlich")} der Gerätegruppe Ihrer Kiosk-iPads zu und wählen Sie als {ext("Lizenztyp")} {ext("Gerät")}.
      So braucht das iPad keine Apple-ID.</li>
</ol>

<h3 id="app-store">Weg B: über die App-Store-Suche in Intune</h3>
<ol class="steps">
  <li>In Intune: {ext("Apps")} › {ext("iOS/iPadOS")} › {ext("Erstellen")}, als App-Typ {ext("iOS Store-App")} wählen.</li>
  <li>{ext("App Store durchsuchen")}, als Land {ext("Deutschland")} (oder Österreich, Schweiz) wählen, nach „FormsAutomator“ suchen
      und die App übernehmen.</li>
  <li>Unter {ext("Zuweisungen")} als {ext("Erforderlich")} der Gerätegruppe Ihrer Kiosk-iPads zuweisen und erstellen.</li>
</ol>
{fig("de", "intune-app", "FormsAutomator in der App-Store-Suche von Intune", "FormsAutomator in der App-Store-Suche von Intune.", kind="web")}
<div class="box warn"><b>Apple-ID nötig.</b> Bei Weg B lädt jedes iPad die App mit der dort angemeldeten Apple-ID. Für Kiosk-iPads
ohne Apple-ID nehmen Sie Weg A.</div>

<h2 id="profil">2. Konfigurationsprofil exportieren</h2>
<p>Das Profil enthält alle Verbindungen samt Passwörtern, die zentrale Verwaltung und den Flottenschlüssel. Es ist genau das, was
auch der QR-Code überträgt.</p>
<ol class="steps">
  <li>Auf dem eingerichteten iPad oder am Mac: {ui("Einstellungen")} › {ui("Weiteres Gerät")} ›
      {ui("provisioningProfile für MDM exportieren")}.</li>
  <li>{ui("Kopieren")}, oder {ui("Teilen (z.B. AirDrop zur Verwaltungsstation)")}, um den Text an den Rechner zu schicken, auf
      dem Sie Intune bedienen.</li>
</ol>
{fig("de", "flotte-mdm-export", "Export des provisioningProfile mit Warnhinweis", "Der Export. Die Werte in diesem Bild sind Beispieldaten.")}
<div class="box warn"><b>Enthält Passwörter im Klartext.</b> Fügen Sie den Text nur als Wert in die MDM-Konfiguration ein.
Speichern Sie ihn nicht ungeschützt, schicken Sie ihn nicht per E-Mail und erzeugen Sie ihn nur auf einem vertrauenswürdigen Gerät.</div>

<h2 id="konfiguration">3. App-Konfigurationsrichtlinie anlegen</h2>
<ol class="steps">
  <li>In Intune: {ext("Apps")} › {ext("Konfiguration")} › {ext("Erstellen")} › {ext("Verwaltete Geräte")}.</li>
  <li>{ext("Grundeinstellungen")}: Name, z.&nbsp;B. „FormsAutomator Kiosk“, {ext("Plattform")} {ext("iOS/iPadOS")}, bei
      {ext("Ziel-App")} über {ext("App auswählen")} FormsAutomator wählen.</li>
  <li>{ext("Einstellungen")}: {ext("Format der Konfigurationseinstellungen")} {ext("Konfigurations-Designer verwenden")}, dann die
      Schlüssel aus der Tabelle unten eintragen, {ext("Werttyp")} jeweils {ext("Zeichenfolge")}. Für <code>provisioningProfile</code>
      fügen Sie den kopierten Text 1:1 als {ext("Konfigurationswert")} ein.</li>
  <li>{ext("Zuweisungen")}: dieselbe Gerätegruppe wie bei der App. Dann {ext("Überprüfen + erstellen")} › {ext("Erstellen")}.</li>
</ol>
{fig("de", "intune-designer", "Intune Konfigurations-Designer mit den FormsAutomator-Schlüsseln", "Der Konfigurations-Designer in Intune mit Beispielwerten. Alle Schlüssel haben den Werttyp Zeichenfolge.", kind="web")}

<h3 id="schluessel">Die Schlüssel</h3>
<table>
  <tr><th>Schlüssel</th><th>Werttyp</th><th>Bedeutung</th></tr>
  <tr><td><code>provisioningProfile</code></td><td>String</td><td>das exportierte Profil (JSON-Text). Ohne diesen Schlüssel bekommt
      das iPad keine Verbindungen.</td></tr>
  <tr><td><code>adminPIN</code></td><td>String</td><td>Admin-PIN, nur Ziffern, mindestens 4. Wird nur gesetzt, wenn das iPad noch
      keine PIN hat; eine vorhandene PIN überschreibt die App nie.</td></tr>
  <tr><td><code>deviceName</code></td><td>String</td><td>Name im Geräte-Status, z.&nbsp;B. „iPad Empfang“</td></tr>
  <tr><td><code>deviceLocation</code></td><td>String</td><td>Standort im Geräte-Status, z.&nbsp;B. „Berlin“</td></tr>
  <tr><td><code>deviceSerial</code></td><td>String</td><td>Seriennummer für den Geräte-Status. In Intune
      <code>{{{{serialnumber}}}}</code> (klein geschrieben), in Jamf <code>$SERIALNUMBER</code>.</td></tr>
  <tr><td><code>licenseKey</code></td><td>String</td><td>optional: <a href="lizenz.html#firmenlizenz">Firmenlizenz</a>
      (<code>FALIC1.…</code>) für iPads ohne Apple-ID</td></tr>
</table>
<div class="box"><b>Immer Werttyp Zeichenfolge (String).</b> Auch die PIN muss als Zeichenfolge eingetragen sein, nicht als
{ext("Ganze Zahl")}. Werte mit anderem Typ ignoriert die App.</div>

<h3 id="anwendung">So wendet die App die Schlüssel an</h3>
<p>Die App behandelt die Konfiguration in vier Teilen. Jeder Teil wird für sich angewendet und für sich vermerkt. Ein Teil wird erst
wieder angewendet, wenn Sie in Ihrem MDM genau seine Werte ändern. Fehlt ein Schlüssel ganz, tut die App für diesen Teil nichts.</p>
<table>
  <tr><th>Teil</th><th>Schlüssel</th><th>Verhalten</th></tr>
  <tr><td>Profil</td><td><code>provisioningProfile</code></td><td>Wird übernommen, wenn der Text ein gültiges Profil mit Inhalt ist und
      sich anwenden lässt. Ist der Text leer, ungültig oder schlägt das Anwenden fehl, bleibt der Teil offen, und die App versucht es
      jede Minute erneut. Ist der Wert gar kein String, ignoriert die App ihn und prüft ihn nicht erneut.</td></tr>
  <tr><td>Admin-PIN</td><td><code>adminPIN</code></td><td>Wird gesetzt, wenn der Wert nur aus Ziffern besteht, mindestens 4 Ziffern
      hat und das iPad noch keine PIN hat. Ein leerer Wert, andere Zeichen, weniger als 4 Ziffern oder eine vorhandene PIN
      führen dazu, dass die App den Wert ohne Meldung verwirft. Sie versucht es nicht erneut, bis Sie den Wert im MDM ändern.</td></tr>
  <tr><td>Geräteangaben</td><td><code>deviceName</code>, <code>deviceLocation</code>, <code>deviceSerial</code></td><td>Werden als
      Gruppe angewendet. Name und Seriennummer übernimmt die App nur, wenn der Wert nicht leer ist. Der Standort wird auch als leerer
      Wert übernommen und leert dann den Standort. Ändern Sie einen dieser drei Werte, wendet die App alle vorhandenen Werte der Gruppe
      erneut an. Ein am iPad geänderter Name oder Standort wird dabei überschrieben. Dieser Teil wird nicht wiederholt.</td></tr>
  <tr><td>Lizenz</td><td><code>licenseKey</code></td><td>Wird übernommen, wenn der Schlüssel gültig ist und die App ihn annimmt.
      Sonst bleibt der Teil offen, und die App versucht es jede Minute erneut. Das hilft zum Beispiel, wenn die Uhr des iPads beim
      ersten Start noch nicht stimmt.</td></tr>
</table>
<p>Nimmt das MDM einen Schlüssel aus der Konfiguration und trägt ihn später mit demselben Wert wieder ein, wendet die App ihn erneut an.</p>

<h3>Alternativ: XML-Daten</h3>
<p>Statt des Designers können Sie {ext("XML-Daten eingeben")} wählen. Zeichen wie <code>&amp;</code>, <code>&lt;</code> und
<code>&gt;</code> im JSON müssen dort als <code>&amp;amp;</code>, <code>&amp;lt;</code> und <code>&amp;gt;</code> geschrieben werden.
Der Designer ist deshalb der einfachere Weg.</p>
<pre>{XML_EXAMPLE}</pre>

<h3>Was danach passiert</h3>
<ul>
  <li>Die App liest die Konfiguration beim Start und danach etwa jede Minute. Intune liefert die Werte oft erst nach dem ersten
      Start; nach ein bis zwei Minuten ist das iPad eingerichtet, die Ersteinrichtung entfällt.</li>
  <li>Ändern Sie später einen Wert in Intune, übernimmt die App nur den betroffenen Teil (siehe <a href="#anwendung">oben</a>). Was am iPad
      eingestellt wurde, bleibt sonst erhalten. Bei den Geräteangaben gilt: Ein geänderter Wert wendet alle drei erneut an.</li>
  <li>Entfernen Sie die Konfiguration, bleibt die Einrichtung auf dem iPad bestehen.</li>
  <li>Setzt jemand die App unter Einstellungen › {ui("Alle Daten zurücksetzen")} zurück, wendet sie die MDM-Konfiguration samt PIN
      danach wieder an.</li>
</ul>

<h2 id="einzel-app-modus">4. Optional: Einzel-App-Modus</h2>
<p>Ohne MDM sperren Sie das iPad mit dem Geführten Zugriff (siehe <a href="erste-schritte.html#das-ipad-im-kiosk-festhalten">Erste Schritte</a>). Der muss
nach jedem Neustart von Hand neu gestartet werden. Auf betreuten iPads legen Sie die App per MDM fest. Das iPad startet dann immer
direkt in FormsAutomator, auch nach einem Neustart.</p>
<ol class="steps">
  <li>In Intune: {ext("Geräte")} › {ext("Apple Mobile")} › {ext("Konfiguration")} › {ext("Erstellen")} › {ext("Neue Richtlinie")}.
      {ext("Plattform")} {ext("iOS/iPadOS")}, {ext("Profiltyp")} {ext("Vorlagen")}, dann {ext("Gerätebeschränkungen")} und
      {ext("Erstellen")}.</li>
  <li>Einen Namen vergeben, dann unter {ext("Konfigurationseinstellungen")} › {ext("Kiosk")} bei
      {ext("App zur Ausführung im Kioskmodus")} {ext("Verwaltete App")} wählen und über
      {ext("App zur Verwendung im Kioskmodus auswählen")} FormsAutomator hinzufügen.</li>
  <li>Der Gerätegruppe der Kiosk-iPads zuweisen und erstellen.</li>
</ol>
{fig("de", "intune-kiosk", "Intune Gerätebeschränkungen, Bereich Kiosk", "Der Bereich Kiosk in den Gerätebeschränkungen von Intune.", kind="web")}
<p>Um am iPad etwas zu ändern, öffnen Sie wie gewohnt mit fünf Tippern oben rechts und der Admin-PIN den Admin-Bereich. Den
Einzel-App-Modus heben Sie nur in Intune auf.</p>

<h2>Wenn etwas nicht klappt</h2>
<table>
  <tr><th>Beobachtung</th><th>Ursache und Abhilfe</th></tr>
  <tr><td>Das iPad zeigt weiter die Ersteinrichtung.</td><td>Die Konfiguration ist noch nicht da. Lassen Sie die App ein bis zwei
      Minuten offen. Prüfen Sie in Intune, ob die Richtlinie der richtigen Gruppe zugewiesen und für die App „FormsAutomator“ ist.</td></tr>
  <tr><td>Die PIN aus Intune gilt nicht.</td><td>Das iPad hatte schon eine PIN (die App überschreibt sie nie), oder der Wert ist nicht
      vom Werttyp Zeichenfolge (String), ist leer, enthält etwas anderes als Ziffern oder hat weniger als 4 Ziffern. Die App meldet das
      nicht und versucht es nicht erneut. Korrigieren Sie den Wert in Intune, dann wendet sie ihn neu an.</td></tr>
  <tr><td>Gerätename oder Seriennummer ändert sich nicht.</td><td>Ein leerer Wert wird für Name und Seriennummer ignoriert. Tragen Sie
      einen Text ein.</td></tr>
  <tr><td>Die Firmenlizenz wird nicht übernommen.</td><td>Der Schlüssel ist ungültig oder nicht vollständig kopiert
      (<code>FALIC1.…</code>). Die App versucht es jede Minute erneut. Korrigieren Sie den Wert in Intune.</td></tr>
  <tr><td>Im Geräte-Status steht <code>{{{{serialnumber}}}}</code> oder nichts.</td><td>Schreibweise prüfen: genau
      <code>{{{{serialnumber}}}}</code>, klein geschrieben.</td></tr>
  <tr><td>Keine Verbindungen auf dem iPad.</td><td>Das Profil wurde nicht vollständig kopiert, oder ein Zeichen wurde in den
      XML-Daten nicht maskiert. Profil neu exportieren und im Designer einfügen.</td></tr>
  <tr><td>„nicht gültig signiert“</td><td>Das Profil stammt von einem iPad mit anderem Flottenschlüssel. Exportieren Sie es von einem
      iPad, das schon zur Flotte gehört.</td></tr>
</table>
"""

EN = f"""
<h2>Deployment via MDM / VPP</h2>
<p>With many iPads, a device management system (MDM) such as Microsoft Intune, Jamf or Mosyle is the most convenient way: you unbox
the iPad, it enrolls in your management, the app is installed and sets itself up. Nobody has to type anything on the iPad.</p>
<p>This page shows the process using <b>Microsoft Intune</b> as an example. The app configuration keys are the same for every MDM.
Whether MDM, a QR code or a single iPad fits you is shown in <a href="getting-started.html#scenarios">Which setup fits you?</a></p>

<h3>What you need</h3>
<ul>
  <li>iPads enrolled in your MDM. For true kiosk mode (single app mode) they must be <b>supervised</b>, usually via Apple Business
      Manager and Automated Device Enrollment.</li>
  <li>Recommended: Apple Business Manager with {ext("Apps and Books")}, so you can assign the free app to devices without an Apple ID
      signed in on the iPads.</li>
  <li>A fully configured iPad or a <a href="fleet.html#mac">management station on the Mac</a> where connections and central management
      already work. The configuration profile comes from there.</li>
  <li>The Max tier for fleet features (during the launch phase everyone has Max).</li>
</ul>

<h3>The steps at a glance</h3>
<ol class="steps">
  <li><a href="#app">Distribute the app to the iPads (Apple Business Manager or App Store)</a></li>
  <li><a href="#profile">Export the configuration profile in the app</a></li>
  <li><a href="#configuration">Create an app configuration policy in Intune</a></li>
  <li><a href="#single-app-mode">Optional: single app mode for a true kiosk</a></li>
</ol>

<h2 id="app">1. Distribute the app to the iPads</h2>
<p>There are two ways. For kiosk iPads, path A is the right one.</p>
<div class="cards">
  <div class="card"><b>A: Apple Business Manager (recommended)</b><br>You acquire the app in Apple Business Manager. Intune installs
      it with a device license, so the iPad needs no Apple ID.</div>
  <div class="card"><b>B: App Store search in Intune</b><br>Without Apple Business Manager. Every iPad then needs a signed-in Apple
      ID to install the app.</div>
</div>

<h3 id="app-abm">Path A: via Apple Business Manager (recommended)</h3>
<ol class="steps">
  <li>In Apple Business Manager, under {ext("Apps and Books")}, search for “FormsAutomator” and acquire licenses: one per iPad, for
      the location that is connected to Intune (VPP token). The app is free, so the “purchase” costs nothing.</li>
  <li>Intune picks up the app automatically via the VPP token. You then find it under {ext("Apps")} › {ext("iOS/iPadOS")} with
      the type “iOS volume purchase program app”.</li>
  <li>Open the app in Intune, then {ext("Properties")} › {ext("Assignments")} › {ext("Edit")}. Assign it as {ext("Required")} to the
      device group of your kiosk iPads and set {ext("License type")} to {ext("Device")}. That way the iPad needs no Apple ID.</li>
</ol>

<h3 id="app-store">Path B: via the App Store search in Intune</h3>
<ol class="steps">
  <li>In Intune: {ext("Apps")} › {ext("iOS/iPadOS")} › {ext("Create")}, choose {ext("iOS store app")} as the app type.</li>
  <li>{ext("Search the App Store")}, choose {ext("Germany")} (or Austria, Switzerland) as the country, search for “FormsAutomator”
      and select the app.</li>
  <li>Under {ext("Assignments")}, assign it as {ext("Required")} to the device group of your kiosk iPads and create it.</li>
</ol>
{fig("en", "intune-app", "FormsAutomator in the Intune App Store search", "FormsAutomator in Intune's App Store search.", kind="web")}
<div class="box warn"><b>Apple ID required.</b> With path B, every iPad downloads the app with the Apple ID signed in on it. For
kiosk iPads without an Apple ID, use path A.</div>

<h2 id="profile">2. Export the configuration profile</h2>
<p>The profile contains all connections including passwords, central management and the fleet key. It is exactly what the QR code
transfers too.</p>
<ol class="steps">
  <li>On the configured iPad or on the Mac: {ui("Settings")} › {ui("Additional device")} › {ui("Export provisioningProfile for MDM")}.</li>
  <li>{ui("Copy")}, or {ui("Share (e.g. AirDrop to the management station)")} to send the text to the computer you use for Intune.</li>
</ol>
{fig("en", "flotte-mdm-export", "Export of the provisioningProfile with warning", "The export. The values in this picture are sample data.")}
<div class="box warn"><b>Contains passwords in clear text.</b> Only paste the text as a value into the MDM configuration. Don't store
it unprotected, don't email it, and create it only on a trusted device.</div>

<h2 id="configuration">3. Create an app configuration policy</h2>
<ol class="steps">
  <li>In Intune: {ext("Apps")} › {ext("Configuration")} › {ext("Create")} › {ext("Managed devices")}.</li>
  <li>{ext("Basics")}: a name, e.g. “FormsAutomator Kiosk”, {ext("Platform")} {ext("iOS/iPadOS")}, and at {ext("Targeted app")}
      choose FormsAutomator via {ext("Select app")}.</li>
  <li>{ext("Settings")}: set {ext("Configuration settings format")} to {ext("Use configuration designer")}, then enter the keys from
      the table below, each with {ext("Value type")} {ext("String")}. For <code>provisioningProfile</code>, paste the copied text 1:1
      as the {ext("Configuration value")}.</li>
  <li>{ext("Assignments")}: the same device group as for the app. Then {ext("Review + create")} › {ext("Create")}.</li>
</ol>
{fig("en", "intune-designer", "Intune configuration designer with the FormsAutomator keys", "The configuration designer in Intune with sample values. All keys have the value type String.", kind="web")}

<h3 id="keys">The keys</h3>
<table>
  <tr><th>Key</th><th>Value type</th><th>Meaning</th></tr>
  <tr><td><code>provisioningProfile</code></td><td>String</td><td>the exported profile (JSON text). Without this key the iPad gets no
      connections.</td></tr>
  <tr><td><code>adminPIN</code></td><td>String</td><td>admin PIN, digits only, at least 4. Only set if the iPad has no PIN yet; the app
      never overwrites an existing PIN.</td></tr>
  <tr><td><code>deviceName</code></td><td>String</td><td>name in device status, e.g. “iPad Reception”</td></tr>
  <tr><td><code>deviceLocation</code></td><td>String</td><td>location in device status, e.g. “Berlin”</td></tr>
  <tr><td><code>deviceSerial</code></td><td>String</td><td>serial number for device status. In Intune <code>{{{{serialnumber}}}}</code>
      (lowercase), in Jamf <code>$SERIALNUMBER</code>.</td></tr>
  <tr><td><code>licenseKey</code></td><td>String</td><td>optional: <a href="license.html#company-license">company license</a>
      (<code>FALIC1.…</code>) for iPads without an Apple ID</td></tr>
</table>
<div class="box"><b>Always value type String.</b> The PIN must also be entered as a String, not as {ext("Integer")}. The app ignores values
of other types.</div>

<h3 id="applying">How the app applies the keys</h3>
<p>The app handles the configuration in four parts. Each part is applied and recorded separately. A part is applied again only when you
change exactly its values in your MDM. If a key is missing altogether, the app does nothing for that part.</p>
<table>
  <tr><th>Part</th><th>Keys</th><th>Behavior</th></tr>
  <tr><td>Profile</td><td><code>provisioningProfile</code></td><td>Applied if the text is a valid profile with content and can be applied.
      If the text is empty, invalid or applying it fails, the part stays open and the app tries again every minute. If the value is not
      a String at all, the app ignores it and does not check it again.</td></tr>
  <tr><td>Admin PIN</td><td><code>adminPIN</code></td><td>Set if the value consists of digits only, has at least 4 digits and the iPad
      has no PIN yet. An empty value, other characters, fewer than 4 digits or an existing PIN make the app discard the value without a
      message. It does not try again until you change the value in the MDM.</td></tr>
  <tr><td>Device details</td><td><code>deviceName</code>, <code>deviceLocation</code>, <code>deviceSerial</code></td><td>Applied as a
      group. The app takes name and serial number only if the value is not empty. The location is also taken as an empty value and then
      clears the location. If you change one of these three values, the app applies all values of the group that are present again. A name
      or location changed on the iPad is overwritten. This part is not retried.</td></tr>
  <tr><td>License</td><td><code>licenseKey</code></td><td>Applied if the key is valid and the app accepts it. Otherwise the part stays
      open and the app tries again every minute. This helps, for example, if the iPad's clock is not yet correct at the first launch.</td></tr>
</table>
<p>If the MDM removes a key from the configuration and later adds it again with the same value, the app applies it again.</p>

<h3>Alternative: XML data</h3>
<p>Instead of the designer you can choose {ext("Enter XML data")}. Characters such as <code>&amp;</code>, <code>&lt;</code> and
<code>&gt;</code> in the JSON must then be written as <code>&amp;amp;</code>, <code>&amp;lt;</code> and <code>&amp;gt;</code>. The
designer is therefore the easier way.</p>
<pre>{XML_EXAMPLE_EN}</pre>

<h3>What happens next</h3>
<ul>
  <li>The app reads the configuration at launch and then about once a minute. Intune often delivers the values only after the first
      launch; after one or two minutes the iPad is set up and first-run setup is skipped.</li>
  <li>If you later change a value in Intune, the app applies only the affected part (see <a href="#applying">above</a>). Anything set on
      the iPad is otherwise kept. For the device details, a changed value applies all three again.</li>
  <li>If you remove the configuration, the setup on the iPad stays as it is.</li>
  <li>If someone resets the app under Settings › {ui("Reset all data")}, it applies the MDM configuration including the PIN again
      afterwards.</li>
</ul>

<h2 id="single-app-mode">4. Optional: single app mode</h2>
<p>Without MDM you lock the iPad with Guided Access (see <a href="getting-started.html#keep-the-ipad-in-the-kiosk">Getting started</a>), which must be
started again by hand after every restart. On supervised iPads you set the app via MDM. The iPad then always starts straight into
FormsAutomator, even after a restart.</p>
<ol class="steps">
  <li>In Intune: {ext("Devices")} › {ext("Apple mobile")} › {ext("Configuration")} › {ext("Create")} › {ext("New Policy")}.
      {ext("Platform")} {ext("iOS/iPadOS")}, {ext("Profile type")} {ext("Templates")}, then {ext("Device restrictions")} and
      {ext("Create")}.</li>
  <li>Enter a name, then under {ext("Configuration settings")} › {ext("Kiosk")} set {ext("App to run in kiosk mode")} to
      {ext("Managed App")} and add FormsAutomator via {ext("Select an app to use for kiosk mode")}.</li>
  <li>Assign it to the device group of the kiosk iPads and create it.</li>
</ol>
{fig("en", "intune-kiosk", "Intune device restrictions, Kiosk section", "The Kiosk section in Intune's device restrictions.", kind="web")}
<p>To change something on the iPad, open the admin area as usual with five taps at the top right and the admin PIN. Single app mode
can only be lifted in Intune.</p>

<h2>If something doesn't work</h2>
<table>
  <tr><th>What you see</th><th>Cause and fix</th></tr>
  <tr><td>The iPad still shows first-run setup.</td><td>The configuration has not arrived yet. Leave the app open for one or two
      minutes. Check in Intune that the policy is assigned to the right group and targets the app “FormsAutomator”.</td></tr>
  <tr><td>The PIN from Intune does not apply.</td><td>The iPad already had a PIN (the app never overwrites it), or the value is not of
      type String, is empty, contains anything other than digits or has fewer than 4 digits. The app does not report this and does not
      try again. Correct the value in Intune and the app applies it anew.</td></tr>
  <tr><td>Device name or serial number does not change.</td><td>An empty value is ignored for name and serial number. Enter some text.</td></tr>
  <tr><td>The company license is not applied.</td><td>The key is invalid or was not copied completely (<code>FALIC1.…</code>). The app
      tries again every minute. Correct the value in Intune.</td></tr>
  <tr><td>Device status shows <code>{{{{serialnumber}}}}</code> or nothing.</td><td>Check the spelling: exactly
      <code>{{{{serialnumber}}}}</code>, lowercase.</td></tr>
  <tr><td>No connections on the iPad.</td><td>The profile was not copied completely, or a character was not escaped in the XML data.
      Export the profile again and paste it into the designer.</td></tr>
  <tr><td>“not validly signed”</td><td>The profile comes from an iPad with a different fleet key. Export it from an iPad that already
      belongs to the fleet.</td></tr>
</table>
"""

PAGE = {
    "order": 80,
    "slug": {"de": "mdm-intune.html", "en": "mdm-intune.html"},
    "de": {"nav": "MDM und Intune", "title": "Bereitstellung über MDM / VPP (Intune)",
           "desc": "FormsAutomator über Microsoft Intune, Jamf oder Mosyle verteilen: App über Apple Business Manager oder den App Store zuweisen, App-Konfiguration mit provisioningProfile, PIN und Gerätename, Einzel-App-Modus.",
           "body": DE},
    "en": {"nav": "MDM and Intune", "title": "Deployment via MDM / VPP (Intune)",
           "desc": "Deploy FormsAutomator with Microsoft Intune, Jamf or Mosyle: assign the app via Apple Business Manager or the App Store, app configuration with provisioningProfile, PIN and device name, single app mode.",
           "body": EN},
}
