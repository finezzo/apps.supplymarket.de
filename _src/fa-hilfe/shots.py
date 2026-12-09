"""Welche Rohscreenshots wie in die Hilfe kommen.

Schlüssel = Bildname in den Seiten (fig(..., "<name>", ...)). Rohbilder liegen in <raw>/<de|en>/<raw-name>.png,
Intune-Bilder in <raw>/intune/<de|en>/... (dir="intune/de" usw. über src).
Optionen: raw (anderer Rohname), crop (x0,y0,x1,y1 in Pixeln), statusbar ("auto"|"keep"), redact (Rechtecke nach dem
Zuschnitt), width (Zielbreite, Standard 1000).
"""

SHEET = (444, 739, 1604, 1993)          # zentriertes Formblatt im Hochformat (Assistenten)

SHOTS = {
    # Erste Schritte
    "einrichtung-start": {},
    "assistent-1": {"crop": SHEET, "width": 760},
    "assistent-3": {"crop": SHEET, "width": 760},
    "kiosk-start": {},
    # Formulare
    "formulare-canvas": {"crop": (0, 1050, 2048, 1850)},
    "formulare-kiosk": {},
    "formulare-datenschutz": {},
    # Abläufe
    "ablauf-editor": {},
    "ablauf-kiosk": {},
    "ablauf-testlauf": {},
    # Scannen
    "scan-canvas": {"crop": (0, 1100, 2048, 1750)},
    "scan-zonen": {},
    "scan-abweisung": {},
    # Anwesenheit
    "anwesenheit-station": {},
    "anwesenheit-abmelden": {},
    "anwesenheit-canvas": {},
    # Verbindungen
    "verbindungen": {},
    "warteschlange": {},
    # Flotte
    "flotte-anleitung": {},
    "flotte-qr": {},
    "flotte-mdm-export": {},
    "flotte-geraete": {},
    "flotte-sync": {},
    "flotte-sync-assistent": {"crop": SHEET, "width": 760},
    # Einstellungen, Lizenz
    "einstellungen": {},
    "lizenz": {},
    # Intune (Browser-Screenshots, nachträglich geschwärzt)
    "intune-app": {"dir": "intune/{lang}", "crop": (590, 40, 1440, 262)},
    "intune-designer": {"dir": "intune/{lang}", "crop": (232, 40, 1012, 678)},
    "intune-kiosk": {"dir": "intune/{lang}", "crop": (232, 40, 1012, 678)},
}
