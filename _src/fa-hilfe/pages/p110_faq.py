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
    "Intune <code>{{serialnumber}}</code> (klein geschrieben), in Jamf Pro <code>$SERIALNUMBER</code>.</p>", "seriennummer")}
{qa("Werden Passwörter über den gemeinsamen Ordner verteilt?",
    "<p>Nicht im Klartext. Passwörter kommen über den verschlüsselten QR-Code oder das MDM-Profil auf neue iPads. Ändert sich später "
    'ein Passwort, können Sie es verschlüsselt an die Flotte verteilen (siehe <a href="flotte.html#secrets">Passwörter zentral erneuern</a>).</p>')}

<h2>Formulare</h2>
{qa("Kann ich in der App eigene Textfelder auf ein PDF setzen?",
    '<p>Nein. FormsAutomator füllt die Felder aus, die das PDF mitbringt. Werte, die nicht im PDF stehen sollen, fragen Sie über '
    'Eingaben beim Laufstart oder in einem Ablauf ab. Hat Ihr PDF keine Felder, lesen Sie '
    '<a href="pdf-ausfuellbar.html">PDF ausfüllbar machen</a>; auf Wunsch übernehmen wir das für Sie.</p>')}

{qa("Was passiert, wenn ein Besucher das Formular mitten im Ausfüllen verlässt?",
    "<p>Das hängt davon ab, wie er geht. Mit „Zurück“ fragt der Kiosk erst nach „Erfasste Dokumente verwerfen?“, sobald etwas eingegeben, unterschrieben oder fotografiert wurde. "
    "Nach „Verwerfen“ ist alles weg. Läuft der Inaktivitäts-Timeout ab, erscheint 20 Sekunden lang „Sind Sie noch da?“, danach geht der Kiosk zum Start und die Eingaben sind verloren. "
    "Nur mit der Einstellung „Entwürfe erlauben“ sichert die App den Stand vorher als Entwurf. Ein unberührtes Formular verwirft sie ohne Rückfrage "
    '(siehe <a href="formulare.html#kiosk-zurueck">Zurück, Verwerfen und Timeout</a>).</p>',
    "formular-verlassen")}
{qa("Warum lässt sich „Senden“ nicht antippen, obwohl ich alles ausgefüllt habe?",
    "<p>Der Knopf ist nie gesperrt, sondern nur grau, solange etwas fehlt. Ein Tipp nennt, was: fehlende Pflichtfelder und offene Pflicht-Unterschriften. "
    "Prüfen Sie im Schritt-Editor die Schalter unter „Pflichtfelder“ und bei „Bereiche im PDF antippen …“ den Schalter „Pflicht“. "
    "Ein Kontrollkästchen zählt nur als ausgefüllt, wenn es angehakt ist, ein Optionsfeld, wenn eine Option gewählt ist. "
    'Fehlt eine Unterschrift, steht unten „Bitte im Formular unterschreiben“ (siehe <a href="formulare.html#kiosk-absenden">Absenden und Prüfung</a>).</p>',
    "senden-grau")}
{qa("Wie entscheidet die App, wo die Unterschrift im PDF landet?",
    "<p>In dieser Reihenfolge: Haben Sie eigene Unterschriften-Bereiche gesetzt, gelten nur diese, und die einfache Einstellung wird ignoriert. "
    "Sonst nimmt die App das Rechteck des gewählten Unterschriftsfelds. Ist keines gewählt, setzt sie die Unterschrift unten rechts auf die letzte Seite "
    '(210 × 80 Punkt). Mehr unter <a href="formulare.html#unterschrift-einstellungen">Unterschrift</a>.</p>',
    "unterschrift-position")}
{qa("Was passiert, wenn ich das PDF ersetze?",
    "<p>Pflichtfelder, Feldtypen und Vorbelegungen bleiben, solange der Feldname im neuen PDF vorkommt. Das Unterschriftsfeld wird zurückgesetzt, wenn es fehlt. "
    "Unterschriften-Bereiche auf Seiten, die es nicht mehr gibt, entfallen, die Position auf der Seite bleibt gleich. Verweisen Dateiname, Ordner oder Listen-Spalten auf Felder, "
    "die fehlen, nennt die App sie, und diese Teile bleiben beim Senden leer. Laufende Entwürfe passen nicht mehr zu allen Feldern, der Kiosk weist darauf hin.</p>",
    "pdf-ersetzen")}
{qa("Warum haben zwei Dokumente denselben Dateinamen und überschreiben sich?",
    "<p>Der Dateiname enthält weder eine Variable noch ein Zeit-Token mit Stunde, Minute oder Sekunde. Ein reines Datum (<code>{yyyy-MM-dd}</code>) unterscheidet zwei Dokumente desselben Tages nicht. "
    "Nehmen Sie <code>{yyyy-MM-dd_HHmmss}</code> oder eine Variable. Bleibt eine Variable leer, hängt die App Uhrzeit und Lauf-Kennung an. "
    'Das Ziel zeigt dazu eine orange Warnung (siehe <a href="formulare.html#zustellziele-im-detail">Zustellziele im Detail</a>).</p>',
    "dateiname-ueberschreiben")}
{qa("Was passiert, wenn das Ziel nicht erreichbar ist?",
    "<p>Der Besucher sieht trotzdem „Vielen Dank!“. Die Datei liegt sicher auf dem iPad, die App versucht es weiter, zuerst nach etwa 30 Sekunden, dann in doppelten Abständen bis höchstens einer Stunde. "
    "Mit einem Ersatzziel stellt die App nach dem dritten Fehlversuch um, bei einem dauerhaften Fehler sofort. Dieselbe Datei geht dann beim nächsten Versuch dorthin. Den Stand sehen Sie in der Warteschlange "
    '(siehe <a href="formulare.html#nach-dem-absenden">Nach dem Absenden</a>).</p>',
    "ziel-nicht-erreichbar")}
{qa("Warum öffnet sich bei mir kein Auswahlbildschirm, sondern gleich das Formular?",
    "<p>Ist genau ein Workflow aktiv und die Einstellung „Einziges aktives Formular automatisch öffnen“ an (Standard), öffnet der Kiosk das Formular direkt. "
    "Aktivieren Sie einen zweiten Workflow oder schalten Sie die Einstellung aus, erscheint wieder die Auswahl. Gibt es offene Entwürfe, bleibt der Startbildschirm stehen. "
    'Mehr unter <a href="formulare.html#kiosk-oeffnen">Öffnen</a>.</p>',
    "formular-direkt")}
{qa("Wie bekomme ich das Datum automatisch ins Formular?",
    "<p>Ab 1.1.3 unter „Feldtypen“ beim Textfeld „Automatisch ausfüllen“ auf „Datum heute“ stellen. Der Kiosk setzt es beim ersten Öffnen ein. Mit „Im Kiosk änderbar“ aus lässt es sich dort nicht ändern. "
    "Auch ein PDF, das schon „Mit heutigem Datum füllen“ eingestellt hat (PDF24), wird so übernommen. "
    "Genauso setzt die App Uhrzeit, Gerätename, Standort des Geräts, Workflow-Name oder einen festen Text ein. Gerätename und Standort pflegen Sie je iPad unter Einstellungen › Gerät oder per MDM. Ein GPS-Standort wird nicht ermittelt.</p>",
    "datum-automatisch")}
{qa("Muss ich Pflichtfelder und Datumsfelder in der App noch einmal einstellen?",
    "<p>Nein, wenn sie schon im PDF eingestellt sind. Beim Import übernimmt FormsAutomator (ab 1.1.3) aus PDF24, Acrobat und ähnlichen Werkzeugen "
    "Pflichtfelder, Datumsformat, Zahlenfelder, „mit dem heutigen Datum füllen“, Schreibschutz und die Optionen von Auswahllisten. "
    "Bei „PDF ersetzen“ gilt das nur für neue Felder; Ihre Einstellungen an bestehenden Feldern bleiben. "
    "Berechnungen und andere Skripte im PDF führt die App nicht aus.</p>",
    "pdf-einstellungen-uebernehmen")}

