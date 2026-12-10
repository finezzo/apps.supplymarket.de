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
<h2>Was in Free gilt</h2>
<p>Free ist dauerhaft nutzbar, aber begrenzt. Ein Workflow darf in Free nur aktiv sein, wenn er alle diese Regeln einhält:</p>
<ul>
  <li><strong>Nur 1 aktiver Workflow.</strong> Weitere lassen sich anlegen, aber nicht aktivieren. Die App meldet: „In der Free-Stufe kann nur ein Workflow aktiv sein.“</li>
  <li><strong>Höchstens 3 Schritte</strong> je Workflow (Scan- und PDF-Formular-Schritte zusammengezählt).</li>
  <li><strong>Nur der lokale Ordner als Ziel.</strong> Jedes andere Ziel (SharePoint, FTP, SFTP, SMB, E-Mail, Webhook) und der SharePoint-Listen-Export sind gesperrt.</li>
  <li><strong>Gesperrt sind außerdem:</strong> Anwesenheits-Stationen, Scan-Schritte, Foto-Anhänge, mehrphasige Dokumente und Abläufe (der Ablauf-Modus).</li>
</ul>
<p>Erlaubt bleiben PDF-Formular-Schritte mit Pflichtfeldern, Feldtypen und Unterschrift, der Kiosk-Modus und die Offline-Warteschlange.</p>
<p>Wenn Sie einen gesperrten Workflow aktivieren wollen, nennt die App den Grund, z.&nbsp;B. „Dieser Workflow nutzt Scan-Schritte — das gehört nicht zur Free-Stufe.“
Entfernen Sie die genannte Funktion oder wechseln Sie auf Pro.</p>

<h3>Wenn eine Stufe endet</h3>
<p>Sollte eine Stufe später nicht mehr gelten (Abo beendet, Firmenlizenz abgelaufen), deaktiviert die App nur die betroffenen Workflows, also die, die Pro-Funktionen nutzen,
und alle bis auf einen, wenn mehrere aktiv sind. Die App nennt je Workflow den Grund. Zum Reaktivieren entfernen Sie die Funktion, stellen die Ziele auf den lokalen Ordner um oder kürzen auf höchstens 3 Schritte.
Dokumente, die schon in der Warteschlange liegen, werden immer noch zugestellt.</p>

<h2>Was Max zusätzlich bringt</h2>
<p>Max enthält alles aus Pro und ergänzt Funktionen für mehrere iPads:</p>
<ul>
  <li><strong>Vorgänge auf anderen iPads fortsetzen:</strong> ein Ablauf-Haltepunkt kann auf einem anderen iPad der Flotte weiterlaufen
      (der Abgleich erfolgt etwa im Minutentakt, nicht in Echtzeit).</li>
  <li><strong>Online-Datenlisten auf SharePoint:</strong> Nachschlage-Listen in Abläufen liegen auf SharePoint und gelten so auf mehreren iPads.</li>
  <li><strong>Secrets verteilen:</strong> {ui("Erneuertes Secret an die Flotte verteilen")} gibt ein erneuertes Client-Secret an alle iPads weiter.</li>
  <li><strong>Zentrale Verwaltung:</strong> Sync-Quellen (Auto-Sync), Einrichtung weiterer Geräte per QR-Code, Export für MDM und der Geräte-Status.
      Ohne Max pausiert der Auto-Sync.</li>
</ul>

<h2 id="firmenlizenz">Firmenlizenz für iPads ohne Apple-ID</h2>
<p>iPads, denen Ihre IT die App per MDM zuweist, haben oft keine Apple-ID und können nichts im App Store kaufen. Für sie gibt es die
Firmenlizenz: einen Schlüssel, der mit <code>FALIC1.</code> beginnt. Er wird ohne Server auf dem iPad geprüft.</p>
<ul>
  <li><b>Von Hand:</b> {ui("Lizenz: …")} › Bereich {ui("Firmenlizenz")} › Schlüssel einfügen › {ui("Lizenzschlüssel übernehmen")}.</li>
  <li><b>Per MDM:</b> Schlüssel <code>licenseKey</code> (Werttyp Zeichenfolge bzw. String) in der App-Konfiguration, siehe
      <a href="mdm-intune.html#schluessel">MDM und Intune</a>.</li>
</ul>
<p>Die Lizenz nennt Ihre Firma, die Stufe (Pro oder Max) und die Zahl der Geräte. Mit {ui("Firmenlizenz entfernen")} nehmen Sie den Schlüssel wieder heraus.</p>
<ul>
  <li><strong>Ablauf:</strong> 60 Tage vor Ablauf weist die App darauf hin.</li>
  <li><strong>Kulanz:</strong> Nach dem Ablaufdatum gilt die Lizenz noch <strong>7 Tage</strong> weiter. Die App warnt in dieser Zeit:
      „Firmenlizenz abgelaufen — noch n Tage Kulanz, danach werden Server-Ziele deaktiviert. Bitte Lizenz erneuern.“
      Danach gilt der Schlüssel nicht mehr. Gibt es keine andere Quelle für Pro oder Max, fällt das Gerät auf Free zurück:
      Workflows mit Server-Zielen und alle weiteren Pro-Funktionen werden deaktiviert (siehe oben). Schon eingereihte Dokumente werden weiter zugestellt.</li>
  <li><strong>Gerätezahl:</strong> Die Lizenz erlaubt die gebuchten Geräte plus 10&nbsp;% Toleranz (aufgerundet). Liegt die Flotte darüber, warnt die App, und nach 14 Tagen
      werden die zuletzt hinzugefügten Geräte auf Free zurückgestuft.</li>
