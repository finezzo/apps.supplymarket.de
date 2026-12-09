#!/usr/bin/env python3
"""Baut die FormsAutomator-Hilfe (DE: formsautomator/hilfe/, EN: formsautomator/help/).

Quelle: pages/*.py (je Seite ein PAGE-Dict mit de/en). Bilder: shots.py beschreibt, welcher Rohscreenshot
(aus dem Simulator bzw. Intune) wie zugeschnitten wird; build.py erzeugt daraus WebP-Dateien.

Aufruf (aus diesem Ordner):  /usr/bin/python3 build.py [--raw <ordner-mit-de/en/intune>] [--no-images]
Der Ordner _src wird von GitHub Pages nicht veröffentlicht (Jekyll lässt Unterstrich-Ordner weg).
"""
import argparse, datetime, html, importlib.util, json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
SITE = HERE.parent.parent                       # Repo-Wurzel apps.supplymarket.de
FA = SITE / "formsautomator"
BASE = "https://apps.supplymarket.de/formsautomator"
OUT = {"de": FA / "hilfe", "en": FA / "help"}
IMG_DIR = {"de": "bilder", "en": "images"}
TODAY = datetime.date.today().isoformat()

UI = {
    "de": dict(home="Hilfe", back="← FormsAutomator", other="English version", other_lang="en",
               toc="Auf dieser Seite", all_pages="Alle Hilfeseiten", app="Im App Store ansehen",
               imprint="Impressum", privacy="Datenschutz", eula="EULA", updated="Stand",
               footer_note="Angaben ohne Gewähr; maßgeblich ist die jeweils aktuelle App-Version. "
                           "„Microsoft 365“, „Intune“, „SharePoint“ und „Entra“ sind Marken der Microsoft Corporation, "
                           "„iPad“ und „App Store“ Marken von Apple Inc.",
               locale="de_DE", alt_locale="en_US"),
    "en": dict(home="Help", back="← FormsAutomator", other="Deutsche Version", other_lang="de",
               toc="On this page", all_pages="All help pages", app="View on the App Store",
               imprint="Legal notice", privacy="Privacy", eula="EULA", updated="Updated",
               footer_note="No warranty; the current app version is authoritative. "
                           "“Microsoft 365”, “Intune”, “SharePoint” and “Entra” are trademarks of Microsoft Corporation, "
                           "“iPad” and “App Store” are trademarks of Apple Inc.",
               locale="en_US", alt_locale="de_DE"),
}

