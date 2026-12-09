"""Hilfsfunktionen für die Seiteninhalte (kein PAGE-Dict, wird von build.py übersprungen)."""
import html as _html

_DIR = {"de": "bilder", "en": "images"}


def fig(lang, name, alt, cap="", kind="device"):
    """Bild mit Bildunterschrift. kind: device (ganzer iPad-Bildschirm), wide (Querformat), crop (Ausschnitt), sheet (Dialog), web (Browser)."""
    cls = {"device": "device", "wide": "device wide", "crop": "crop", "sheet": "crop sheet", "web": "web"}[kind]
    capt = f"<figcaption>{cap}</figcaption>" if cap else ""
    return (f'<figure class="{cls}"><img src="{_DIR[lang]}/{name}.webp" alt="{_html.escape(alt)}" loading="lazy">'
            f"{capt}</figure>")


def ui(text):
    """Beschriftung aus der App hervorheben."""
    return f'<span class="ui">{text}</span>'