<h2>Abläufe</h2>
{qa("Warum ist „Weiter“ ausgegraut?",
    '<p>Der Bildschirm ist noch nicht vollständig. Bei einer Eingabe fehlt ein erforderliches Feld, oder ein Wert passt nicht zur Maske; dann steht eine rote Meldung unter dem Feld. Bei einer Prüfliste ist ein Punkt unbeantwortet oder bei „Nein“ fehlt der Pflicht-Kommentar bzw. das Pflicht-Foto. Bei Positionen braucht im Mengen-Modus jede Zeile eine Zahl. Bei einer Info fehlt die Bestätigung oder die Wartezeit läuft noch. Bei einer Unterschrift ist der Strich zu klein. Die Tabelle unter <a href="ablaeufe.html#b-weiter-bedingungen">Wann es weitergeht</a> zeigt alle Fälle.</p>',
    "weiter-gesperrt")}
{qa("Was passiert, wenn jemand mitten im Ablauf auf „Zurück“ tippt?",
    '<p>Die App stellt den Stand vor dem aktuellen Bildschirm wieder her, auch Variablen, Dokumente und die gewählte Sprache. Auswahl, Eingabe und Code scannen sind danach mit den früheren Antworten vorbelegt. Prüfliste, Positionen, Unterschrift, Fotos und Dokument scannen beginnen leer. Am ersten Bildschirm führt „Zurück“ zum Start; wurde schon etwas erfasst, fragt die App vorher „Eingaben verwerfen?“.</p>',
    "zurueck")}
{qa("Was passiert, wenn niemand mehr tippt?",
    '<p>Nach der eingestellten Zeit (Standard 3 Minuten ohne Berührung) erscheint „Sind Sie noch da?“ mit 20 Sekunden Countdown. Danach geht der Kiosk zum Start zurück. Die Zeit stellen Sie global in den Kiosk-Einstellungen ein, für einen einzelnen Ablauf in den Workflow-Einstellungen. Die Wartezeit eines Info-Bildschirms zählt nicht als Aktivität. Ein Vorgang, der nicht an einem Haltepunkt steht, wird nach einem Tag aufgeräumt.</p>',
    "inaktivitaet")}
{qa("Wann gilt eine Prüfliste oder ein Quiz als bestanden?",
    '<p>Ohne Quiz ist „bestanden“ „Ja“, wenn kein Punkt mit „Nein“ beantwortet wurde; „entfällt“ zählt nicht als „Nein“. Im Quiz zählt die Zahl der Punkte, deren Antwort der richtigen Antwort entspricht, und „bestanden“ ist „Ja“ ab der eingestellten Grenze. Punkte ohne richtige Antwort zählen nie. Die Variablen enthalten immer die deutschen Wörter „Ja“, „Nein“ und „entfällt“, auch in einer englischen App. Der Kiosk selbst zeigt dem Besucher kein Ergebnis.</p>',
    "quiz-bestanden")}
{qa("Wie berechnet „Positionen“ die Abweichung?",
    '<p>Im Mengen-Modus ist eine Zeile eine Abweichung, wenn die Ist-Menge nicht der Soll-Menge entspricht; ohne Soll gibt es keine Abweichung. Die Gesamtabweichung ist die Summe der Beträge von Ist minus Soll geteilt durch die Summe aller Soll-Mengen mal 100, in Prozent mit einer Nachkommastelle. Mehr als bestellt zählt also wie weniger. Im Haken-Modus ist jede nicht abgehakte Zeile eine Abweichung.</p>',
    "positionen-abweichung")}
{qa("Welche Sprache sieht der Besucher, wenn eine Übersetzung fehlt?",
    '<p>Fehlt zu einem Text die Übersetzung in der gewählten Sprache, zeigt der Kiosk den Basistext, also die Sprache, in der Sie den Text im Editor geschrieben haben. Die Beschriftungen der App („Weiter“, „Zurück“) gibt es nur auf Deutsch und Englisch; bei jeder anderen Sprache bleiben sie in der Sprache des Kiosks. Antworten einer Sprachwahl und Antworten aus einer Datenliste werden nicht übersetzt.</p>',
    "uebersetzung-fehlt")}
{qa("Warum erscheint mein Eingabefeld nicht im Kiosk?",
    '<p>Ein Eingabefeld ohne Variablennamen zeigt der Kiosk nicht. Dasselbe gilt für eine Auswahlliste, in der keine einzige nicht-leere Möglichkeit steht. Tragen Sie einen Variablennamen bzw. mindestens eine Möglichkeit ein.</p>',
    "eingabefeld-fehlt")}
{qa("Wie verhält sich „ist gleich“ bei Zahlen wie 5 und 5,0?",
    "<p>Als Text verglichen, also nicht gleich. Für Zahlenvergleiche nehmen Sie „größer oder gleich“ und „kleiner oder gleich“ zusammen.</p>",
    "ist-gleich-zahlen")}
{qa("Was passiert, wenn ich bei „Zurück zu“ das Ziel lösche?",
    "<p>Der Baustein nimmt den Ausweichweg und der Ablauf geht dahinter weiter. Der Editor meldet „Kein Ziel für den Rücksprung gewählt.“</p>",
    "zurueck-zu-ziel-geloescht")}
{qa("Was passiert nach dem Timeout mit einem halb ausgefüllten Vorgang?",
    "<p>Ein Vorgang ohne Haltepunkt wird nicht wieder aufgenommen und nach 24 Stunden aufgeräumt. Nach einem Haltepunkt bleibt er erhalten.</p>",
    "timeout-vorgang")}
{qa("Ich habe den Ablauf geändert. Was passiert mit offenen Vorgängen?",
    "<p>Sie laufen auf der alten Fassung zu Ende. Neue Vorgänge nutzen die neue.</p>",
    "ablauf-geaendert")}
{qa("Warum entsteht kein Dokument beim Seiten trennen?",
    "<p>Der Teil hat keinen Namen oder die Seitenangabe trifft keine Seite. Es gibt dann keine Fehlermeldung.</p>",
    "seiten-trennen-leer")}
{qa("Warum bleibt eine Variable nach der Schleife gefüllt?",
    "<p>Nach der Schleife stehen die Werte des letzten Durchlaufs. Für alle Werte nutzen Sie die Tabelle.</p>",
    "schleife-variable")}
{qa("Was passiert, wenn der Scan abgewiesen wird und die Versuche aufgebraucht sind?",
    "<p>Bei jeder Abweisung erscheint „Das sieht nicht wie das erwartete Dokument aus“, die Seiten werden nicht gespeichert, der Zähler steigt. Beim n-ten abgewiesenen Scan (n = „Höchstens n Scan-Versuche“) meldet die App stattdessen „Das Dokument wurde nicht erkannt“ und der Ablauf geht mit „Weiter“ ohne Dokument weiter. Die Variable „Versuche aufgebraucht“ wird dann „Ja“ (nur wenn Sie einen Namen eingetragen haben). Ohne Höchstzahl lässt sich beliebig oft neu scannen.</p>",
    "scan-abgewiesen")}
{qa("Wie oft kann jemand ein Quiz wiederholen?",
    "<p>Der Baustein „Zurück zu“ hat „Höchstens n×“ (Standard 3, 0 = „Beliebig oft“). Die Vorlage „Unterweisung mit Quiz“ nutzt 2, das sind drei Durchgänge insgesamt. Danach läuft der Weg „Wenn keine Versuche mehr übrig sind“.</p>",
    "zurueck-zu")}
{qa("Wird beim Abbrechen etwas gesendet?",
    "<p>Nein. Bei einem Ende mit „Abbrechen (nichts senden)“ werden die geplanten Sendungen verworfen. Ausnahme: Sendungen mit „Sofort senden“ sind schon eingereiht und bleiben es. Verlässt jemand einen frischen Vorgang mit „Zurück“ und bestätigt „Eingaben verwerfen?“, wird der Vorgang gelöscht.</p>",
    "abbrechen")}
{qa("Warum bleiben „Weiter“ und der Bestätigungstext auf Deutsch, wenn jemand Türkisch wählt?",
    "<p>Die App-eigenen Texte gibt es nur auf Deutsch und Englisch und wechseln nur dafür. Für andere Sprachen schreiben Sie die Texte im Ablauf selbst, z. B. einen eigenen Bestätigungstext.</p>",
    "sprache-tr")}
{qa("Mein Dokument kommt nicht an. Warum?",
    "<p>Beim Erreichen von „Senden“ werden Dokumentname und Pfad festgelegt. Existiert das Dokument dann noch nicht, wird es nicht gesendet. Prüfen Sie die Reihenfolge (der Editor warnt bei zu spät erzeugten Dokumenten). Beim Zusammenführen werden fehlende Quellen übersprungen.</p>",
    "dokument-fehlt")}
{qa("Wann wird bei einem Haltepunkt etwas gesendet, und wer sieht den offenen Vorgang?",
    "<p>Gesendet wird nur, wenn „Bisherige Sendungen jetzt als Zwischenstand senden“ an ist. Der offene Vorgang erscheint unter „Dokument fortsetzen“, auf anderen iPads nur mit „Auch auf anderen iPads fortsetzbar“ (Max, Sync-Quelle, Flotten-Schlüssel). Wer den Vorgang öffnet, übernimmt ihn; eine Echtzeit-Sperre gibt es nicht. Nach dem Haltepunkt gibt es kein „Zurück“.</p>",
    "haltepunkt")}
{qa("Das Nachschlagen findet nichts. Woran liegt das?",
    "<p>Ein leerer Suchwert findet nie etwas. Ist die Liste nicht vorhanden, gilt „nicht gefunden“. Verglichen wird ohne Beachtung von Groß-/Kleinschreibung und Leerzeichen am Rand. Bei „nicht gefunden“ werden die Ergebnisvariablen der beim Einrichten bekannten Spalten geleert. Leere Zahlen oder Daten sind bei „kleiner als“ nicht vergleichbar und gelten als nicht zutreffend.</p>",
    "nachschlagen")}
{qa("Warum überschreiben sich Dateien?",
    "<p>Am Ziel eines Ablaufs ist „Überschreiben“ voreingestellt. Gleiche Namen ersetzen sich. Bauen Sie Uhrzeit oder eine Variable in den Namen: <code>{yyyy-MM-dd_HHmmss}</code>. Ist eine Variable im Namen leer, hängt die App automatisch eine Kennung an (Uhrzeit und sechs Zeichen).</p>",
    "dateiname")}