CSS = """
  :root { --accent: #14a06e; --ink: #1c2b26; --muted: #5b6b65; --line: #e3eae7; --soft: #eef6f2; }
  * { box-sizing: border-box; }
  body { margin: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
         color: var(--ink); background: #fafcfb; line-height: 1.65; }
  main { max-width: 760px; margin: 0 auto; padding: 40px 24px 64px; }
  h1 { font-size: 1.75rem; line-height: 1.25; margin: 0 0 10px; }
  h2 { font-size: 1.25rem; margin: 40px 0 10px; scroll-margin-top: 16px; }
  h3 { font-size: 1.05rem; margin: 26px 0 8px; }
  p, li { margin: 0 0 12px; }
  ul, ol { padding-left: 22px; }
  li > ul, li > ol { margin-top: 8px; }
  a { color: var(--accent); }
  .top { display: flex; justify-content: space-between; align-items: baseline; gap: 16px; margin-bottom: 22px; flex-wrap: wrap; }
  .top a { text-decoration: none; font-weight: 600; }
  .top .lang { color: var(--muted); font-weight: 400; font-size: .9rem; }
  .crumb { color: var(--muted); font-size: .9rem; }
  .lead { font-size: 1.08rem; color: #33443e; }
  .meta { color: var(--muted); font-size: .85rem; margin: 0 0 22px; }
  .toc { background: #fff; border: 1px solid var(--line); border-radius: 10px; padding: 12px 18px; margin: 18px 0 8px; font-size: .95rem; }
  .toc strong { display: block; margin-bottom: 4px; }
  .toc ol { margin: 0; padding-left: 20px; } .toc li { margin: 2px 0; }
  .box { background: var(--soft); border-left: 4px solid var(--accent); padding: 12px 16px; border-radius: 6px; margin: 18px 0; }
  .box.warn { background: #fff6e8; border-left-color: #e08a00; }
  .box p:last-child, .box ul:last-child { margin-bottom: 0; }
  table { border-collapse: collapse; width: 100%; margin: 12px 0 20px; font-size: .93rem; display: block; overflow-x: auto; }
  th, td { text-align: left; padding: 7px 10px; border-bottom: 1px solid var(--line); vertical-align: top; }
  th { background: #eef3f1; }
  code { background: #eef3f1; padding: 1px 5px; border-radius: 4px; font-size: .88em; word-break: break-word; }
  pre { background: #1f2a26; color: #e8f1ed; padding: 14px 16px; border-radius: 8px; overflow-x: auto; font-size: .82rem; line-height: 1.5; }
  pre code { background: none; padding: 0; color: inherit; word-break: normal; }
  .ui { font-weight: 600; }
  kbd { border: 1px solid #c9d3cf; border-bottom-width: 2px; border-radius: 4px; padding: 0 5px; font-size: .85em; background: #fff; }
  figure { margin: 18px 0 24px; text-align: center; }
  figure img { max-width: 100%; height: auto; }
  figure.device img { width: 420px; background: #0b0b0d; padding: 12px; border-radius: 26px;
                      box-shadow: 0 10px 28px rgba(20,160,110,.16), 0 2px 8px rgba(0,0,0,.12); }
  figure.device.wide img { width: 560px; }
  figure.crop img, figure.web img { border: 1px solid var(--line); border-radius: 10px; box-shadow: 0 4px 14px rgba(0,0,0,.06); }
  figure.sheet img { width: 440px; border-radius: 22px; }
  td:first-child code { white-space: nowrap; }
  figcaption { margin-top: 8px; font-size: .86rem; color: var(--muted); }
  .cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 14px; margin: 18px 0 8px; }
  .card { display: block; background: #fff; border: 1px solid var(--line); border-radius: 12px; padding: 14px 16px;
          text-decoration: none; color: var(--ink); }
  .card:hover { border-color: var(--accent); }
  .card b { display: block; color: var(--accent); margin-bottom: 4px; }
  .card span { font-size: .9rem; color: var(--muted); }
  .steps { counter-reset: s; list-style: none; padding-left: 0; }
  .steps > li { counter-increment: s; position: relative; padding-left: 38px; }
  .steps > li::before { content: counter(s); position: absolute; left: 0; top: 1px; width: 26px; height: 26px; border-radius: 13px;
                        background: var(--accent); color: #fff; font-size: .85rem; font-weight: 700; text-align: center; line-height: 26px; }
  details { background: #fff; border: 1px solid var(--line); border-radius: 10px; padding: 10px 16px; margin: 10px 0; }
  details summary { cursor: pointer; font-weight: 600; }
  details[open] summary { margin-bottom: 8px; }
  .cta { display: inline-block; background: var(--accent); color: #fff; padding: 10px 18px; border-radius: 10px; font-weight: 600; text-decoration: none; }
  .pager { display: flex; justify-content: space-between; gap: 12px; margin-top: 40px; font-weight: 600; }
  .pager a { text-decoration: none; }
  footer { margin-top: 40px; padding-top: 16px; border-top: 1px solid var(--line); color: var(--muted); font-size: .84rem; }
  footer ul { list-style: none; padding: 0; columns: 2; margin: 8px 0 14px; } footer li { margin: 2px 0; }
  @media (max-width: 520px) { footer ul { columns: 1; } figure.device img { width: 100%; padding: 8px; border-radius: 18px; } }
"""