</ul>
<p>Für eine
Firmenlizenz schreiben Sie an <a href="mailto:FormsAutomator@supplymarket.de">FormsAutomator@supplymarket.de</a>.</p>

<h2>Was nicht zählt</h2>
<ul>
  <li>Die <a href="flotte.html#mac">Verwaltungsstation am Mac</a> braucht keine Lizenz und zählt nicht als Gerät.</li>
  <li>Geräte, die sich seit mehr als 90 Tagen nicht gemeldet haben, und im Geräte-Status ausgemusterte Geräte zählen nicht auf die Gerätezahl.</li>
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
<h2>What applies in Free</h2>
<p>Free can be used permanently but is limited. In Free a workflow may only be active if it follows all of these rules:</p>
<ul>
  <li><strong>Only 1 active workflow.</strong> You can create more but not activate them. The app says: “Only one workflow can be active in the Free tier.”</li>
  <li><strong>At most 3 steps</strong> per workflow (scan and PDF form steps counted together).</li>
  <li><strong>Only the local folder as destination.</strong> Every other destination (SharePoint, FTP, SFTP, SMB, email, webhook) and the SharePoint list export are blocked.</li>
  <li><strong>Also blocked:</strong> attendance stations, scan steps, photo attachments, multi-phase documents and flows (flow mode).</li>
</ul>
<p>PDF form steps with required fields, field types and signatures, kiosk mode and the offline queue remain allowed.</p>
<p>If you want to activate a blocked workflow, the app names the reason, e.g. “This workflow uses scan steps — that is not part of the Free tier.”
Remove the named feature or switch to Pro.</p>

<h3>When a tier ends</h3>
<p>If a tier no longer applies later (subscription ended, company license expired), the app only deactivates the affected workflows: those that use Pro features,
and all but one if several are active. The app names the reason per workflow. To reactivate, remove the feature, switch the destinations to the local folder or cut back to at most 3 steps.
Documents already in the queue are always still delivered.</p>

<h2>What Max adds</h2>
<p>Max includes everything from Pro and adds features for several iPads:</p>
<ul>
  <li><strong>Resume processes on other iPads:</strong> a flow breakpoint can continue on another iPad of the fleet
      (synchronization takes place roughly every minute, not in real time).</li>
  <li><strong>Online data lists on SharePoint:</strong> lookup lists in flows live on SharePoint and so apply on several iPads.</li>
  <li><strong>Distribute secrets:</strong> {ui("Distribute renewed secret to the fleet")} passes a renewed client secret on to all iPads.</li>
  <li><strong>Central management:</strong> sync sources (auto-sync), setting up further devices via QR code, export for MDM and the device status.
      Without Max, auto-sync pauses.</li>
</ul>

<h2 id="company-license">Company license for iPads without an Apple ID</h2>
<p>iPads that your IT assigns the app to via MDM often have no Apple ID and cannot buy anything in the App Store. For them there is the
company license: a key starting with <code>FALIC1.</code>. It is verified on the iPad without a server.</p>
<ul>
  <li><b>By hand:</b> {ui("License: …")} › {ui("Company license")} section › paste the key › {ui("Apply license key")}.</li>
  <li><b>Via MDM:</b> key <code>licenseKey</code> (type String) in the app configuration, see
      <a href="mdm-intune.html#keys">MDM and Intune</a>.</li>
</ul>
<p>The license names your company, the tier (Pro or Max) and the number of devices. With {ui("Remove company license")} you take the key out again.</p>
<ul>
  <li><strong>Expiry:</strong> 60 days before it expires the app reminds you.</li>
  <li><strong>Grace period:</strong> After the expiry date the license stays valid for another <strong>7 days</strong>. During that time the app warns:
      “Company license expired — n days of grace remaining, after which server targets are disabled. Please renew the license.”
      After that the key no longer counts. If there is no other source for Pro or Max, the device falls back to Free:
      workflows with server destinations and all other Pro features are deactivated (see above). Documents already queued are still delivered.</li>
  <li><strong>Device count:</strong> The license allows the booked devices plus 10% tolerance (rounded up). If the fleet exceeds that, the app warns, and after 14 days
      the most recently added devices are downgraded to Free.</li>
</ul>
<p>For a company
license, write to <a href="mailto:FormsAutomator@supplymarket.de">FormsAutomator@supplymarket.de</a>.</p>

<h2>What does not count</h2>
<ul>
  <li>The <a href="fleet.html#mac">management station on the Mac</a> needs no license and does not count as a device.</li>
  <li>Devices that have not reported for more than 90 days, and devices retired in the device status, do not count towards the device count.</li>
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