<h2>Scannen</h2>
{qa("Erkennt die App Handschrift?",
    "<p>Nicht zuverlässig. Die Texterkennung ist für gedruckte Angaben gedacht. Legen Sie Zonen deshalb auf gedruckte Nummern und "
    "Überschriften.</p>")}
{qa("Kann ich einen Scan ohne Kamera testen?",
    '<p>Ja. Im Scan-Schritt unter „Test“ wählen Sie eine PDF- oder Bilddatei aus (siehe <a href="scannen.html#testen">Scannen</a>).</p>')}

{qa("Warum erscheint nach dem Scan ein Fenster mit dem erkannten Wert, obwohl die Zone ihn gelesen hat?",
    '<p>Das Fenster erscheint, wenn mindestens eine Zone des Schritts nicht eindeutig gelesen wurde oder der Schritt Eingabefelder hat. '
    'Unsicher heißt: keine Formatmaske in der Zone (ohne Maske liest die App nie automatisch), eine Erkennungssicherheit unter 60&nbsp;%, ein reparierter Lesefehler oder kein Treffer. '
    'Das Fenster zeigt dann alle Zonen des Schritts, auch die sicher gelesenen. Mit „OCR testen“ im Zonen-Editor sehen Sie, welche Zone orange ist '
    '(siehe <a href="scannen.html#zonen-lesen">Wie die App einen Zonenwert liest</a>).</p>',
    "wert-fenster")}
{qa("Was passiert, wenn ein falsches Dokument gescannt wird?",
    '<p>Trifft eine Prüfregel nicht, zeigt der Kiosk „Das sieht nicht wie das erwartete Dokument aus“ und nennt die fehlenden Merkmale. '
    'Die Seiten werden nicht gespeichert, Zonen werden nicht gelesen. Mit „Erneut scannen“ startet die Person neu, mit „Abbrechen“ bleibt der Schritt, wie er war. '
    'Hatte die Person den Schritt schon erledigt, bleibt der frühere gute Scan erhalten (siehe <a href="scannen.html#pruefregeln">Prüfregeln im Detail</a>).</p>',
    "falsches-dokument")}
{qa("Was passiert bei zu wenigen oder zu vielen Seiten?",
    '<p>Die App prüft die Seitenzahl zuerst. Passt sie nicht zu „Mindestanzahl Seiten“ und „Höchstanzahl Seiten“, verwirft sie den Scan und zeigt unten rot „Dieses Dokument benötigt mindestens n Seiten.“ bzw. '
    '„Dieses Dokument darf höchstens n Seiten haben.“ Die Person muss alles neu scannen. Steht die Mindestzahl über der Höchstzahl, schlägt jeder Scan fehl '
    '(siehe <a href="scannen.html#schritt-einstellungen">Alle Einstellungen im Scan-Schritt</a>).</p>',
    "seitenzahl")}
{qa("Warum liest die Zone die falsche Zahl, zum Beispiel das Jahr statt der Nummer?",
    '<p>Die App nimmt den ersten Treffer der Maske in der Textzeile von links. Steht in derselben Zeile ein Datum mit vierstelligem Jahr und die Maske lautet „####“, gewinnt das Jahr. '
    'Ziehen Sie die Zone enger um die Nummer oder verwenden Sie eine genauere Maske, etwa mit Präfix wie „PO-####“.</p>',
    "zone-falsche-zahl")}
{qa("Was passiert, wenn die Person im Bestätigungsfenster „Scan verwerfen“ tippt?",
    '<p>Bei einem ersten Scan wird das Schritt-PDF gelöscht, der Schritt ist wieder offen, und es werden keine Werte übernommen. Bei einem erneuten Scan eines schon erledigten Schritts wird der neue Scan nicht übernommen, der frühere bleibt. '
    'Im Ablauf-Baustein bleibt der Bildschirm stehen, und die Person scannt erneut.</p>',
    "scan-verwerfen")}
{qa("Was passiert mit den Zonen, wenn ich den Referenzscan ersetze oder entferne?",
    '<p>„Referenzscan ersetzen“ lässt alle Zonen an ihrem Platz; passt der Zuschnitt des neuen Bilds nicht, setzen Sie sie neu. „Referenzscan entfernen“ löscht alle Wert-Zonen, '
    'nicht aber die Prüf-Zonen. Verweisen Dateinamen oder Vorlagen noch auf die Variablen der gelöschten Zonen, nennt die App sie vorher, und diese Teile bleiben beim Senden leer.</p>',
    "referenzscan")}
{qa("Welche Sprachen erkennt die Texterkennung, und werden schiefe Seiten gedreht?",
    '<p>Die Texterkennung ist auf Englisch und Deutsch eingestellt, ohne Sprachkorrektur; eine Einstellung dafür gibt es nicht. Mit „Seiten automatisch drehen“ (Standard: an) richtet die App quer liegende Seiten vor Prüfung und Zonen auf; '
    'die Drehung steckt dann auch im PDF. Seiten ohne erkannten Text bleiben unverändert.</p>',
    "ocr-sprachen")}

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
    "<code>{{serialnumber}}</code> (lowercase), in Jamf Pro <code>$SERIALNUMBER</code>.</p>", "serial-number")}
{qa("Are passwords distributed through the shared folder?",
    "<p>Not in clear text. Passwords reach new iPads via the encrypted QR code or the MDM profile. If a password changes later, you can "
    'distribute it encrypted to the fleet (see <a href="fleet.html#secrets">Renew passwords centrally</a>).</p>')}