def load_pages():
    pages = []
    sys.path.insert(0, str(HERE / "pages"))
    for f in sorted((HERE / "pages").glob("*.py")):
        if f.stem == "common":
            continue
        spec = importlib.util.spec_from_file_location(f.stem, f)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        pages.append(mod.PAGE)
    pages.sort(key=lambda p: p["order"])
    return pages


def slugify(text):
    t = re.sub(r"<[^>]+>", "", text).lower()
    t = t.replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("ß", "ss")
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def add_ids_and_toc(body, lang):
    """h2 bekommen ids (falls keine angegeben); liefert (body, toc_html)."""
    items = []
    def repl(m):
        attrs, inner = m.group(1), m.group(2)
        mid = re.search(r'id="([^"]+)"', attrs)
        hid = mid.group(1) if mid else slugify(inner)
        items.append((hid, re.sub(r"<[^>]+>", "", inner)))
        return f'<h2 id="{hid}"{"" if mid else attrs}>{inner}</h2>' if not mid else m.group(0)
    body = re.sub(r"<h2([^>]*)>(.*?)</h2>", repl, body)
    if len(items) < 3:
        return body, ""
    lis = "".join(f'<li><a href="#{i}">{html.escape(t)}</a></li>' for i, t in items)
    return body, f'<nav class="toc"><strong>{UI[lang]["toc"]}</strong><ol>{lis}</ol></nav>'


def render(page, lang, pages):
    ui = UI[lang]; other = ui["other_lang"]
    p = page[lang]; po = page[other]
    url = f"{BASE}/{OUT[lang].name}/{page['slug'][lang]}"
    url_other = f"{BASE}/{OUT[other].name}/{page['slug'][other]}"
    url_de = url if lang == "de" else url_other
    url_en = url if lang == "en" else url_other
    href_self = page["slug"][lang] or "./"
    body, toc = add_ids_and_toc(p["body"], lang)
    is_index = page["slug"][lang] == ""
    idx = pages.index(page)
    prev_p = pages[idx - 1] if idx > 0 else None
    next_p = pages[idx + 1] if idx + 1 < len(pages) else None
    def link(pg):
        return pg["slug"][lang] or "./"
    pager = ""
    if not is_index:
        left = f'<a href="{link(prev_p)}">← {html.escape(prev_p[lang]["nav"])}</a>' if prev_p else "<span></span>"
        right = f'<a href="{link(next_p)}">{html.escape(next_p[lang]["nav"])} →</a>' if next_p else "<span></span>"
        pager = f'<nav class="pager">{left}{right}</nav>'
    footer_links = "".join(f'<li><a href="{link(pg)}">{html.escape(pg[lang]["nav"])}</a></li>' for pg in pages)
    ld = {
        "@context": "https://schema.org", "@type": "TechArticle" if not is_index else "WebPage",
        "headline": p["title"], "description": p["desc"], "url": url, "inLanguage": lang,
        "dateModified": TODAY, "author": {"@type": "Person", "name": "Nils Goldkuhle"},
        "about": {"@type": "SoftwareApplication", "name": "FormsAutomator", "operatingSystem": "iPadOS",
                  "applicationCategory": "BusinessApplication", "url": "https://apps.apple.com/app/id6787531859"},
    }
    crumb = "" if is_index else f'<div class="crumb"><a href="./">{ui["home"]}</a> › {html.escape(p["nav"])}</div>'
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(p["title"])} — FormsAutomator</title>
<meta name="description" content="{html.escape(p["desc"])}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="de" href="{url_de}">
<link rel="alternate" hreflang="en" href="{url_en}">
<link rel="alternate" hreflang="x-default" href="{url_en}">
<link rel="icon" type="image/png" href="../icon.png">
<meta property="og:type" content="article">
<meta property="og:locale" content="{ui["locale"]}">
<meta property="og:locale:alternate" content="{ui["alt_locale"]}">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{html.escape(p["title"])} — FormsAutomator">
<meta property="og:description" content="{html.escape(p["desc"])}">
<meta name="apple-itunes-app" content="app-id=6787531859">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
</script>
<style>{CSS}</style>
</head>
<body>
<main>
  <nav class="top">
    <a href="../">{ui["back"]}</a>
    <a class="lang" href="../{OUT[other].name}/{page["slug"][other] or ""}" hreflang="{other}" lang="{other}">{ui["other"]}</a>
  </nav>
  {crumb}
  <h1>{p["title"]}</h1>
  <p class="meta">{ui["updated"]}: {datetime.date.today().strftime("%d.%m.%Y" if lang == "de" else "%B %-d, %Y")} · FormsAutomator 1.1</p>
  {p.get("lead", "")}
  {toc}
{body}
  {pager}
  <footer>
    <strong>{ui["all_pages"]}</strong>
    <ul>{footer_links}</ul>
    <p><a class="cta" href="https://apps.apple.com/app/id6787531859">{ui["app"]}</a></p>
    {ui["footer_note"]}<br>
    <a href="../../impressum.html">{ui["imprint"]}</a> · <a href="../privacy.html">{ui["privacy"]}</a> · <a href="../eula.html">{ui["eula"]}</a> ·
    <a href="mailto:nils@supplymarket.de">nils@supplymarket.de</a>
  </footer>
