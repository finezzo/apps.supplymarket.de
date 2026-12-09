from common import fig, ui

DE = f"""
<h2>Startphase: alles kostenlos</h2>
<p>Zurzeit sind alle Funktionen (Stufe Max) kostenlos. Wer FormsAutomator jetzt aus dem App Store lädt, behält Max auch nach dem
Ende der Startphase dauerhaft und kostenlos, je Apple-ID bzw. Gerät. Die genauen Bedingungen stehen in den
<a href="../eula.html">Nutzungsbedingungen</a>.</p>
<p>Den Stand sehen Sie im Admin-Bereich unten links unter {ui("Lizenz: Max")}.</p>
{fig("de", "lizenz", "Lizenz-Bildschirm in der Startphase", "Der Lizenz-Bildschirm in der Startphase: aktuelle Stufe Max, ein Abo ist nicht nötig.")}

<h2>Die Stufen</h2>
<table>
  <tr><th></th><th>Free</th><th>Pro</th><th>Max</th></tr>
  <tr><td>Kiosk-Modus, Unterschrift, Offline-Warteschlange</td><td>✓</td><td>✓</td><td>✓</td></tr>
  <tr><td>Aktive Formulare</td><td>1</td><td>unbegrenzt</td><td>unbegrenzt</td></tr>
  <tr><td>Ziele</td><td>Ordner auf dem iPad</td><td>SharePoint, FTP, SFTP, SMB, E-Mail, Webhook</td><td>wie Pro</td></tr>
  <tr><td>Scannen mit Texterkennung, Fotos, Abläufe, Anwesenheit, Mehrphasen, SharePoint-Listen</td><td>–</td><td>✓</td><td>✓</td></tr>
  <tr><td>Zentrale Verteilung, Geräte-Status, Einrichtung per QR-Code und MDM</td><td>–</td><td>–</td><td>✓</td></tr>
</table>
<p>Sollte eine Stufe später nicht mehr gelten, deaktiviert die App nur die betroffenen Workflows. Dokumente, die schon in der
Warteschlange liegen, werden immer noch zugestellt.</p>

<h2 id="firmenlizenz">Firmenlizenz für iPads ohne Apple-ID</h2>
<p>iPads, denen Ihre IT die App per MDM zuweist, haben oft keine Apple-ID und können nichts im App Store kaufen. Für sie gibt es die
Firmenlizenz: einen Schlüssel, der mit <code>FALIC1.</code> beginnt. Er wird ohne Server auf dem iPad geprüft.</p>
<ul>
  <li><b>Von Hand:</b> {ui("Lizenz: …")} › Bereich {ui("Firmenlizenz")} › Schlüssel einfügen › {ui("Lizenzschlüssel übernehmen")}.</li>
  <li><b>Per MDM:</b> Schlüssel <code>licenseKey</code> (Werttyp Zeichenfolge bzw. String) in der App-Konfiguration, siehe
      <a href="mdm-intune.html#schluessel">MDM und Intune</a>.</li>
</ul>
<p>Die Lizenz nennt Ihre Firma, die Stufe und die Zahl der Geräte. 60 Tage vor Ablauf weist die App darauf hin. Für eine
Firmenlizenz schreiben Sie an <a href="mailto:FormsAutomator@supplymarket.de">FormsAutomator@supplymarket.de</a>.</p>

<h2>Was nicht zählt</h2>
<ul>
  <li>Die <a href="flotte.html#mac">Verwaltungsstation am Mac</a> braucht keine Lizenz und zählt nicht als Gerät.</li>
  <li>Ein Neuinstallieren der App oder {ui("Alle Daten zurücksetzen")} ändert nichts an einem dauerhaft freigeschalteten Gerät.</li>
</ul>
"""

EN = f"""
<h2>Launch phase: everything free</h2>
<p>Right now all features (Max tier) are free. Everyone who downloads FormsAutomator from the App Store now keeps Max permanently and
free of charge after the launch phase ends, per Apple ID or device. The exact terms are in the
<a href="../eula.html">terms of use</a>.</p>
<p>You see the current state in the admin area at the bottom left under {ui("License: Max")}.</p>
{fig("en", "lizenz", "License screen during the launch phase", "The license screen during the launch phase: current tier Max, no subscription needed.")}

<h2>The tiers</h2>
<table>
  <tr><th></th><th>Free</th><th>Pro</th><th>Max</th></tr>
  <tr><td>Kiosk mode, signature, offline queue</td><td>✓</td><td>✓</td><td>✓</td></tr>
  <tr><td>Active forms</td><td>1</td><td>unlimited</td><td>unlimited</td></tr>
  <tr><td>Destinations</td><td>folder on the iPad</td><td>SharePoint, FTP, SFTP, SMB, email, webhook</td><td>as Pro</td></tr>
  <tr><td>Scanning with text recognition, photos, flows, attendance, multi-phase, SharePoint lists</td><td>–</td><td>✓</td><td>✓</td></tr>
  <tr><td>Central distribution, device status, setup via QR code and MDM</td><td>–</td><td>–</td><td>✓</td></tr>
</table>
<p>If a tier no longer applies later, the app only deactivates the affected workflows. Documents already in the queue are always
still delivered.</p>

<h2 id="company-license">Company license for iPads without an Apple ID</h2>
<p>iPads that your IT assigns the app to via MDM often have no Apple ID and cannot buy anything in the App Store. For them there is the
company license: a key starting with <code>FALIC1.</code>. It is verified on the iPad without a server.</p>
<ul>
  <li><b>By hand:</b> {ui("License: …")} › {ui("Company license")} section › paste the key › {ui("Apply license key")}.</li>
  <li><b>Via MDM:</b> key <code>licenseKey</code> (type String) in the app configuration, see
      <a href="mdm-intune.html#keys">MDM and Intune</a>.</li>
</ul>
<p>The license names your company, the tier and the number of devices. 60 days before it expires the app reminds you. For a company
license, write to <a href="mailto:FormsAutomator@supplymarket.de">FormsAutomator@supplymarket.de</a>.</p>

<h2>What does not count</h2>
<ul>
  <li>The <a href="fleet.html#mac">management station on the Mac</a> needs no license and does not count as a device.</li>
  <li>Reinstalling the app or {ui("Reset all data")} does not change anything for a permanently unlocked device.</li>
</ul>
"""

PAGE = {
    "order": 100,
    "slug": {"de": "lizenz.html", "en": "license.html"},
    "de": {"nav": "Lizenz", "title": "Lizenz und Stufen",
           "desc": "Startphase mit allen Funktionen kostenlos, die Stufen Free, Pro und Max, und die Firmenlizenz für iPads ohne Apple-ID.",
           "body": DE},
    "en": {"nav": "License", "title": "License and tiers",
           "desc": "Launch phase with all features free, the Free, Pro and Max tiers, and the company license for iPads without an Apple ID.",
           "body": EN},
}