<h2>Forms</h2>
{qa("Can I add my own text fields to a PDF in the app?",
    '<p>No. FormsAutomator fills in the fields the PDF brings along. Ask for values that should not be in the PDF through '
    'inputs at run start or in a flow. If your PDF has no fields, see '
    '<a href="fillable-pdf.html">Make a PDF fillable</a>; we can also do it for you.</p>')}

{qa("What happens if a visitor leaves the form halfway through?",
    "<p>It depends on how they leave. With “Back”, the kiosk first asks “Discard captured documents?” as soon as something has been entered, signed or photographed. "
    "After “Discard” everything is gone. If the inactivity timeout runs out, “Are you still there?” shows for 20 seconds, then the kiosk goes to the start and the entries are lost. "
    "Only with the setting “Allow drafts” does the app save the state as a draft first. It discards an untouched form without asking "
    '(see <a href="forms.html#kiosk-back">Back, discard and timeout</a>).</p>',
    "leave-form")}
{qa("Why can I not tap “Send” although I filled in everything?",
    "<p>The button is never locked, only grey while something is missing. A tap tells you what: missing required fields and open required signatures. "
    "In the step editor, check the switches under “Required fields” and, under “Tap areas in the PDF …”, the “Required” switch. "
    "A checkbox only counts as filled if it is ticked, a radio group if one option is chosen. "
    'If a signature is missing, the bottom shows “Please sign in the form” (see <a href="forms.html#kiosk-submitting">Submitting and checks</a>).</p>',
    "send-grey")}
{qa("How does the app decide where the signature lands in the PDF?",
    "<p>In this order: if you set your own signature areas, only these apply and the simple setting is ignored. "
    "Otherwise the app uses the rectangle of the chosen signature field. If none is chosen, it puts the signature at the bottom right of the last page "
    '(210 × 80 points). More under <a href="forms.html#signature-settings">Signature</a>.</p>',
    "signature-position")}
{qa("What happens when I replace the PDF?",
    "<p>Required fields, field types and prefills stay as long as the field name exists in the new PDF. The signature field is reset if it is missing. "
    "Signature areas on pages that no longer exist are dropped, and their position on the page stays the same. If file name, folder or list columns refer to fields "
    "that are missing, the app names them and those parts stay empty when sending. Drafts in progress no longer match every field, and the kiosk points this out.</p>",
    "replace-pdf")}
{qa("Why do two documents have the same file name and overwrite each other?",
    "<p>The file name contains neither a variable nor a time token with hour, minute or second. A plain date (<code>{yyyy-MM-dd}</code>) does not tell two documents of the same day apart. "
    "Use <code>{yyyy-MM-dd_HHmmss}</code> or a variable. If a variable stays empty, the app appends the time and run ID. "
    'The destination shows an orange warning for this (see <a href="forms.html#destinations-in-detail">Delivery destinations in detail</a>).</p>',
    "filename-overwrite")}
{qa("What happens if the destination is not reachable?",
    "<p>The visitor still sees “Thank you!”. The file is safe on the iPad, and the app keeps trying, first after about 30 seconds, then at doubling intervals up to at most one hour. "
    "With a fallback destination, the app switches over after the third failed attempt, or at once for a permanent error. The same file then goes there at the next attempt. You can see the state in the queue "
    '(see <a href="forms.html#after-submitting">After submitting</a>).</p>',
    "destination-unreachable")}
{qa("Why does the form open straight away instead of a selection screen?",
    "<p>If exactly one workflow is active and the setting “Automatically open the only active form” is on (default), the kiosk opens the form directly. "
    "Activate a second workflow or turn the setting off, and the selection returns. If there are open drafts, the start screen stays. "
    'More under <a href="forms.html#kiosk-opening">Opening</a>.</p>',
    "form-direct-open")}
{qa("How do I get the date into the form automatically?",
    "<p>From 1.1.3, under “Field types” set “Fill in automatically” on the text field to “Today's date”. The kiosk enters it when the form is first opened. With “Editable in kiosk” off, it cannot be changed there. "
    "A PDF that already has “Fill with today’s date” set (PDF24) is taken over the same way. "
    "The app can enter the current time, device name, device location, workflow name or a fixed text in the same way. You set device name and location per iPad under Settings › Device or via MDM. No GPS location is determined.</p>",
    "date-automatic")}
{qa("Do I have to set required and date fields again in the app?",
    "<p>No, not if they are already set in the PDF. On import, FormsAutomator (from 1.1.3) adopts required fields, date format, number fields, "
    "“fill with today’s date”, read-only and the options of choice lists from PDF24, Acrobat and similar tools. "
    "With “Replace PDF” this applies to new fields only; your settings on existing fields stay. "
    "The app does not run calculations or other scripts in the PDF.</p>",
    "pdf-settings-adopted")}

