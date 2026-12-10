"""Welche Rohscreenshots wie in die Hilfe kommen.

Schlüssel = Bildname in den Seiten (fig(..., "<name>", ...)). Rohbilder liegen in <raw>/<de|en>/<raw-name>.png,
Intune-Bilder in <raw>/intune/<de|en>/... (dir="intune/de" usw. über src).
Optionen: raw (anderer Rohname), crop (x0,y0,x1,y1 in Pixeln, oder {"de": …, "en": …}), statusbar ("auto"|"keep"), redact (Rechtecke nach dem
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
    # Neu 2026-12-10 (Stand 1.1.3)
    "workflow-neu": {"crop": (640, 0, 2048, 1820)},
    "formulare-feldtypen": {"crop": {"de": (0, 315, 2048, 2285), "en": (0, 356, 2048, 2325)}},
    "formulare-markierung": {},
    "ablauf-vorlagen": {"crop": (444, 705, 1604, 2030), "width": 760},
    "ablauf-bausteine": {"crop": (444, 705, 1604, 2030), "width": 760},
    "ablauf-nachschlagen": {"crop": (0, 0, 2048, 1480)},
    "ablauf-nachschlagen-canvas": {"crop": (0, 230, 2048, 1300)},
    "variablen-menue": {"crop": (0, 0, 2048, 2120)},
    "variablen-eingabe": {"crop": (0, 0, 2048, 1200)},
    "datenlisten": {"crop": (0, 0, 2048, 600)},
    "datenliste-vorschau": {"crop": (0, 0, 1400, 680), "width": 760},
    "anwesenheit-ankommen": {"crop": (444, 705, 1604, 2030), "width": 760},
    "verbindung-neu": {"crop": (640, 0, 2048, 1720)},
    "verbindung-anmeldung": {"crop": (640, 0, 2048, 2000)},
    "verbindung-sharepoint": {"crop": (640, 0, 2048, 1560)},
    "zustellziel": {"crop": (0, 0, 2048, 1360)},
    # Einstellungen, Lizenz
    "einstellungen": {},
    "lizenz": {},
    # Intune (Browser-Screenshots, nachträglich geschwärzt)
    "intune-app": {"dir": "intune/{lang}", "crop": (590, 40, 1440, 262)},
    "intune-designer": {"dir": "intune/{lang}", "crop": (232, 40, 1012, 678)},
    "intune-kiosk": {"dir": "intune/{lang}", "crop": (232, 40, 1012, 678)},
}
