from common import ui

DE = f"""
<p class="lead">Diese Seite zeigt sechs Abläufe von A bis Z: welche Bausteine in welcher Reihenfolge, welche Einstellungen wichtig sind, was die Person am iPad erlebt und was am Ende wo ankommt. Alle sechs lassen sich mit den Bausteinen der App nachbauen. Vier davon gibt es als Vorlage.</p>

<p>Abläufe sind eine Pro-Funktion. Jede Vorlage legen Sie in der Workflow-Liste über <strong>{ui("Hinzufügen")} → {ui("Ablauf aus Vorlage …")}</strong> an. Der neue Ablauf trägt den Namen der Vorlage, ist zunächst <strong>inaktiv</strong>, und Texte, Variablen- und Dokumentnamen stehen in der Sprache der App. <strong>Zustellziele fehlen absichtlich</strong>: Sie legen sie im Baustein {ui("Senden")} selbst an. Ohne Ziel meldet der Editor {ui("Kein Zustellziel angelegt.")} Mit {ui("Testlauf")} (Werkzeugleiste des Editors) probieren Sie alles aus. Im Testlauf wird nichts gesendet und kein Vorgang gespeichert.</p>

<h2>Welches Beispiel passt wozu?</h2>
<table>
<tr><th>Aufgabe</th><th>Beispiel</th><th>Vorlage?</th></tr>
<tr><td>Lieferung annehmen, Lieferschein scannen und prüfen</td><td>1 Wareneingang</td><td>Ja: {ui("Wareneingang mit Prüfung")} (ohne OCR-Zonen, diese ergänzen Sie)</td></tr>
<tr><td>Zwei Personen oder zwei Zeitpunkte, z. B. Fahrzeug übergeben und später zurücknehmen</td><td>2 Fahrzeugübergabe in zwei Phasen</td><td>Muster in der Vorlage {ui("Übergabe mit zwei Unterschriften")}</td></tr>
<tr><td>Besucher anmelden, mehrsprachig, mit Unterschrift</td><td>3 Besucheranmeldung</td><td>Ja: {ui("Besucheranmeldung (mehrsprachig)")}</td></tr>
<tr><td>Unterweisung mit Lernkontrolle und Bestehensgrenze</td><td>4 Sicherheitsunterweisung mit Quiz</td><td>Ja: {ui("Unterweisung mit Quiz")}</td></tr>
<tr><td>Unfall oder Schaden melden, je Antwort anderer Weg</td><td>5 Schadens- und Unfallmeldung</td><td>Ja: {ui("Schadens- und Unfallmeldung")}</td></tr>
<tr><td>Gerät oder Fahrzeug ausleihen, Daten aus einer Liste holen</td><td>6 Geräteausleihe mit Nachschlagen</td><td>Nein, aus Bausteinen gebaut</td></tr>
</table>

<h2 id="wareneingang">1 Wareneingang mit Lieferscheinprüfung</h2>
<p><strong>Zweck.</strong> Ein Fahrer liefert Ware. Am iPad wird der Lieferschein gescannt, die Ware in einer Sichtprüfung abgehakt, bei Mängeln fotografiert, und der Fahrer unterschreibt. Ein einziges PDF „Wareneingang“ geht an Ihr Ziel.</p>
<p><strong>Vorlage.</strong> Entspricht der Vorlage {ui("Wareneingang mit Prüfung")}. Die Vorlage hat <em>keine</em> OCR-Zonen und keine Dokumentprüfung. Beides ergänzen wir hier.</p>

<h3>Aufbau</h3>
<table>
<tr><th>Nr.</th><th>Baustein</th><th>Wichtige Einstellungen</th><th>Variable / Dokument</th></tr>
<tr><td>1</td><td>Dokument scannen „Lieferschein scannen“</td><td>Dokumentname „Lieferschein“; höchstens 3 Scan-Versuche; Variable {ui("Versuche aufgebraucht")} = <code>NichtErkannt</code>; Dokumenten-Verifikation und OCR-Zone „Nr“ (Maske <code>####</code>)</td><td>Dokument <code>Lieferschein</code>, Variable <code>Nr</code></td></tr>
<tr><td>2</td><td>Checkliste „Sichtprüfung“</td><td>3 Punkte (Verpackung unbeschädigt, Menge stimmt, Etiketten lesbar); {ui("Bei „Nein“ Kommentar verlangen")}; {ui("Bei „Nein“ Foto verlangen")}; {ui("Dokumentname der Fotos")} „Mängelfotos“; {ui("Variable für die Anzahl „Nein“")} = <code>Mängel</code></td><td>Dokument <code>Mängelfotos</code>, Variable <code>Mängel</code></td></tr>
<tr><td>3</td><td>Unterschrift „Annahme“</td><td>Erklärung „Ware angenommen.“; Rolle „Fahrer“; {ui("Variable für den Zeitpunkt — optional")} = <code>Unterschrieben</code></td><td>Dokument <code>Unterschrift</code>, Variable <code>Unterschrieben</code></td></tr>
<tr><td>4</td><td>Dokumente zusammenführen</td><td>Quellen: Lieferschein, Mängelfotos, Unterschrift; Ergebnis „Wareneingang“</td><td>Dokument <code>Wareneingang</code></td></tr>
<tr><td>5</td><td>Senden</td><td>Dokument „Wareneingang“; Ziel anlegen</td><td></td></tr>
<tr><td>6</td><td>Ende</td><td>Text „Wareneingang gespeichert.“</td><td></td></tr>
</table>

<h3>Die Scan-Einstellungen im Detail</h3>
<details><summary>Dokumentprüfung, OCR-Zone und Versuche</summary>
<table>
<tr><th>Einstellung</th><th>Standard</th><th>Wirkung</th></tr>
<tr><td>Prüfung unter {ui("Dokumenten-Verifikation")} (Text oder Maske, z. B. „Lieferschein“)</td><td>keine</td><td>Steht der Text nicht im Scan, erscheint {ui("Das sieht nicht wie das erwartete Dokument aus")} mit {ui("Erneut scannen")} und {ui("Abbrechen")}. Die Seiten werden <em>nicht</em> gespeichert und der Zähler für abgewiesene Scans steigt. Mehr dazu unter <a href="scannen.html">Scannen und Texterkennung</a>.</td></tr>
<tr><td>Wertzone „Nr“ mit Maske <code>####</code></td><td>keine</td><td>Die Zahl wird per OCR gelesen und in der Variable <code>Nr</code> gespeichert. Ist ein Wert unsicher oder nicht lesbar, oder hat der Scan-Schritt Eingabefelder, erscheint ein Bestätigungsblatt. Das Feld heißt dort wie die Variable (<code>Nr</code>), mit {ui("Scan verwerfen")} nehmen Sie den Scan nicht an. Sonst wird der gelesene Wert ohne Rückfrage übernommen.</td></tr>
<tr><td>Höchstens n Scan-Versuche (0 bis 10)</td><td>unbegrenzt ({ui("Bei Ablehnung beliebig oft neu scannen")})</td><td>Beim n-ten abgewiesenen Scan erscheint statt der Abweisung {ui("Das Dokument wurde nicht erkannt")} → {ui("Weiter")}. Der Ablauf geht <em>ohne</em> Dokument weiter.</td></tr>
<tr><td>{ui("Variable „Versuche aufgebraucht“ (wird „Ja“)")}</td><td>leer</td><td>Das Feld erscheint, sobald eine Höchstzahl eingestellt ist. Sind die Versuche aufgebraucht, wird die Variable auf „Ja“ gesetzt, aber nur wenn ein Name eingetragen ist.</td></tr>
</table>
</details>
<p>Tipp: Verzweigen Sie danach mit {ui("Wenn/Sonst")} auf <code>NichtErkannt</code> = Ja, zeigen Sie dem Fahrer einen Info-Block („Bitte Personal rufen“) und beenden Sie mit einem Ende-Baustein, bei dem {ui("Abbrechen (nichts senden)")} eingeschaltet ist.</p>

<h3>Senden: Dateiname und Ordner</h3>
<p>Ziel anlegen, z. B. Unterordner <code>Wareneingang/{{yyyy-MM}}</code>, Dateiname <code>Lieferschein_{{var:Nr}}_{{yyyy-MM-dd}}.pdf</code>. Ergibt etwa <code>Wareneingang/2026-12/Lieferschein_4711_2026-12-10.pdf</code>. Ist <code>Nr</code> leer (z. B. weil nicht erkannt), hängt die App <code>_HHmmss_&lt;6 Zeichen&gt;</code> an, damit nichts überschrieben wird. Ohne eigenen Namen gilt <code>{{workflowName}}_{{stepName}}_{{yyyy-MM-dd_HHmmss}}.pdf</code>; bei Ablauf ist <code>{{stepName}}</code> der Dokumentname.</p>

<h3>Was die Person erlebt</h3>
<ol>
<li>{ui("Scannen starten")}, Kamera, Lieferschein scannen. Passt es nicht: Hinweis, erneut scannen. Beim dritten abgewiesenen Scan geht es ohne Dokument weiter.</li>
<li>Bestätigungsblatt mit der gelesenen Nummer.</li>
<li>Drei Ja/Nein/entfällt-Fragen. Bei „Nein“ ein Kommentarfeld (Pflicht) und die Kamera für ein Foto.</li>
<li>Unterschrift, danach {ui("Vielen Dank!")} mit Ihrem Endtext, dann zurück zum Start.</li>
</ol>

<h3>Was kommt wo an</h3>
<p>Beim Ende wird das PDF in die Warteschlange gestellt und an die Ziele gesendet. Ist das iPad offline, bleibt es in der Warteschlange und der Endbildschirm sagt, dass die Dokumente übertragen werden, sobald der Server wieder erreichbar ist. Der Laufordner auf dem iPad wird gelöscht.</p>

<h3>Varianten</h3>
<ul>
<li><strong>Mail bei Mängeln:</strong> {ui("Wenn/Sonst")} mit <code>Mängel</code> größer als 0 → zusätzlicher {ui("Senden")}-Block ohne Dokument (E-Mail ohne Anhang; Betreff und Text aus dem Ziel bzw. der Verbindung, mit <code>{{var:…}}</code>) und {ui("Sofort senden")}.</li>
<li><strong>Positionen gegen Bestellung:</strong> Datenliste „Bestellungen“, {ui("Nachschlagen")} (alle passenden Zeilen) → {ui("Positionen")} mit einer Variable für die Anzahl der Zeilen mit Abweichung → {ui("Wenn/Sonst")} mit dieser Variable größer als 0.</li>
</ul>

<h2 id="uebergabe">2 Fahrzeugübergabe und -rücknahme in zwei Phasen</h2>
<p><strong>Zweck.</strong> Ein Fahrzeug wird übergeben (Phase 1) und Tage später zurückgenommen (Phase 2), möglicherweise von einer anderen Person an einem anderen iPad. Dazwischen ruht der Vorgang an einem Haltepunkt.</p>
<p><strong>Vorlage.</strong> Es gibt keine Vorlage „Fahrzeugrücknahme“. Das Muster zeigt die Vorlage {ui("Übergabe mit zwei Unterschriften")} (Eingabe, Unterschrift A, Haltepunkt mit Admin-PIN, Unterschrift B, Zusammenführen, Senden, Ende). Das Beispiel hier baut es für Fahrzeuge aus.</p>

<table>
<tr><th>Nr.</th><th>Baustein</th><th>Wichtige Einstellungen</th><th>Variable / Dokument</th></tr>
<tr><td>1</td><td>Eingabe „Fahrzeug“</td><td>Felder Kennzeichen (Text), Kilometerstand (Zahl)</td><td><code>Kennzeichen</code>, <code>Kilometerstand</code></td></tr>
<tr><td>2</td><td>PDF-Formular „Übergabeprotokoll“</td><td>Formular der Übergabe; das Dokument trägt den Namen des Schritts. Gesendet wird es später über {ui("Senden")}.</td><td>Dokument <code>Übergabeprotokoll</code></td></tr>
<tr><td>3</td><td>Auswahl „Neue Schäden?“</td><td>Ja/Nein, {ui("Eigener Weg je Antwort")}; bei Ja: Block „Fotos“ mit {ui("Feste Positionen")}: „Vorne links, Vorne rechts, Hinten links, Hinten rechts“</td><td>Variable <code>NeueSchaeden</code>, Dokument <code>Schadensfotos</code></td></tr>
<tr><td>4</td><td>Haltepunkt „Rücknahme Werkstatt“</td><td>{ui("Auch auf anderen iPads fortsetzbar")}; optional {ui("Fortsetzen nur mit Admin-PIN")}; optional {ui("Bisherige Sendungen jetzt als Zwischenstand senden")}</td><td></td></tr>
<tr><td>5</td><td>Unterschrift „Bestätigung Werkstatt“</td><td>Erklärung „Fahrzeug {{var:Kennzeichen}} zurückgenommen.“; Rolle „Werkstatt“</td><td>Dokument <code>Rücknahme-Bestätigung</code></td></tr>
<tr><td>6</td><td>Dokumente zusammenführen</td><td>Übergabeprotokoll, Schadensfotos, Rücknahme-Bestätigung → „Rücknahmeprotokoll“</td><td></td></tr>
<tr><td>7</td><td>Senden</td><td>Ordner <code>Übergaben/{{yyyy}}</code>, Datei <code>{{var:Kennzeichen}}_Rücknahme_{{yyyy-MM-dd}}.pdf</code></td><td></td></tr>
<tr><td>8</td><td>Ende</td><td>Text „Das Protokoll ist abgelegt.“, {ui("Zurück zum Start nach 10 s")}</td><td></td></tr>
</table>

<h3>Der Haltepunkt</h3>
<ul>
<li>Beim Erreichen zeigt das iPad {ui("Gespeichert")}, den Text des Haltepunkts und {ui("Der Vorgang kann später auf dem Startbildschirm fortgesetzt werden.")} Es kehrt nach 8 Sekunden zum Start zurück (Tippen verlässt sofort).</li>
<li>Der offene Vorgang erscheint im Start unter {ui("Dokument fortsetzen")} mit dem Titel <em>erste befüllte Variable + „ – “ + Titel des Haltepunkts</em>, z. B. <code>XY-AB 123 – Rücknahme Werkstatt</code>. Den Titel des Haltepunkts tragen Sie im Feld {ui("Titel in „Offene Vorgänge“")} ein.</li>
<li>Mit {ui("Auch auf anderen iPads fortsetzbar")} (Max, Sync-Quelle und Flottenschlüssel nötig) steht der Vorgang auch anderen iPads zur Verfügung. Der Bildschirm am Haltepunkt sagt, was gilt: {ui("Auch auf den anderen iPads unter „Dokument fortsetzen“ verfügbar.")}, {ui("Wird für die anderen iPads bereitgestellt, sobald der Sync-Ordner erreichbar ist.")} oder {ui("Nur auf diesem iPad — für andere iPads fehlen Sync-Ordner oder Flotten-Schlüssel.")}</li>
<li>Nach dem Haltepunkt gibt es kein {ui("Zurück")} in die erste Phase.</li>
<li>Wer den Vorgang öffnet, übernimmt ihn; die anderen iPads geben ihre Kopie ab. Der Abgleich läuft etwa im Minutentakt, es gibt keine Echtzeit-Sperre.</li>
</ul>

<h3>Zwischenstand senden</h3>
<p>Soll die Zentrale schon nach Phase 1 ein PDF haben: Legen Sie <em>vor</em> dem Haltepunkt ein Zusammenführen und einen {ui("Senden")}-Block an und schalten Sie am Haltepunkt {ui("Bisherige Sendungen jetzt als Zwischenstand senden")} ein. Wird in Phase 2 dasselbe Dokument (gleicher Dokumentname, gleiches Ziel, gleiche Endung) erneut gesendet, ersetzt es den Zwischenstand, sofern am Ziel {ui("Überschreiben")} eingestellt ist. Das ist die Standardeinstellung. Der Dateiname gilt dann für den ganzen Lauf, auch nach dem Haltepunkt.</p>

<h3>Fortsetzung mit Haltepunkt anlegen</h3>
<p>Im PDF-Formular-Block steht im Menü {ui("Baustein-Aktionen")} der Eintrag {ui("Fortsetzung mit Haltepunkt anlegen")}. Er legt einen Haltepunkt (Titel {ui("Wartet auf Fortsetzung")}) und dahinter eine Kopie des Formulars an. Die Kopie übernimmt beim ersten Öffnen Eingaben, Unterschriften und Fotos des ersten Formulars. So füllt die Werkstatt dasselbe Protokoll weiter aus.</p>

<h3>Was die Person erlebt</h3>
<p>Phase 1: Kennzeichen und Kilometerstand eintragen, Protokoll ausfüllen, Schadenfrage; bei „Ja“ vier Fotos in fester Reihenfolge (bei festen Positionen sind alle Pflicht; nur das letzte Foto lässt sich löschen). Dann {ui("Gespeichert")}. Phase 2: Vorgang unter {ui("Dokument fortsetzen")} öffnen (bei gesetzter Option Admin-PIN eingeben), Unterschrift der Werkstatt, Ende.</p>
<h3>Was kommt wo an</h3>
<p><code>Übergaben/2026/XY-AB 123_Rücknahme_2026-12-10.pdf</code>. Enthält ein eingesetzter Wert Zeichen wie <code>/</code>, ersetzt die App sie durch „-“.</p>
<h3>Varianten</h3>
<ul><li>Zwei Prüflisten: Übergabe mit Checkliste „Zustand“, Rücknahme mit derselben Liste; Abweichung per {ui("Wenn/Sonst")} erkennen.</li><li>Verlässt jemand den fortgesetzten Vorgang mit {ui("Zurück")} auf dem ersten Bildschirm, wird nichts gesendet und der Vorgang bleibt offen. Gelöscht wird er per langem Druck auf die Kachel unter {ui("Dokument fortsetzen")} mit {ui("Lauf löschen")}.</li></ul>

<h2 id="besucher">3 Mehrsprachige Besucheranmeldung</h2>
<p><strong>Zweck.</strong> Besucher melden sich am Empfangs-iPad an, in ihrer Sprache, bestätigen die Sicherheitshinweise und unterschreiben. Der Empfang erhält ein PDF.</p>
<p><strong>Vorlage.</strong> Entspricht der Vorlage {ui("Besucheranmeldung (mehrsprachig)")}. Zustellziele fehlen, wie bei jeder Vorlage.</p>
<table>
<tr><th>Nr.</th><th>Baustein</th><th>Wichtige Einstellungen</th><th>Variable / Dokument</th></tr>
<tr><td>1</td><td>Auswahl „Sprache“</td><td>Optionen Deutsch, English, Türkçe mit Flaggen; {ui("Als Sprache des Vorgangs verwenden")}</td><td><code>Sprache</code></td></tr>
<tr><td>2</td><td>Eingabe</td><td>Name (Pflicht), Firma, Gastgeber (Pflicht)</td><td><code>Name</code>, <code>Firma</code>, <code>Gastgeber</code></td></tr>
<tr><td>3</td><td>Info „Sicherheitshinweise“</td><td>Darstellung {ui("Warnung")}, {ui("Bestätigung verlangen")}</td><td></td></tr>
<tr><td>4</td><td>Unterschrift</td><td>Dokument „Unterschrift“</td><td><code>Unterschrieben</code></td></tr>
<tr><td>5</td><td>Bericht „Besucherausweis“</td><td>Überschrift „Besucher: {{var:Name}}“; Einleitung „{{var:Firma}} · Gastgeber: {{var:Gastgeber}}“; Werte Name, Firma, Gastgeber, Unterschrieben</td><td>Dokument <code>Besucherausweis</code></td></tr>
<tr><td>6</td><td>Zusammenführen</td><td>Besucherausweis + Unterschrift → „Besucheranmeldung“</td><td></td></tr>
<tr><td>7</td><td>Senden</td><td>z. B. Ordner <code>Besucher/{{yyyy-MM}}</code>, Datei <code>{{var:Name}}_{{yyyy-MM-dd_HHmmss}}.pdf</code></td><td></td></tr>
<tr><td>8</td><td>Ende</td><td>Rücksetzen nach 10 s</td><td></td></tr>
</table>

<h3>So funktioniert die Mehrsprachigkeit</h3>
<ul>
<li>Im Editor wählen Sie unter {ui("Texte geschrieben auf")} die Ausgangssprache und fügen Übersetzungen hinzu. Jede Antwort der Sprachwahl hat einen Sprachcode (Feld {ui("Sprachcode, z.B. en")}). Die Vorlage nutzt de, en und tr. {ui("Alle Texte übersetzt")} zeigt, wenn nichts fehlt.</li>
<li>Der Sprachbildschirm selbst erscheint in der Ausgangssprache, denn die Wahl ist noch nicht getroffen. Schreiben Sie den Titel deshalb mehrsprachig („Sprache / Language / Dil“).</li>
<li>Variablen- und Dokumentnamen werden nicht übersetzt. Nur sichtbare Texte (Titel, Beschriftungen, Auswahltexte, Hinweise).</li>
<li>Die App-eigenen Texte ({ui("Weiter")}, {ui("Ich habe die Hinweise gelesen und verstanden.")}) wechseln nur bei Deutsch und Englisch, den Sprachen der App. Wählt jemand Türkisch, bleiben diese Texte in der Sprache des Kiosks. Schreiben Sie deshalb unter {ui("Bestätigung verlangen")} einen eigenen Bestätigungstext ({ui("Text der Bestätigung — leer = Standardtext")}).</li>
<li>Arabisch, Hebräisch, Persisch, Urdu u. a. werden von rechts nach links dargestellt.</li>
</ul>
<h3>Was kommt wo an</h3>
<p><code>Besucher/2026-12/Erika Muster_2026-12-10_093015.pdf</code>: Ausweis-Seite mit Datumszeile und den Werten, dann die Unterschriftsseite (Erklärung, Unterschrift, „Rolle · Datum“). Ist „Firma“ leer, beginnt die Einleitung mit „ · “. Setzen Sie ggf. eine eigene Einleitung ohne Firma.</p>
<p>Zeit im Dateinamen verhindert Kollisionen: Zwei Besucher gleichen Namens am selben Tag würden sonst einander überschreiben (Standard {ui("Überschreiben")}).</p>
<h3>Varianten</h3>
<ul>
<li><strong>Datenschutzhinweis:</strong> in den {ui("Workflow-Einstellungen")} unter {ui("Datenschutzhinweis anzeigen")}. Der Kiosk zeigt ihn zu Beginn jedes neuen Vorgangs.</li>
<li><strong>Kopie an den Gastgeber:</strong> Eingabefeld „E-Mail Gastgeber“ und im Baustein {ui("Senden")} unter {ui("Zusätzliche Empfänger als Blindkopie (BCC) — optional")} <code>{{var:GastgeberMail}}</code>. Die Adressen gehen an E-Mail-Ziele. Die App trennt bei Komma, Semikolon und Leerzeichen und behält nur Einträge mit „@“ und „.“.</li>
<li><strong>Wartezeit:</strong> Am Info-Block {ui("„Weiter“ nach n s")} einstellen (0 bis 300 s in Schritten von 5), damit Hinweise nicht weggetippt werden.</li>
<li>Kommen und Gehen mit Zeiten: siehe Seite <a href="anwesenheit.html">Anwesenheit</a>.</li>
</ul>

<h2 id="unterweisung">4 Sicherheitsunterweisung mit Quiz</h2>
<p><strong>Zweck.</strong> Mitarbeitende lesen eine Unterweisung, beantworten ein Quiz und unterschreiben. Wer nicht besteht, liest erneut. Nach drei erfolglosen Durchgängen bricht der Ablauf ab.</p>
<p><strong>Vorlage.</strong> Entspricht der Vorlage {ui("Unterweisung mit Quiz")}.</p>
<table>
<tr><th>Nr.</th><th>Baustein</th><th>Wichtige Einstellungen</th><th>Variable / Dokument</th></tr>
<tr><td>1</td><td>Eingabe „Teilnehmer“</td><td>Feld „Name“ (Pflicht)</td><td><code>Name</code></td></tr>
<tr><td>2</td><td>Info „Unterweisung“</td><td>Bestätigung verlangen</td><td></td></tr>
<tr><td>3</td><td>Checkliste „Kurzes Quiz“</td><td>3 Fragen mit richtiger Antwort Nein/Ja/Ja; {ui("„Entfällt“ anbieten")} aus; {ui("Quiz (richtige Antworten, Bestehensgrenze)")} an; {ui("Bestanden ab 3 richtigen Antworten")}</td><td><code>Punkte</code>, <code>Bestanden</code></td></tr>
<tr><td>4</td><td>Wenn/Sonst: <code>Bestanden</code> = Nein</td><td>Im Fall: Info „Leider nicht bestanden“ → {ui("Zurück zu")} Unterweisung ({ui("Höchstens 2×")}) → im Weg {ui("Wenn keine Versuche mehr übrig sind")}: Ende mit {ui("Abbrechen (nichts senden)")} und dem Text „Bitte wenden Sie sich an das Personal.“</td><td></td></tr>
<tr><td>5</td><td>Unterschrift</td><td>Dokument „Unterschrift“</td><td><code>Unterschrieben</code></td></tr>
<tr><td>6</td><td>Bericht „Nachweis“</td><td>Überschrift „Unterweisungsnachweis {{var:Name}}“; Werte Name, Punkte, Unterschrieben; Bilddokument Unterschrift</td><td>Dokument <code>Nachweis</code></td></tr>
<tr><td>7</td><td>Senden / Ende</td><td>Dokument „Nachweis“</td><td></td></tr>
</table>
<h3>Wie das Quiz wertet</h3>
<ul>
<li>Die Antworten heißen sprachunabhängig „Ja“ / „Nein“ / „entfällt“. Jede Frage kann ihre Antwort in einer eigenen Variable speichern. <code>Punkte</code> zählt die Fragen, deren Antwort der hinterlegten richtigen entspricht.</li>
<li>Bestanden = Punkte ≥ {ui("Bestanden ab n richtigen Antworten")}. Gespeichert wird „Ja“ oder „Nein“.</li>
<li>Die Person sieht nicht, welche Antwort richtig oder falsch war.</li>
<li>Ohne Quiz-Modus gilt eine Checkliste als bestanden, wenn kein „Nein“ vorkommt (Mängel = 0).</li>
<li>Bei „Nein“ erscheint ein Kommentarfeld, Pflicht ({ui("Kommentar (Pflicht)")}) oder optional ({ui("Kommentar (optional)")}), je nach {ui("Bei „Nein“ Kommentar verlangen")}.</li>
</ul>
<h3>Wiederholung zählt mit</h3>
<p>{ui("Zurück zu")} mit {ui("Höchstens 2×")} ergibt <strong>drei Durchgänge insgesamt</strong>. {ui("Beliebig oft")} (0) hebt die Grenze auf. Danach läuft der Weg {ui("Wenn keine Versuche mehr übrig sind")} ab. Das ist hier ein Ende mit {ui("Abbrechen (nichts senden)")}: Nichts wird gesendet, der Endbildschirm zeigt {ui("Vorgang beendet")} und den Text des Endes.</p>
<h3>Was kommt wo an</h3>
<p>Im Erfolgsfall ein PDF „Nachweis“ mit Überschrift, Datum, Name, Punkten und der Unterschrift als Bild. Bei Abbruch nichts.</p>
<h3>Varianten</h3>
<ul>
<li><strong>Fehlversuche dokumentieren:</strong> Im Weg {ui("Wenn keine Versuche mehr übrig sind")} vor dem Ende einen Bericht plus {ui("Senden")} mit {ui("Sofort senden")} einfügen. Sofort-Sendungen werden beim Abbrechen noch ausgeliefert.</li>
<li><strong>Bestehensgrenze 2 von 3</strong> oder ohne Wiederholung: {ui("Bestanden ab n richtigen Antworten")} bzw. den {ui("Zurück zu")}-Baustein anpassen.</li>
<li><strong>Mindestlesezeit:</strong> Am Info-Block {ui("„Weiter“ nach n s")} einstellen.</li>
<li><strong>Gruppenunterweisung:</strong> Block {ui("Wiederholen")} (Name je Teilnehmer, Unterschrift je Durchgang), Tabelle im Bericht, Unterschriften als Bilder.</li>
</ul>

<h2 id="schaden">5 Schadens- und Unfallmeldung mit Wegen je Antwort</h2>
<p><strong>Zweck.</strong> Jemand meldet Sachschaden, Personenschaden oder Beinaheunfall. Bei Personenschaden erscheinen zuerst Erste-Hilfe-Hinweise.</p>
<p><strong>Vorlage.</strong> Entspricht der Vorlage {ui("Schadens- und Unfallmeldung")}. Zustellziele fehlen, wie bei jeder Vorlage.</p>
<table>
<tr><th>Nr.</th><th>Baustein</th><th>Wichtige Einstellungen</th><th>Variable / Dokument</th></tr>
<tr><td>1</td><td>Auswahl „Was ist passiert?“</td><td>Sachschaden, Personenschaden, Beinaheunfall; {ui("Eigener Weg je Antwort")}</td><td><code>Art</code></td></tr>
<tr><td>2</td><td>Zweig Personenschaden: Info „Erste Hilfe“</td><td>Darstellung {ui("Notfall")} (rot hinterlegt), Bestätigung; Text mit Notruf „Tel. 112 bzw. intern 222“</td><td></td></tr>
<tr><td>3</td><td>Eingabe</td><td>Ort, Beschreibung (Pflicht), „Ihr Name“ (optional)</td><td><code>Ort</code>, <code>Beschreibung</code></td></tr>
<tr><td>4</td><td>Fotos</td><td>Dokument „Fotos“, Pflicht, mindestens 1, höchstens 10</td><td>Dokument <code>Fotos</code></td></tr>
<tr><td>5</td><td>Bericht „Meldung“</td><td>Überschrift „Meldung: {{var:Art}}“; nichts bei {ui("Werte")} gewählt = alle erfassten Werte; Bilddokument Fotos</td><td>Dokument <code>Meldung</code></td></tr>
<tr><td>6</td><td>Senden / Ende</td><td>Ende „Danke für Ihre Meldung.“</td><td></td></tr>
</table>
<h3>Wie Wege funktionieren</h3>
<p>Jede Antwort hat optional einen eigenen Weg. Die Wege treffen danach automatisch wieder zusammen; Sie zeichnen keine Rückverbindung. Antworten ohne Bausteine im Weg laufen direkt weiter (Sachschaden, Beinaheunfall).</p>
<h3>Hinweise</h3>
<ul>
<li>{ui("Gespeicherter Wert (leer = Antworttext)")} ist bei der Vorlage leer. Dann speichert die App den Antworttext in der App-Sprache des Anlegens. Wollen Sie später mit „Wenn Art = Personenschaden“ verzweigen, tragen Sie feste Werte ein.</li>
<li>Im Bericht heißt die Zeile für <code>Art</code> wie der Titel der Auswahl („Was ist passiert?“). Leere Werte werden ausgelassen. Bilder stehen zweispaltig und tragen den Dokumentnamen („Fotos“) als Beschriftung; nur bei mehreren Dokumenten gleichen Namens (z. B. aus {ui("Wiederholen")}) wird nummeriert.</li>
<li>Fotos sind in der Vorlage Pflicht. Für optionale Fotos schalten Sie am Baustein {ui("Erforderlich")} aus (die Mindestanzahl lässt sich nicht unter 1 stellen). Dann erzeugt {ui("Weiter")} ohne Foto kein Dokument; der Bericht kommt ohne Bilder.</li>
</ul>
<h3>Was kommt wo an</h3>
<p>Ein PDF „Meldung“ (A4: Datumszeile, Werte, Fotos). Standardname <code>{{workflowName}}_{{stepName}}_{{yyyy-MM-dd_HHmmss}}.pdf</code>. Mit dem Namen der Vorlage also <code>Schadens- und Unfallmeldung_Meldung_2026-12-10_101502.pdf</code>.</p>
<h3>Varianten</h3>
<ul>
<li><strong>Alarm-Mail bei Personenschaden:</strong> Im Personenschaden-Weg einen {ui("Senden")}-Block ohne Dokument anlegen (nur E-Mail, Betreff und Text aus dem Ziel bzw. der Verbindung, z. B. „Personenschaden: {{var:Ort}}“) und {ui("Sofort senden")} einschalten. {ui("Zurück")} und {ui("Abbrechen")} machen Sofort-Sendungen nicht rückgängig.</li>
<li><strong>Antworten aus einer Datenliste:</strong> Die Auswahl kann ihre Antworten aus einer Datenliste beziehen ({ui("Auswahlliste")}, {ui("Datenliste")}, {ui("Spalte der Antworten")}).</li>
</ul>

<h2 id="ausleihe">6 Geräteausleihe mit Nachschlagen in einer Datenliste</h2>
<p><strong>Zweck.</strong> Ein Gerät wird per Barcode gescannt, aus einer Liste kommen Bezeichnung, Standort und Prüfdatum. Gesperrte oder überfällige Geräte werden abgewiesen. Sonst erfasst die Person Namen und Leihdauer, die Rückgabe wird berechnet, es gibt eine unterschriebene Quittung.</p>
<p><strong>Vorlage.</strong> Keine. Sie bauen den Ablauf aus Bausteinen. (Statt des Berichts lässt sich auch ein PDF mit {ui("Vorlage befüllen")} ausfüllen.)</p>

<h3>Vorbereitung: die Liste</h3>
<p>Im Ablauf-Editor tippen Sie oben in der Leiste auf {ui("Datenlisten")} und legen mit {ui("CSV importieren")} eine Liste an. Die Liste heißt wie die Datei, hier <code>Geraete.csv</code> → <code>Geraete</code>. Inhalt, z. B.:</p>
<pre>Geraetenummer;Bezeichnung;Standort;Pruefdatum;Gesperrt
GER-0427;Notebook Muster 14;Medienzentrum;31.03.2027;Nein
GER-0428;Beamer Muster;Medienzentrum;15.11.2026;Nein
GER-0429;Kamera Muster;Büro;30.06.2027;Ja</pre>
<p>Trennzeichen („;“, „,“ oder Tabulator) und Zeichensatz (UTF-8 oder Windows-1252) erkennt die App selbst. Die erste Zeile enthält die Spaltennamen. Flows <em>schreiben</em> keine CSV-Listen, nur Import und Sync tun das.</p>

<table>
<tr><th>Nr.</th><th>Baustein</th><th>Wichtige Einstellungen</th><th>Variable / Dokument</th></tr>
<tr><td>1</td><td>Code scannen</td><td>Variable für den Code; Eingabe von Hand möglich ({ui("Oder Code von Hand eingeben")})</td><td><code>Geraetecode</code></td></tr>
<tr><td>2</td><td>Nachschlagen</td><td>Quelle {ui("Datenliste (CSV)")}, {ui("Datenliste")} <code>Geraete</code>; {ui("Suchen in Spalte")} <code>Geraetenummer</code>; {ui("Gesuchter Wert")} <code>{{var:Geraetecode}}</code>; {ui("Ergebnis")} {ui("Erste passende Zeile")}; {ui("Präfix der Variablen")} <code>Geraet</code></td><td><code>Geraet.Bezeichnung</code>, <code>Geraet.Standort</code>, <code>Geraet.Pruefdatum</code>, <code>Geraet.Gesperrt</code></td></tr>
<tr><td>3a</td><td>Weg {ui("Nicht gefunden")}</td><td>Info „Gerät unbekannt“ → {ui("Zurück zu")} Schritt 1 ({ui("Höchstens 3×")}, also vier Versuche insgesamt), im Weg {ui("Wenn keine Versuche mehr übrig sind")} ein Ende mit {ui("Abbrechen (nichts senden)")}</td><td></td></tr>
<tr><td>3b</td><td>Weg {ui("Gefunden")}: Berechnen {ui("Tage zwischen zwei Daten")}</td><td>{ui("Datum")} = <code>{{dd.MM.yyyy}}</code> (heute), {ui("Bis-Datum")} = <code>{{var:Geraet.Pruefdatum}}</code></td><td><code>TageBisPruefung</code></td></tr>
<tr><td>4</td><td>Wenn/Sonst (Verknüpfung {ui("Eine genügt")})</td><td>Bedingungen: <code>Geraet.Gesperrt</code> ist gleich „Ja“; <code>TageBisPruefung</code> kleiner als 0; <code>TageBisPruefung</code> ist leer → Info „Nicht ausleihbar“ und Ende mit {ui("Abbrechen (nichts senden)")}</td><td></td></tr>
<tr><td>5</td><td>Eingabe „Entleiher“</td><td>Nachname, Vorname, Klasse/Abteilung, Leihdauer in Tagen (Zahl)</td><td><code>Nachname</code>, <code>Leihdauer</code> …</td></tr>
<tr><td>6</td><td>Berechnen {ui("Datum plus Tage")}</td><td>{ui("Datum")} <code>{{dd.MM.yyyy}}</code>, {ui("Tage")} <code>{{var:Leihdauer}}</code></td><td><code>Rueckgabe</code></td></tr>
<tr><td>7</td><td>Unterschrift</td><td>Erklärung z. B. „Ich leihe {{var:Geraet.Bezeichnung}} bis {{var:Rueckgabe}}.“</td><td>Dokument <code>Unterschrift</code></td></tr>
<tr><td>8</td><td>Bericht „Ausleihquittung“</td><td>Werte Gerät, Entleiher, Rückgabe; Bilddokument Unterschrift</td><td>Dokument <code>Ausleihquittung</code></td></tr>
<tr><td>9</td><td>Senden</td><td>Ordner <code>Ausleihe/{{yyyy-MM}}</code>, Datei <code>{{var:Geraetecode}}_{{yyyy-MM-dd_HHmmss}}.pdf</code></td><td></td></tr>
<tr><td>10</td><td>Ende</td><td>Text „Bitte bis {{var:Rueckgabe}} zurückbringen.“ (Variablen werden eingesetzt)</td><td></td></tr>
</table>

<h3>Nachschlagen im Detail</h3>
<details><summary>Regeln für Treffer und Fehlschläge</summary>
<ul>
<li>Der Vergleich ignoriert Groß-/Kleinschreibung und umgebende Leerzeichen.</li>
<li>Ein <strong>leerer Suchwert</strong> findet nie etwas; eine <strong>fehlende Liste</strong> gilt als „nicht gefunden“.</li>
<li>Bei „nicht gefunden“ leert der Ablauf die Ergebnisvariablen der Spalten, die beim Einrichten des Bausteins bekannt waren, damit keine Reste vom letzten Gerät stehen bleiben.</li>
<li>Ergebnisvariablen heißen <code>Präfix.Spalte</code>. Ohne eigenes Präfix gilt der Listenname.</li>
<li>{ui("Alle passenden Zeilen (Tabelle)")} liefert eine Tabelle für {ui("Positionen")}, „Bericht“ oder {ui("Wiederholen")}.</li>
<li>Quelle {ui("SharePoint-Liste (online)")} (Max) wird beim Erreichen frisch gelesen. Ist sie nicht erreichbar, erscheint {ui("Liste nicht erreichbar")} mit {ui("Ohne Liste weiter")} (wie nicht gefunden).</li>
</ul>
</details>
<h3>Berechnen im Detail</h3>
<ul>
<li>{ui("Tage zwischen zwei Daten")}: {ui("Bis-Datum")} <em>minus</em> {ui("Datum")}. Liegt das Bis-Datum vor dem Datum, ist das Ergebnis negativ.</li>
<li>Datumsformate: <code>yyyy-MM-dd</code> und <code>dd.MM.yyyy</code> (auch <code>d.M.yyyy</code>). {ui("Datum plus Tage")} gibt das Ergebnis im Format <code>yyyy-MM-dd</code> aus, wenn das Ausgangsdatum so geschrieben war, sonst als <code>dd.MM.yyyy</code>. Lässt sich ein Wert nicht berechnen (z. B. kein gültiges Datum), bleibt die Ergebnisvariable leer.</li>
<li>Vergleiche „größer/kleiner als“ sind bei nicht vergleichbaren Werten falsch. Ein <em>leeres</em> Prüfdatum wäre also nicht „kleiner als 0“. Darum steht die dritte Bedingung „ist leer“ dabei.</li>
</ul>
<h3>Was die Person erlebt</h3>
<p>Barcode scannen oder von Hand eintippen. Bei unbekanntem Gerät: Hinweis und neue Eingabe (nach dem dritten Wiederholen bricht der Ablauf ab). Sonst Name und Leihdauer eintragen, unterschreiben, und auf dem Endschirm steht das Rückgabedatum.</p>
<h3>Was kommt wo an</h3>
<p><code>Ausleihe/2026-12/GER-0427_2026-12-10_143015.pdf</code> mit Gerät, Entleiher, Rückgabedatum und Unterschrift.</p>
<h3>Grenzen und Varianten</h3>
<ul>
<li>Eine CSV-Liste wird nur gelesen und kennt keinen Zustand „wer hat das Gerät“. Soll das Gerät nach der Ausleihe als verliehen gelten, nutzen Sie eine SharePoint-Liste: Im Senden-Block {ui("SharePoint-Listenzeile schreiben")}, {ui("Vorhandene Zeile aktualisieren")} (Schlüsselspalte), {ui("Sofort senden")}. Die Spaltenzuordnung gilt für den ganzen Workflow ({ui("Liste und Spalten festlegen")}). Der Export in eine SharePoint-Liste ist ab Pro, das Nachschlagen in einer Online-Liste ab Max.</li>
<li><strong>Rückgabe:</strong> im selben oder in einem zweiten Ablauf: Auswahl „Ausleihe/Rückgabe“ mit {ui("Eigener Weg je Antwort")}, bei Rückgabe Checkliste „Zustand“ und Bericht.</li>
</ul>

<h2 id="gut-zu-wissen">Gut zu wissen</h2>
<ul>
<li><strong>Dokumente vor {ui("Senden")}:</strong> Erreicht der Ablauf {ui("Senden")}, werden Namen und Pfade eingefroren. Ein Dokument, das noch nicht existiert, wird nicht gesendet. Der Editor warnt bei zu spät erzeugten Dokumenten und bei Variablen, die erst weiter unten einen Wert bekommen.</li>
<li><strong>Zusammenführen</strong> überspringt fehlende Quellen. Ein ausgelassenes Foto-Dokument macht also keinen Fehler.</li>
<li><strong>Abbrechen:</strong> Bei einem Ende mit {ui("Abbrechen (nichts senden)")} wird nichts gesendet (außer was mit {ui("Sofort senden")} schon eingereiht ist). Verlässt jemand einen frischen Vorgang mit {ui("Zurück")}, fragt die App {ui("Eingaben verwerfen?")}, danach ist der Vorgang gelöscht.</li>
<li><strong>Dateinamen:</strong> In eingesetzten Variablenwerten werden die Zeichen <code>/ \\ : * ? &quot; &lt; &gt; | # % &amp; {{ }}</code> und Zeilenumbrüche durch „-“ ersetzt. Gleiche Namen überschreiben einander (Standard {ui("Überschreiben")}).</li>
<li><strong>Endbildschirm:</strong> {ui("Vielen Dank!")} (bzw. {ui("Vorgang beendet")} beim Abbruch), danach Rücksetzen nach der eingestellten Zeit (0 = 5 s). Der Hinweis {ui("Ihre Dokumente werden übermittelt.")} erscheint nur, wenn etwas gesendet wurde und das iPad online ist. Sonst steht dort {ui("Ihre Dokumente wurden gespeichert und werden übertragen, sobald der Server wieder erreichbar ist.")}</li>
</ul>
"""