<h2>Flows</h2>
{qa("Why is “Next” greyed out?",
    '<p>The screen is not complete yet. With an input, a required field is missing or a value does not match the mask; a red message then appears below the field. With a checklist, an item is unanswered or, on “No”, the mandatory comment or photo is missing. With positions, every row needs a number in quantity mode. With an About screen, the confirmation is missing or the waiting time is still running. With a signature, the stroke is too small. The table under <a href="flows.html#b-next-conditions">When the flow can continue</a> shows all cases.</p>',
    "next-locked")}
{qa("What happens if someone taps “Back” in the middle of a flow?",
    '<p>The app restores the state before the current screen, including variables, documents and the chosen language. Selection, input and scan code are then prefilled with the earlier answers. Checklist, positions, signature, photos and scan document start empty. On the first screen, “Back” leads to the start; if something has already been captured, the app first asks “Discard entries?”.</p>',
    "back")}
{qa("What happens when nobody taps any more?",
    '<p>After the set time (default 3 minutes without a touch), “Are you still there?” appears with a 20-second countdown. Then the kiosk returns to the start. You set the time globally in the kiosk settings, and for a single flow in the workflow settings. The waiting time of an About screen does not count as activity. A process that is not at a pause point is cleaned up after one day.</p>',
    "inactivity")}
{qa("When does a checklist or quiz count as passed?",
    '<p>Without a quiz, “passed” is “Ja” if no item was answered “No”; “N/A” does not count as “No”. In a quiz, the number of items whose answer equals the correct answer counts, and “passed” is “Ja” from the set limit. Items without a correct answer never count. The variables always contain the German words “Ja”, “Nein” and “entfällt”, even in an English app. The kiosk itself shows the visitor no result.</p>',
    "quiz-passed")}
{qa("How does “Positions” calculate the deviation?",
    '<p>In quantity mode, a row is a deviation when the actual quantity does not equal the target quantity; without a target there is no deviation. The total deviation is the sum of the amounts of actual minus target divided by the sum of all target quantities times 100, in percent with one decimal place. More than ordered therefore counts like less. In check mode, every unchecked row is a deviation.</p>',
    "positions-deviation")}
{qa("Which language does the visitor see if a translation is missing?",
    '<p>If a text has no translation in the chosen language, the kiosk shows the base text, that is, the language in which you wrote the text in the editor. The labels of the app (“Next”, “Back”) exist only in German and English; for any other language they stay in the language of the kiosk. Answers of a language choice and answers from a data list are not translated.</p>',
    "translation-missing")}
{qa("Why does my input field not appear in the kiosk?",
    '<p>The kiosk does not show an input field without a variable name. The same applies to a choice list that has not a single non-empty choice. Enter a variable name or at least one choice.</p>',
    "field-missing")}
{qa("How does “equals” behave with numbers like 5 and 5.0?",
    "<p>It compares as text, so they are not equal. For numeric checks combine “greater than or equal to” and “less than or equal to”.</p>",
    "equals-numbers")}
{qa("What happens if I delete the target of “Back to”?",
    "<p>The block takes the fallback path and the flow continues after it. The editor reports “No target selected for the jump back.”</p>",
    "back-to-target-deleted")}
{qa("What happens to a half-filled process after the timeout?",
    "<p>A process without a pause point is not resumed and is cleaned up after 24 hours. After a pause point it is kept.</p>",
    "timeout-process")}
{qa("I changed the flow. What happens to open processes?",
    "<p>They finish on the old version. New processes use the new one.</p>",
    "flow-changed")}
{qa("Why does Split pages create no document?",
    "<p>The part has no name, or the page specification matches no page. There is no error message.</p>",
    "split-no-document")}
{qa("Why is a variable still filled after the loop?",
    "<p>After the loop the values of the last pass remain. Use the table for all values.</p>",
    "loop-variable")}
{qa("What happens when a scan is rejected and the attempts are used up?",
    "<p>Each rejection shows “This does not look like the expected document”, the pages are not saved, and the counter goes up. On the nth rejected scan (n = “At most n scan attempts”) the app says “The document was not recognized” instead, and the flow continues without the document after “Next”. The variable “attempts used up” then becomes “Ja” (only if you entered a name). Without a maximum you can rescan as often as needed.</p>",
    "scan-rejected")}
{qa("How often can someone repeat a quiz?",
    "<p>The “Back to” block has “At most n×” (default 3, 0 = “Any number of times”). The template “Safety instruction with quiz” uses 2, which is three passes in total. After that the path “When no attempts are left” runs.</p>",
    "back-to")}
{qa("Is anything sent when a run is cancelled?",
    "<p>No. With an End block set to “Cancel (send nothing)” the planned shipments are discarded. Exception: shipments with “Send immediately” are already queued and stay queued. If someone leaves a fresh process with “Back” and confirms “Discard entries?”, the process is deleted.</p>",
    "cancel")}
{qa("Why do “Next” and the confirmation text stay in German or English when someone picks Turkish?",
    "<p>The app's own texts exist only in German and English and switch only for those. For other languages, write the texts in the flow yourself, e.g. your own confirmation text.</p>",
    "lang-tr")}
{qa("My document does not arrive. Why?",
    "<p>When “Send” is reached, document name and path are fixed. If the document does not exist yet, it is not sent. Check the order (the editor warns about documents created too late). Merge skips missing sources.</p>",
    "missing-doc")}
{qa("When is anything sent at a pause point, and who sees the open process?",
    "<p>Something is sent only if “Send previous shipments now as an interim result” is on. The open process appears under “Continue document”; on other iPads only with “Can also be continued on other iPads” (Max, sync source, fleet key). Whoever opens the process takes it over; there is no real-time lock. There is no “Back” past a pause point.</p>",
    "pause")}
{qa("Look up finds nothing. Why?",
    "<p>An empty search value never finds anything. A missing list counts as “not found”. Comparison ignores case and surrounding spaces. On “not found” the result variables of the columns known at setup are cleared. Empty numbers or dates cannot be compared with “less than” and count as not matching.</p>",
    "lookup")}
{qa("Why do files overwrite each other?",
    "<p>The default at the destination of a flow is “Overwrite”; identical names replace each other. Put the time or a variable in the name: <code>{yyyy-MM-dd_HHmmss}</code>. If a variable in the name is empty, the app appends an identifier automatically (time and six characters).</p>",
    "filename")}