</main>
</body>
</html>
"""


def build_images(raw_root, only=None):
    from PIL import Image
    spec = importlib.util.spec_from_file_location("shots", HERE / "shots.py")
    shots = importlib.util.module_from_spec(spec); spec.loader.exec_module(shots)
    made = 0
    for name, s in shots.SHOTS.items():
        if only and name not in only:
            continue
        for lang in ("de", "en"):
            src_name = s.get("src", {}).get(lang, s.get("raw", name))
            src_dir = s.get("dir", "{lang}").format(lang=lang)
            src = pathlib.Path(raw_root) / src_dir / f"{src_name}.png"
            if not src.exists():
                print(f"  fehlt: {src}")
                continue
            im = Image.open(src).convert("RGB")
            crop = s.get("crop")
            if crop:
                im = im.crop(tuple(crop))
            elif s.get("statusbar", "auto") == "auto" and im.size == (2048, 2732):
                # Statusleiste sichtbar? (dunkle Pixel oben rechts = Akku/WLAN) → 48 px abschneiden
                box = im.crop((1880, 8, 2040, 40)).convert("L")
                if sum(1 for v in box.getdata() if v < 90) > 40:
                    im = im.crop((0, 48, im.width, im.height))
            for r in s.get("redact", []):          # (x0,y0,x1,y1) in Koordinaten NACH dem Zuschnitt
                from PIL import ImageDraw
                ImageDraw.Draw(im).rectangle(tuple(r), fill=s.get("redact_fill", (225, 228, 230)))
            width = s.get("width", 1000)
            if im.width > width:
                im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
            out = OUT[lang] / IMG_DIR[lang] / f"{name}.webp"
            out.parent.mkdir(parents=True, exist_ok=True)
            im.save(out, "WEBP", quality=82, method=6)
            made += 1
    print(f"Bilder: {made} geschrieben")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", default="/private/tmp/claude-501/s/930039109392/scratchpad/docs/raw")
    ap.add_argument("--no-images", action="store_true")
    ap.add_argument("--only", nargs="*")
    a = ap.parse_args()
    pages = load_pages()
    for lang in ("de", "en"):
        OUT[lang].mkdir(parents=True, exist_ok=True)
        for page in pages:
            fn = page["slug"][lang] or "index.html"
            (OUT[lang] / fn).write_text(render(page, lang, pages), encoding="utf-8")
    print(f"Seiten: {len(pages)} je Sprache")
    if not a.no_images:
        build_images(a.raw, a.only)


if __name__ == "__main__":
    main()