EN = f"""
<p class="lead">This page walks through six flows from start to finish: which blocks in which order, which settings matter, what the person sees on the iPad, and what arrives where. All six can be rebuilt with the app's blocks. Four of them exist as templates.</p>

<p>Flows are a Pro feature. Create a flow from a template in the workflow list via <strong>{ui("Add")} → {ui("Flow from template …")}</strong>. The new flow carries the template's name, starts <strong>inactive</strong>, and its texts, variable and document names are in the app language. <strong>Delivery destinations are left out on purpose</strong>: add them yourself in the Send block. Without one the editor reports {ui("No delivery destination created.")} Use {ui("Test run")} in the editor toolbar to try everything. Nothing is sent and no process is saved in a test run.</p>

<h2>Which example fits which task?</h2>
<table>
<tr><th>Task</th><th>Example</th><th>Template?</th></tr>
<tr><td>Receive a delivery, scan and check the delivery note</td><td>1 Goods receipt</td><td>Yes: {ui("Goods receipt with inspection")} (no OCR zones, you add them)</td></tr>
<tr><td>Two people or two points in time, e.g. hand over a vehicle and take it back later</td><td>2 Vehicle handover in two phases</td><td>Pattern in the {ui("Handover with two signatures")} template</td></tr>
<tr><td>Register visitors, multilingual, with signature</td><td>3 Visitor registration</td><td>Yes: {ui("Visitor registration (multilingual)")}</td></tr>
<tr><td>Instruction with a knowledge check and pass mark</td><td>4 Safety instruction with quiz</td><td>Yes: {ui("Safety instruction with quiz")}</td></tr>
<tr><td>Report damage or an accident, different path per answer</td><td>5 Damage and accident report</td><td>Yes: {ui("Damage and accident report")}</td></tr>
<tr><td>Lend a device or vehicle, fetch data from a list</td><td>6 Device loan with lookup</td><td>No, built from blocks</td></tr>
</table>

<h2 id="goods-receipt">1 Goods receipt with delivery note check</h2>
<p><strong>Purpose.</strong> A driver delivers goods. The iPad scans the delivery note, the goods are ticked off in a visual inspection, defects are photographed, and the driver signs. One PDF “Goods receipt” goes to your destination.</p>
<p><strong>Template.</strong> Corresponds to the template {ui("Goods receipt with inspection")}. The template has <em>no</em> OCR zones and no document verification. We add both here.</p>

<h3>Structure</h3>
<table>
<tr><th>No.</th><th>Block</th><th>Key settings</th><th>Variable / document</th></tr>
<tr><td>1</td><td>Scan document “Scan delivery note”</td><td>Document name “Delivery note”; at most 3 scan attempts; variable {ui("attempts used up")} = <code>NotRecognized</code>; document verification and OCR zone “No” (mask <code>####</code>)</td><td>Document <code>Delivery note</code>, variable <code>No</code></td></tr>
<tr><td>2</td><td>Checklist “Visual inspection”</td><td>3 items (packaging undamaged, quantity correct, labels legible); {ui("Require a comment on “No”")}; {ui("Require a photo on “No”")}; {ui("Document name of the photos")} “Defect photos”; {ui("Variable for the number of “No”")} = <code>Defects</code></td><td>Document <code>Defect photos</code>, variable <code>Defects</code></td></tr>
<tr><td>3</td><td>Signature “Acceptance”</td><td>Statement “Goods accepted.”; role “Driver”; {ui("Variable for the time — optional")} = <code>Signed</code></td><td>Document <code>Signature</code>, variable <code>Signed</code></td></tr>
<tr><td>4</td><td>Merge</td><td>Sources: delivery note, defect photos, signature; result “Goods receipt”</td><td>Document <code>Goods receipt</code></td></tr>
<tr><td>5</td><td>Send</td><td>Document “Goods receipt”; add a destination</td><td></td></tr>
<tr><td>6</td><td>End</td><td>Text “Goods receipt saved.”</td><td></td></tr>
</table>

<h3>Scan settings in detail</h3>
<details><summary>Document verification, OCR zone and attempts</summary>
<table>
<tr><th>Setting</th><th>Default</th><th>Effect</th></tr>
<tr><td>Check under {ui("Document verification")} (text or mask, e.g. “Delivery note”)</td><td>none</td><td>If the text is not in the scan, {ui("This does not look like the expected document")} appears with {ui("Scan again")} and {ui("Cancel")}. The pages are <em>not</em> saved and the counter for rejected scans goes up. More on the page <a href="scanning.html">Scanning and text recognition</a>.</td></tr>
<tr><td>Value zone “No” with mask <code>####</code></td><td>none</td><td>The number is read by OCR and stored in the variable <code>No</code>. If a value is uncertain or unreadable, or the scan step has input fields, a confirmation sheet appears. The field is labelled like the variable (<code>No</code>); {ui("Discard scan")} rejects the scan. Otherwise the value that was read is taken over without asking.</td></tr>
<tr><td>At most n scan attempts (0 to 10)</td><td>unlimited ({ui("Rescan as often as needed when rejected")})</td><td>On the nth rejected scan, {ui("The document was not recognized")} appears instead of the rejection → {ui("Next")}. The flow continues <em>without</em> the document.</td></tr>
<tr><td>{ui("Variable “attempts used up” (becomes “Ja”)")}</td><td>empty</td><td>The field appears as soon as a maximum is set. When the attempts run out, the variable is set to “Ja” (the stored value is the German “Ja”), but only if a name is entered.</td></tr>
</table>
</details>
<p>Tip: afterwards branch with If/Else on <code>NotRecognized</code> = Ja, show the driver an About block (“Please call staff”) and finish with an End block that has {ui("Cancel (send nothing)")} switched on.</p>

<h3>Send: file name and folder</h3>
<p>Add a destination, e.g. subfolder <code>Wareneingang/{{yyyy-MM}}</code>, file name <code>Lieferschein_{{var:No}}_{{yyyy-MM-dd}}.pdf</code>. This gives <code>Wareneingang/2026-12/Lieferschein_4711_2026-12-10.pdf</code>. If <code>No</code> is empty (e.g. not recognized), the app appends <code>_HHmmss_&lt;6 characters&gt;</code> so nothing is overwritten. Without your own name, <code>{{workflowName}}_{{stepName}}_{{yyyy-MM-dd_HHmmss}}.pdf</code> applies; in a flow <code>{{stepName}}</code> is the document name.</p>

<h3>What the person sees</h3>
<ol>
<li>{ui("Start scanning")}, camera, scan the delivery note. If it does not match: notice, scan again. On the third rejected scan the flow continues without the document.</li>
<li>Confirmation sheet with the number that was read.</li>
<li>Three Yes/No/N/A questions. On “No” a required comment field and the camera for a photo.</li>
<li>Signature, then {ui("Thank you!")} with your end text, then back to the start.</li>
</ol>

<h3>What arrives where</h3>
<p>At the end the PDF is queued and sent to the destinations. If the iPad is offline it stays queued, and the end screen says the documents will be transferred once the server is reachable again. The run folder on the iPad is deleted.</p>

<h3>Variants</h3>
<ul>
<li><strong>Mail on defects:</strong> If/Else with <code>Defects</code> greater than 0 → an additional Send block without a document (e-mail without attachment; subject and text from the destination or connection, with <code>{{var:…}}</code>) and {ui("Send immediately")}.</li>
<li><strong>Positions against an order:</strong> data list “Orders”, Look up (all matching rows) → Positions with a variable for the number of rows with a deviation → If/Else with that variable greater than 0.</li>
</ul>

<h2 id="handover">2 Vehicle handover and return in two phases</h2>
<p><strong>Purpose.</strong> A vehicle is handed over (phase 1) and taken back days later (phase 2), possibly by someone else on another iPad. In between the process rests at a pause point.</p>
<p><strong>Template.</strong> There is no “vehicle return” template. The pattern is shown by the template {ui("Handover with two signatures")} (input, signature A, pause point with admin PIN, signature B, merge, send, end). This example extends it for vehicles.</p>

<table>
<tr><th>No.</th><th>Block</th><th>Key settings</th><th>Variable / document</th></tr>
<tr><td>1</td><td>Input “Vehicle”</td><td>Fields licence plate (text), mileage (number)</td><td><code>Plate</code>, <code>Mileage</code></td></tr>
<tr><td>2</td><td>PDF form “Handover record”</td><td>The handover form; the document carries the name of the step. It is sent later through {ui("Send")}.</td><td>Document <code>Handover record</code></td></tr>
<tr><td>3</td><td>Selection “New damage?”</td><td>Yes/No, {ui("Separate path per answer")}; on Yes: a “Photos” block with {ui("Fixed positions")}: “Front left, Front right, Rear left, Rear right”</td><td>Variable <code>NewDamage</code>, document <code>Damage photos</code></td></tr>
<tr><td>4</td><td>Pause point “Return at workshop”</td><td>{ui("Can also be continued on other iPads")}; optional {ui("Resume only with admin PIN")}; optional {ui("Send previous shipments now as an interim result")}</td><td></td></tr>
<tr><td>5</td><td>Signature “Workshop confirmation”</td><td>Statement “Vehicle {{var:Plate}} taken back.”; role “Workshop”</td><td>Document <code>Return confirmation</code></td></tr>
<tr><td>6</td><td>Merge</td><td>Handover record, damage photos, return confirmation → “Return record”</td><td></td></tr>
<tr><td>7</td><td>Send</td><td>Folder <code>Handovers/{{yyyy}}</code>, file <code>{{var:Plate}}_Return_{{yyyy-MM-dd}}.pdf</code></td><td></td></tr>
<tr><td>8</td><td>End</td><td>Text “The record is filed.”, {ui("Back to start after 10 s")}</td><td></td></tr>
</table>

<h3>The pause point</h3>
<ul>
<li>When reached, the iPad shows {ui("Saved")} and {ui("The process can be continued later from the start screen.")} and returns to the start after 8 seconds (tapping leaves at once).</li>
<li>The open process appears on the start screen under {ui("Continue document")} with the title <em>first variable that has a value + “ – ” + pause title</em>, e.g. <code>XY-AB 123 – Return at workshop</code>. The pause title is entered in the field {ui("Title in “Open processes”")}.</li>
<li>With {ui("Can also be continued on other iPads")} (Max, sync source and fleet key required) other iPads can pick the process up. The pause screen says which applies: {ui("Also available on the other iPads under “Continue document”.")}, {ui("Will be made available to the other iPads as soon as the sync folder is reachable.")} or {ui("Only on this iPad — the sync folder or fleet key is missing for other iPads.")}</li>
<li>After the pause point there is no {ui("Back")} into the first phase.</li>
<li>Whoever opens the process takes it over; the other iPads give up their copy. The sync runs roughly once a minute, there is no real-time lock.</li>
</ul>

<h3>Sending an interim result</h3>
<p>If head office should already have a PDF after phase 1, place a Merge and a Send block <em>before</em> the pause point and enable {ui("Send previous shipments now as an interim result")} on the pause point. If phase 2 sends the same document (same document name, same destination, same extension) again, it replaces the interim result, provided the destination is set to {ui("Overwrite")}, which is the default. The file name then applies to the whole run, also after the pause point.</p>

<h3>Add continuation with pause point</h3>
<p>In the PDF form block, the {ui("Building block actions")} menu has {ui("Add continuation with pause point")}. It creates a pause point (titled {ui("Waiting to resume")}) followed by a copy of the form. When first opened, the copy takes over entries, signatures and photos of the first form, so the workshop keeps filling in the same record.</p>

<h3>What the person sees</h3>
<p>Phase 1: enter plate and mileage, fill in the record, damage question; on “Yes” four photos in fixed order (with fixed positions all are mandatory; only the last photo can be deleted). Then {ui("Saved")}. Phase 2: open the process under {ui("Continue document")} (enter the admin PIN if that option is set), workshop signature, end.</p>
<h3>What arrives where</h3>
<p><code>Handovers/2026/XY-AB 123_Return_2026-12-10.pdf</code>. If an inserted value contains characters such as <code>/</code>, the app replaces them with “-”.</p>
<h3>Variants</h3>
<ul><li>Two checks: a “Condition” checklist at handover and the same at return; detect deviations with If/Else.</li><li>If someone leaves the resumed process with {ui("Back")} on the first screen, nothing is sent and the process stays open. It is deleted by long-pressing the tile under {ui("Continue document")} and choosing {ui("Delete run")}.</li></ul>

<h2 id="visitors">3 Multilingual visitor registration</h2>
<p><strong>Purpose.</strong> Visitors register on the reception iPad in their own language, confirm the safety notes and sign. Reception receives a PDF.</p>
<p><strong>Template.</strong> Corresponds to the template {ui("Visitor registration (multilingual)")}. Delivery destinations are left out, as in every template.</p>
<table>
<tr><th>No.</th><th>Block</th><th>Key settings</th><th>Variable / document</th></tr>
<tr><td>1</td><td>Selection “Language”</td><td>Options Deutsch, English, Türkçe with flags; {ui("Use as language of the process")}</td><td><code>Language</code></td></tr>
<tr><td>2</td><td>Input</td><td>Name (required), Company, Host (required)</td><td><code>Name</code>, <code>Company</code>, <code>Host</code></td></tr>
<tr><td>3</td><td>About “Safety notes”</td><td>Appearance {ui("Warning")}, {ui("Require confirmation")}</td><td></td></tr>
<tr><td>4</td><td>Signature</td><td>Document “Signature”</td><td><code>Signed</code></td></tr>
<tr><td>5</td><td>Create report “Visitor badge”</td><td>Heading “Visitor: {{var:Name}}”; introduction “{{var:Company}} · Host: {{var:Host}}”; values Name, Company, Host, Signed</td><td>Document <code>Visitor badge</code></td></tr>
<tr><td>6</td><td>Merge</td><td>Visitor badge + signature → “Visitor registration”</td><td></td></tr>
<tr><td>7</td><td>Send</td><td>e.g. folder <code>Visitors/{{yyyy-MM}}</code>, file <code>{{var:Name}}_{{yyyy-MM-dd_HHmmss}}.pdf</code></td><td></td></tr>
<tr><td>8</td><td>End</td><td>Reset after 10 s</td><td></td></tr>
</table>

<h3>How multilingual works</h3>
<ul>
<li>In the editor choose the base language under {ui("Texts written in")} and add translations. Each answer of the language selection has a language code (field {ui("Language code, e.g. en")}). The template uses de, en and tr. {ui("All texts translated")} shows when nothing is missing.</li>
<li>The language screen itself is shown in the base language, because the choice has not been made yet. Write its title in several languages (“Sprache / Language / Dil”).</li>
<li>Variable and document names are not translated, only visible texts (titles, labels, choice texts, notes).</li>
<li>The app's own texts ({ui("Next")}, {ui("I have read and understood the information.")}) switch only for German and English, the languages of the app. If someone picks Turkish, these stay in the kiosk language. Under {ui("Require confirmation")} write your own confirmation text ({ui("Confirmation text — empty = default text")}).</li>
<li>Arabic, Hebrew, Persian, Urdu and others are laid out right to left.</li>
</ul>
<h3>What arrives where</h3>
<p><code>Visitors/2026-12/Erika Muster_2026-12-10_093015.pdf</code>: a badge page with a date line and the values, then the signature page (statement, signature, “role · date”). If “Company” is empty, the introduction starts with “ · ”. Use your own introduction without the company if needed.</p>
<p>A time in the file name prevents collisions: two visitors with the same name on one day would otherwise overwrite each other (default {ui("Overwrite")}).</p>
<h3>Variants</h3>
<ul>
<li><strong>Privacy notice:</strong> in the {ui("Workflow settings")} under {ui("Show privacy notice")}. The kiosk shows it at the start of each new process.</li>
<li><strong>Copy to the host:</strong> an input field “Host e-mail” and, in the Send block under {ui("Additional recipients as blind copy (BCC) — optional")}, <code>{{var:HostMail}}</code>. The addresses go to e-mail destinations. The app splits at commas, semicolons and spaces and keeps only entries containing “@” and “.”.</li>
<li><strong>Waiting time:</strong> set {ui("Next")} after n s on the About block (0 to 300 s in steps of 5) so notes are not tapped away.</li>
<li>Arrival and departure with times: see the page <a href="attendance.html">Attendance</a>.</li>
</ul>

<h2 id="instruction">4 Safety instruction with quiz</h2>
<p><strong>Purpose.</strong> Staff read an instruction, answer a quiz and sign. Anyone who fails reads it again. After three unsuccessful passes the flow aborts.</p>
<p><strong>Template.</strong> Corresponds to the template {ui("Safety instruction with quiz")}.</p>
<table>
<tr><th>No.</th><th>Block</th><th>Key settings</th><th>Variable / document</th></tr>
<tr><td>1</td><td>Input “Participant”</td><td>Field “Name” (required)</td><td><code>Name</code></td></tr>
<tr><td>2</td><td>About “Briefing”</td><td>Require confirmation</td><td></td></tr>
<tr><td>3</td><td>Checklist “Short quiz”</td><td>3 questions with correct answers No/Yes/Yes; {ui("Offer “N/A”")} off; {ui("Quiz (correct answers, pass mark)")} on; {ui("Passed from 3 correct answers")}</td><td><code>Score</code>, <code>Passed</code></td></tr>
<tr><td>4</td><td>If/Else: <code>Passed</code> = Nein</td><td>In the case: About “Unfortunately not passed” → {ui("Back to")} Briefing ({ui("At most 2×")}) → in the path {ui("When no attempts are left")}: End with {ui("Cancel (send nothing)")} and the text “Please contact a member of staff.”</td><td></td></tr>
<tr><td>5</td><td>Signature</td><td>Document “Signature”</td><td><code>Signed</code></td></tr>
<tr><td>6</td><td>Create report “Instruction record”</td><td>Heading “Instruction record {{var:Name}}”; values Name, Score, Signed; image document Signature</td><td>Document <code>Instruction record</code></td></tr>
<tr><td>7</td><td>Send / End</td><td>Document “Instruction record”</td><td></td></tr>
</table>
<h3>How the quiz scores</h3>
<ul>
<li>The answers are stored as “Ja” / “Nein” / “entfällt”, independent of language. Each question can store its answer in a variable of its own. <code>Score</code> counts the questions whose answer equals the stored correct one.</li>
<li>Passed = score ≥ {ui("Passed from n correct answers")}. “Ja” or “Nein” is stored.</li>
<li>The person is not shown which answer was right or wrong.</li>
<li>Without quiz mode a checklist counts as passed when there is no “No” (defects = 0).</li>
<li>On “No” a comment field appears, required ({ui("Comment (required)")}) or optional ({ui("Comment (optional)")}), depending on {ui("Require a comment on “No”")}.</li>
</ul>
<h3>Retries count</h3>
<p>{ui("Back to")} with {ui("At most 2×")} gives <strong>three passes in total</strong>. {ui("Any number of times")} (0) removes the limit. After that the path {ui("When no attempts are left")} runs. Here it is an End block with {ui("Cancel (send nothing)")}: nothing is sent, the end screen shows {ui("Process ended")} and the text of the End block.</p>
<h3>What arrives where</h3>
<p>On success one “Instruction record” PDF with heading, date, name, score and the signature as an image. On abort, nothing.</p>
<h3>Variants</h3>
<ul>
<li><strong>Record failures:</strong> in the path {ui("When no attempts are left")}, before the End block, insert a report plus Send with {ui("Send immediately")}. Immediate shipments are still delivered on abort.</li>
<li><strong>Pass mark 2 of 3</strong> or no retry: adjust {ui("Passed from n correct answers")} or the {ui("Back to")} block.</li>
<li><strong>Minimum reading time:</strong> set {ui("Next")} after n s on the About block.</li>
<li><strong>Group instruction:</strong> a Repeat block (name per participant, signature per pass), a table in the report, signatures as images.</li>
</ul>

<h2 id="damage">5 Damage and accident report with a path per answer</h2>
<p><strong>Purpose.</strong> Someone reports property damage, personal injury or a near miss. For personal injury, first-aid notes appear first.</p>
<p><strong>Template.</strong> Corresponds to the template {ui("Damage and accident report")}. Delivery destinations are left out, as in every template.</p>
<table>
<tr><th>No.</th><th>Block</th><th>Key settings</th><th>Variable / document</th></tr>
<tr><td>1</td><td>Selection “What happened?”</td><td>Property damage, Personal injury, Near miss; {ui("Separate path per answer")}</td><td><code>Type</code></td></tr>
<tr><td>2</td><td>Personal injury path: About “First aid”</td><td>Appearance {ui("Emergency")} (red tint), confirmation; text with emergency number “Tel. 112 / internal 222”</td><td></td></tr>
<tr><td>3</td><td>Input</td><td>Location, Description (required), “Your name” (optional)</td><td><code>Location</code>, <code>Description</code></td></tr>
<tr><td>4</td><td>Photos</td><td>Document “Photos”, required, at least 1, at most 10</td><td>Document <code>Photos</code></td></tr>
<tr><td>5</td><td>Create report “Report”</td><td>Heading “Report: {{var:Type}}”; nothing selected under {ui("Values")} = all captured values; image document Photos</td><td>Document <code>Report</code></td></tr>
<tr><td>6</td><td>Send / End</td><td>End “Thank you for your report.”</td><td></td></tr>
</table>
<h3>How paths work</h3>
<p>Each answer can have its own path. Paths rejoin automatically afterwards; you draw no return connection. Answers with no blocks in their path simply continue (property damage, near miss).</p>
<h3>Notes</h3>
<ul>
<li>{ui("Stored value (empty = answer text)")} is empty in the template. The app then stores the answer text in the app language at the time of creation. If you later want to branch with “If Type = Personal injury”, enter fixed stored values.</li>
<li>In the report the row for <code>Type</code> is labelled like the title of the selection (“What happened?”). Empty values are omitted. Images are laid out in two columns and captioned with the document name (“Photos”); they are numbered only when there are several documents of the same name (e.g. from {ui("Repeat")}).</li>
<li>Photos are required in the template. For optional photos, turn {ui("Required")} off on the block (the minimum cannot be set below 1). {ui("Next")} without a photo then creates no document and the report has no images.</li>
</ul>
<h3>What arrives where</h3>
<p>One “Report” PDF (A4: date line, values, photos). Default name <code>{{workflowName}}_{{stepName}}_{{yyyy-MM-dd_HHmmss}}.pdf</code>, With the template name that gives <code>Damage and accident report_Report_2026-12-10_101502.pdf</code>.</p>
<h3>Variants</h3>
<ul>
<li><strong>Alarm mail on personal injury:</strong> in the personal-injury path add a Send block without a document (e-mail only; subject and text from the destination or connection, e.g. “Personal injury: {{var:Location}}”) and switch on {ui("Send immediately")}. {ui("Back")} and {ui("Cancel")} do not undo immediate shipments.</li>
<li><strong>Answers from a data list:</strong> the selection can take its answers from a data list ({ui("Choice list")}, {ui("Data list")}, {ui("Column of the answers")}).</li>
</ul>

<h2 id="loan">6 Device loan with a lookup in a data list</h2>
<p><strong>Purpose.</strong> A device is scanned by barcode; the list supplies description, location and inspection date. Blocked or overdue devices are turned away. Otherwise the person enters their name and loan period, the return date is calculated, and a signed receipt is created.</p>
<p><strong>Template.</strong> None. You build this flow from blocks. (Instead of the report, a PDF can also be filled with {ui("Fill template")}.)</p>

<h3>Preparation: the list</h3>
<p>In the flow editor tap {ui("Data lists")} in the bar at the top and create a list with {ui("Import CSV")}. The list is named after the file, here <code>Geraete.csv</code> → <code>Geraete</code>. Content, for example:</p>
<pre>Geraetenummer;Bezeichnung;Standort;Pruefdatum;Gesperrt
GER-0427;Notebook Muster 14;Medienzentrum;31.03.2027;Nein
GER-0428;Beamer Muster;Medienzentrum;15.11.2026;Nein
GER-0429;Kamera Muster;Büro;30.06.2027;Ja</pre>
<p>The app detects the separator (“;”, “,” or tab) and the encoding (UTF-8 or Windows-1252) itself. The first row holds the column names. Flows never <em>write</em> CSV lists; only import and sync do.</p>

<table>
<tr><th>No.</th><th>Block</th><th>Key settings</th><th>Variable / document</th></tr>
<tr><td>1</td><td>Scan code</td><td>Variable for the code; manual entry ({ui("Or enter the code manually")}) possible</td><td><code>Geraetecode</code></td></tr>
<tr><td>2</td><td>Look up</td><td>Source {ui("Data list (CSV)")}, {ui("Data list")} <code>Geraete</code>; {ui("Search in column")} <code>Geraetenummer</code>; {ui("Value to look up")} <code>{{var:Geraetecode}}</code>; {ui("Result")} {ui("First matching row")}; {ui("Variable prefix")} <code>Geraet</code></td><td><code>Geraet.Bezeichnung</code>, <code>Geraet.Standort</code>, <code>Geraet.Pruefdatum</code>, <code>Geraet.Gesperrt</code></td></tr>
<tr><td>3a</td><td>Path {ui("Not found")}</td><td>About “Unknown device” → {ui("Back to")} step 1 ({ui("At most 3×")}, so four attempts in total), in the path {ui("When no attempts are left")} an End block with {ui("Cancel (send nothing)")}</td><td></td></tr>
<tr><td>3b</td><td>Path {ui("Found")}: Calculate {ui("Days between two dates")}</td><td>{ui("Date")} = <code>{{dd.MM.yyyy}}</code> (today), {ui("End date")} = <code>{{var:Geraet.Pruefdatum}}</code></td><td><code>DaysToInspection</code></td></tr>
<tr><td>4</td><td>If/Else (combination {ui("Any one is enough")})</td><td>Conditions: <code>Geraet.Gesperrt</code> equals “Ja”; <code>DaysToInspection</code> less than 0; <code>DaysToInspection</code> is empty → About “Not available” and End block with {ui("Cancel (send nothing)")}</td><td></td></tr>
<tr><td>5</td><td>Input “Borrower”</td><td>Last name, first name, class/department, loan period in days (number)</td><td><code>LastName</code>, <code>LoanDays</code> …</td></tr>
<tr><td>6</td><td>Calculate {ui("Date plus days")}</td><td>{ui("Date")} <code>{{dd.MM.yyyy}}</code>, {ui("Days")} <code>{{var:LoanDays}}</code></td><td><code>ReturnDate</code></td></tr>
<tr><td>7</td><td>Signature</td><td>Statement e.g. “I borrow {{var:Geraet.Bezeichnung}} until {{var:ReturnDate}}.”</td><td>Document <code>Signature</code></td></tr>
<tr><td>8</td><td>Create report “Loan receipt”</td><td>Values device, borrower, return date; image document Signature</td><td>Document <code>Loan receipt</code></td></tr>
<tr><td>9</td><td>Send</td><td>Folder <code>Ausleihe/{{yyyy-MM}}</code>, file <code>{{var:Geraetecode}}_{{yyyy-MM-dd_HHmmss}}.pdf</code></td><td></td></tr>
<tr><td>10</td><td>End</td><td>Text “Please return by {{var:ReturnDate}}.”</td><td></td></tr>
</table>

<h3>Look up in detail</h3>
<details><summary>Rules for hits and misses</summary>
<ul>
<li>The comparison ignores case and surrounding spaces.</li>
<li>An <strong>empty search value</strong> never finds anything; a <strong>missing list</strong> counts as “not found”.</li>
<li>On “not found” the flow clears the result variables of the columns that were known when the block was set up, so nothing is left over from the previous device.</li>
<li>Result variables are named <code>Prefix.Column</code>. Without your own prefix the list name is used.</li>
<li>{ui("All matching rows (table)")} yields a table for Positions, Report or Repeat.</li>
<li>Source {ui("SharePoint list (online)")} (Max) is read fresh when reached. If it is unreachable, {ui("List not reachable")} appears with {ui("Continue without list")} (treated like not found).</li>
</ul>
</details>
<h3>Calculate in detail</h3>
<ul>
<li>{ui("Days between two dates")}: {ui("End date")} <em>minus</em> {ui("Date")}. If the end date is before the date, the result is negative.</li>
<li>Date formats: <code>yyyy-MM-dd</code> and <code>dd.MM.yyyy</code> (also <code>d.M.yyyy</code>). {ui("Date plus days")} returns the result as <code>yyyy-MM-dd</code> if the start date was written that way, otherwise as <code>dd.MM.yyyy</code>. If a value cannot be calculated (e.g. no valid date), the result variable stays empty.</li>
<li>“Greater/less than” comparisons are false when the values are not comparable. An <em>empty</em> inspection date would therefore not be “less than 0”, which is why the third condition “is empty” is included.</li>
</ul>
<h3>What the person sees</h3>
<p>Scan the barcode or type it in. For an unknown device: notice and a new entry (after the third repetition the flow cancels). Otherwise enter name and loan period, sign, and the end screen shows the return date.</p>
<h3>What arrives where</h3>
<p><code>Ausleihe/2026-12/GER-0427_2026-12-10_143015.pdf</code> with device, borrower, return date and signature.</p>
<h3>Limits and variants</h3>
<ul>
<li>A CSV list is read-only and has no “who has the device” state. If a device should count as lent afterwards, use a SharePoint list: in the Send block {ui("Write SharePoint list row")}, {ui("Update existing row")} (key column), {ui("Send immediately")}. The column mapping applies to the whole workflow ({ui("Set list and columns")}). Exporting to a SharePoint list requires Pro, looking up an online list requires Max.</li>
<li><strong>Return:</strong> in the same or a second flow: a Selection “Loan / Return” with {ui("Separate path per answer")}; on return a “Condition” checklist and a report.</li>
</ul>

<h2 id="good-to-know">Good to know</h2>
<ul>
<li><strong>Documents before {ui("Send")}:</strong> when the flow reaches {ui("Send")}, names and paths are frozen. A document that does not exist yet is not sent. The editor warns about documents created too late and about variables that only get a value further down.</li>
<li><strong>Merge</strong> skips missing sources. A skipped photo document therefore causes no error.</li>
<li><strong>Cancelling:</strong> with an End block set to {ui("Cancel (send nothing)")} nothing is sent (except what {ui("Send immediately")} already queued). If someone leaves a fresh process with {ui("Back")}, the app asks {ui("Discard entries?")} and the process is deleted afterwards.</li>
<li><strong>File names:</strong> in inserted variable values the characters <code>/ \\ : * ? &quot; &lt; &gt; | # % &amp; {{ }}</code> and line breaks are replaced by “-”. Identical names overwrite each other (default {ui("Overwrite")}).</li>
<li><strong>End screen:</strong> {ui("Thank you!")} (or {ui("Process ended")} on abort), then reset after the set time (0 = 5 s). {ui("Your documents are being submitted.")} appears only if something was sent and the iPad is online. Otherwise it says {ui("Your documents have been saved and will be transferred once the server is reachable again.")}</li>
</ul>
"""

PAGE = {
    "order": 31,
    "slug": {"de": "beispiele.html", "en": "examples.html"},
    "de": {"nav": "Beispiel-Abläufe", "title": "Beispiel-Abläufe",
           "desc": "Sechs Abläufe von A bis Z zum Nachbauen: Wareneingang, Fahrzeugübergabe, Besucheranmeldung, Unterweisung mit Quiz, Schadensmeldung und Geräteausleihe.",
           "body": DE},
    "en": {"nav": "Example flows", "title": "Example flows",
           "desc": "Six flows from start to finish to rebuild: goods receipt, vehicle handover, visitor registration, safety instruction with quiz, damage report and device loan.",
           "body": EN},
}