<h2>Scanning</h2>
{qa("Does the app recognize handwriting?",
    "<p>Not reliably. Text recognition is meant for printed details. So place zones on printed numbers and headings.</p>")}
{qa("Can I test a scan without a camera?",
    '<p>Yes. In the scan step, under “Test”, choose a PDF or image file (see <a href="scanning.html#testing">Scanning</a>).</p>')}

{qa("Why does a sheet with the recognized value appear after the scan even though the zone read it?",
    '<p>The sheet appears when at least one zone of the step was not read unambiguously or the step has input fields. '
    'Uncertain means: no format mask in the zone (without a mask the app never reads automatically), a recognition confidence below 60%, a repaired reading error or no match. '
    'The sheet then shows all zones of the step, including confidently read ones. With “Test OCR” in the zone editor you see which zone is orange '
    '(see <a href="scanning.html#zone-reading">How the app reads a zone value</a>).</p>',
    "value-sheet")}
{qa("What happens if a wrong document is scanned?",
    '<p>If a check does not match, the kiosk shows “This does not look like the expected document” and names the missing features. '
    'The pages are not saved, zones are not read. With “Scan again” the person starts over, with “Cancel” the step stays as it was. '
    'If the person had already completed the step, the earlier good scan stays (see <a href="scanning.html#checks">Checks in detail</a>).</p>',
    "wrong-document")}
{qa("What happens with too few or too many pages?",
    '<p>The app checks the page count first. If it does not fit “Minimum pages” and “Maximum pages”, it discards the scan and shows in red at the bottom “This document needs at least n pages.” or '
    '“This document must not exceed n pages.” The person has to scan everything again. If the minimum is above the maximum, every scan fails '
    '(see <a href="scanning.html#step-settings">All settings in the scan step</a>).</p>',
    "page-count")}
{qa("Why does the zone read the wrong number, for example the year instead of the number?",
    '<p>The app takes the first hit of the mask in the text line from the left. If the same line holds a date with a four-digit year and the mask is “####”, the year wins. '
    'Draw the zone tighter around the number or use a more specific mask, for example with a prefix such as “PO-####”.</p>',
    "zone-wrong-number")}
{qa("What happens if the person taps “Discard scan” in the confirmation sheet?",
    '<p>For a first scan the step PDF is deleted, the step is open again, and no values are taken over. For a re-scan of an already completed step the new scan is not taken over, the earlier one stays. '
    'In the flow block the screen stays, and the person scans again.</p>',
    "discard-scan")}
{qa("What happens to the zones if I replace or remove the reference scan?",
    '<p>“Replace reference scan” leaves all zones in place; if the crop of the new image does not fit, set them again. “Remove reference scan” deletes all value zones '
    'but not the check zones. If file names or templates still refer to the variables of the deleted zones, the app names them first, and these parts stay empty when sending.</p>',
    "reference-scan")}
{qa("Which languages does text recognition read, and are crooked pages rotated?",
    '<p>Text recognition is set to English and German, without language correction; there is no setting for it. With “Auto-rotate pages” (default: on) the app straightens sideways pages before checks and zones; '
    'the rotation is then also in the PDF. Pages without recognized text stay unchanged.</p>',
    "ocr-languages")}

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
