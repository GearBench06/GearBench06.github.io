#!/usr/bin/env python3
"""Gear Bench static site builder.

Usage:  python3 build.py            (writes the site into the repo root)
Config: edit SITE_URL below once the real GitHub Pages URL is known, then rebuild.
Amazon tag: every Amazon link is built from AMAZON_TAG. Change it here and rebuild
(or find/replace WILLTAG-20 across the repo) once Will's real Associates tag is approved.
"""
import re, os, json, html, datetime, shutil, sys
import markdown
from seo_data import SEO, RELATED, START_HERE_GUIDES, ITEMLIST_OVERRIDES

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE_URL = "https://gearbench06.github.io"   # GitHub user site (repo GearBench06.github.io)
AMAZON_TAG = "gearbench03-20"
POLYMAKER_URL = "https://shop.polymaker.com/WILL3DPRINTSIT"
SITE_NAME = "Gear Bench"
TAGLINE = "Honest gear research from a working foreman"
AUTHOR = "Will 3D Prints It"
DISCLOSURE = "As an Amazon Associate I earn from qualifying purchases."
OTHER_AFFILIATES = "This site also earns commissions from other affiliate programs, such as Polymaker, Awin and Impact partners."
CONTACT_PLACEHOLDER = '<a href="mailto:gearbench06@gmail.com">gearbench06@gmail.com</a>'
TODAY = "2026-12-25"
BUILD_DATE = "2027-01-01"   # date of the last site-wide change (used for sitemap lastmod of hub and static pages)

CATEGORIES = [
    ("3d-printing", "3D printing gear & filament", "Beginner 3D printers, filament, dryers and add-ons for Bambu-style printers. Will runs a Bambu Lab X2D."),
    ("tools", "Tools", "Cordless tools, combo kits, hand tools and vehicle power, researched from specs and buyer feedback."),
    ("boat-lake", "Boat & lake gear", "Life jackets, trailer accessories, storage and care for older fiberglass ski boats and a day at the lake."),
    ("work-boots-gear", "Work boots & gear", "Boots, clothing, eye protection and hot- and cold-weather gear for people who work outside."),
]
CAT = {c[0]: c for c in CATEGORIES}
CAT_INTROS = {
    "3d-printing": "Printers, filament, dryers, storage and add-ons, especially for Bambu-style printers. I print on a Bambu Lab X2D with an AMS 2 Pro, so that setup gets a hands-on review. The rest are buying guides built from maker specs, current prices and buyer feedback, covering beginner 3D printers, PLA, PETG, ABS, ASA, TPU and matte filament, filament drying and storage, enclosures and air filters, and printer parts and accessories.",
    "tools": "Cordless tools, hand tools and vehicle and job-site power, researched from specs, independent tests and buyer feedback. You'll find my hands-on review of the Viking jump starter I own, plus guides to DeWalt and Milwaukee impact drivers, combo kits, batteries and chargers, impact socket sets, jump starters, tire inflators, work lights, wire strippers and roadside emergency kits.",
    "boat-lake": "Care and gear for older fiberglass ski boats and a day at the lake. This section has my hands-on review of the Honda EU3000iS inverter generator I own, plus guides to life jackets, ski ropes and dock lines, boat fenders, trailer accessories, ski boat covers, winterizing, battery maintainers and restoring oxidized gelcoat.",
    "work-boots-gear": "Boots, socks and gear for people who work outside on their feet, in every season. Start with my hands-on review of the 5.11 ATAC boots I wear, then see guides to asphalt and paving boots, work pants, work socks, insulated gloves, heated socks and jackets, high-vis rain jackets, safety glasses, summer cooling gear and headlamps for night-shift road work.",
}

CAT_FEATURED = {'3d-printing': [('best-beginner-3d-printers-under-500', 'best beginner 3D printers under $500'), ('best-pla-petg-filament-functional-parts', 'PLA and PETG for functional parts'), ('best-filament-dryers', 'filament dryers')], 'tools': [('dewalt-vs-milwaukee-impact-driver', 'DeWalt vs Milwaukee impact drivers'), ('best-dewalt-milwaukee-combo-kits', 'DeWalt and Milwaukee combo kits'), ('best-heavy-duty-jump-starters', 'heavy-duty jump starters')], 'boat-lake': [('best-life-jackets-for-ski-boat', 'life jackets for a ski boat'), ('best-boat-trailer-accessories', 'boat trailer accessories'), ('restore-oxidized-gelcoat-older-ski-boat', 'restoring oxidized gelcoat')], 'work-boots-gear': [('best-work-boots-asphalt-paving', 'work boots for asphalt and paving'), ('best-safety-glasses-road-construction-work', 'safety glasses'), ('best-cooling-gear-summer-road-work', 'cooling gear for summer road work')]}

HOME_IMG = ("hero-home", "Illustration of a tidy garage workbench with a 3D printer, filament spools, cordless tools and work boots, with a lake and a vintage ski boat in the window")
IMAGES = {
    "best-3d-printer-tool-kits": ("bambu-accessories", "Illustration of an enclosed 3D printer on a workbench with a spool holder, build plate, scraper and printed parts"),
    "best-boat-trailer-tires-bearing-kits": ("ski-rope-dock-lines", "Illustration of a vintage wooden-trim ski boat at a dock on a calm lake with coiled dock lines and a ski rope"),
    "bambu-ams-2-pro-maintenance-drying-ptfe-tubes": ("hero-x2d-ams", "Will's Bambu Lab AMS 2 Pro loaded with four spools of filament on top of his X2D"),
    "best-dewalt-milwaukee-batteries-chargers": ("impact-drivers", "Illustration of two cordless impact drivers on a workbench with a socket set and a bag of screws"),
    "best-3d-printer-enclosures-air-filters-abs-asa": ("bambu-accessories", "Illustration of an enclosed 3D printer on a workbench with a spool holder, build plate, scraper and printed parts"),
    "best-beginner-3d-printers-under-500": ("bambu-accessories", "Illustration of an enclosed 3D printer on a workbench with a spool holder, build plate, scraper and printed parts"),
    "best-boat-trailer-accessories": ("ski-rope-dock-lines", "Illustration of a vintage wooden-trim ski boat at a dock on a calm lake with coiled dock lines and a ski rope"),
    "best-safety-glasses-road-construction-work": ("asphalt-work-boots", "Illustration of a pair of rugged work boots on fresh asphalt with a road roller and traffic cones in the distance"),
    "best-matte-pla-filament": ("pla-petg-filament", "Illustration of a rack of colorful filament spools above a bench of functional 3D printed brackets, a gear and a hook"),
    "best-life-jackets-for-ski-boat": ("ski-rope-dock-lines", "Illustration of a vintage wooden-trim ski boat at a dock on a calm lake with coiled dock lines and a ski rope"),
    "best-cooling-gear-summer-road-work": ("asphalt-work-boots", "Illustration of a pair of rugged work boots on fresh asphalt with a road roller and traffic cones in the distance"),
    "bambu-lab-x2d-nozzle-hotend-build-plate-guide": ("bambu-accessories", "Illustration of an enclosed 3D printer on a workbench with a spool holder, build plate, scraper and printed parts"),
    "511-atac-2-0-8-side-zip": ("511-atac-boots", "Illustration of a pair of tan side-zip work boots on gravel beside an asphalt road with heavy equipment at sunrise"),
    "best-bambu-printer-accessories": ("bambu-accessories", "Illustration of an enclosed 3D printer on a workbench with a spool holder, build plate, scraper and printed parts"),
    "best-filament-dryers": ("filament-dryers", "Illustration of a clear storage box filament dryer holding an orange spool, next to a stack of spools"),
    "best-pla-petg-filament-functional-parts": ("pla-petg-filament", "Illustration of a rack of colorful filament spools above a bench of functional 3D printed brackets, a gear and a hook"),
    "best-wire-strippers": ("wire-strippers", "Illustration of five wire strippers laid out on a wooden board beside coils of red, black, white and green wire"),
    "best-work-boots-asphalt-paving": ("asphalt-work-boots", "Illustration of a pair of rugged work boots on fresh asphalt with a road roller and traffic cones in the distance"),
    "best-work-socks-for-long-shifts": ("work-socks", "Illustration of a stack of folded work socks beside a pair of leather work boots on a wooden bench"),
    "dewalt-20v-max-work-lights": ("work-lights", "Illustration of a cordless LED work light on a tripod lighting up a dim garage at dusk"),
    "dewalt-vs-milwaukee-impact-driver": ("impact-drivers", "Illustration of two cordless impact drivers on a workbench with a socket set and a bag of screws"),
    "restore-oxidized-gelcoat-older-ski-boat": ("gelcoat-restore", "Illustration of a hand polishing a white fiberglass boat hull with an orbital polisher at a dock"),
    "boat-winterizing-supplies-inboard-ski-boat": ("boat-winterizing", "Illustration of a garage workbench with pink antifreeze, fuel stabilizer, fogging oil, an oil extractor pump and a battery maintainer, with a covered ski boat on a trailer in the snow outside"),
    "best-headlamps-flashlights-night-shift-road-work": ("work-lights", "Illustration of a cordless LED work light on a tripod lighting up a dim garage at dusk"),
    "ski-rope-and-dock-lines-small-boat": ("ski-rope-dock-lines", "Illustration of a vintage wooden-trim ski boat at a dock on a calm lake with coiled dock lines and a ski rope"),
    "viking-3400-peak-amp-jump-starter": ("hero-viking-3400", "Will's red Viking 3400 peak amp 12 volt / 24 volt jump starter with its clamps and charge cord"),
    "best-heavy-duty-jump-starters": ("hero-viking-3400", "Will's red Viking 3400 peak amp 12 volt / 24 volt jump starter with its clamps and charge cord"),
    "bosch-live-data-plus-obd-scanner": ("hero-bosch-obd", "Will's blue Bosch Live Data Plus OBD II scan tool held in his hand"),
    "honda-eu3000is-accessories": ("hero-honda-eu3000is", "Will's red Honda EU3000is inverter generator strapped down on a trailer"),
    "best-3000w-inverter-generators-vs-honda-eu3000is": ("hero-honda-eu3000is", "Will's red Honda EU3000is inverter generator strapped down on a trailer"),
    "honda-eu3000is-inverter-generator": ("hero-honda-eu3000is", "Will's red Honda EU3000is inverter generator strapped down on a trailer"),
    "bambu-lab-x2d-and-ams-2-pro": ("hero-x2d-ams", "Will's Bambu Lab AMS 2 Pro loaded with four spools of filament on top of his X2D"),
    "dewalt-vs-milwaukee-heated-jackets": ("impact-drivers", "Illustration of two cordless impact drivers on a workbench with a socket set and a bag of screws"),
    "best-filament-storage-boxes-vacuum-bags": ("filament-dryers", "Illustration of a clear storage box filament dryer holding an orange spool, next to a stack of spools"),
    "best-insulated-work-gloves-cold-weather": ("work-socks", "Illustration of a stack of folded work socks beside a pair of leather work boots on a wooden bench"),
    "best-cheap-pla-filament-for-beginners": ("pla-petg-filament", "Illustration of a rack of colorful filament spools above a bench of functional 3D printed brackets, a gear and a hook"),
    "best-cordless-tire-inflators": ("impact-drivers", "Illustration of two cordless impact drivers on a workbench with a socket set and a bag of screws"),
    "best-battery-maintainers-boats-trucks-winter": ("boat-winterizing", "Illustration of a garage workbench with pink antifreeze, fuel stabilizer, fogging oil, an oil extractor pump and a battery maintainer, with a covered ski boat on a trailer in the snow outside"),
    "best-heated-socks-for-work": ("work-socks", "Illustration of a stack of folded work socks beside a pair of leather work boots on a wooden bench"),
    "best-truck-roadside-emergency-kits": ("impact-drivers", "Illustration of two cordless impact drivers on a workbench with a socket set and a bag of screws"),
    "best-ski-boat-covers-winter-storage": ("boat-winterizing", "Illustration of a garage workbench with pink antifreeze, fuel stabilizer, fogging oil, an oil extractor pump and a battery maintainer, with a covered ski boat on a trailer in the snow outside"),
    "best-dewalt-milwaukee-combo-kits": ("impact-drivers", "Illustration of two cordless impact drivers on a workbench with a socket set and a bag of screws"),
    "best-high-vis-rain-jackets-road-crews": ("asphalt-work-boots", "Illustration of a pair of rugged work boots on fresh asphalt with a road roller and traffic cones in the distance"),
    "best-tpu-filament-flexible-prints": ("pla-petg-filament", "Illustration of a rack of colorful filament spools above a bench of functional 3D printed brackets, a gear and a hook"),
    "best-half-inch-drive-impact-socket-sets": ("impact-drivers", "Illustration of two cordless impact drivers on a workbench with a socket set and a bag of screws"),
    "best-boat-fenders-dock-bumpers-ski-boat": ("ski-rope-dock-lines", "Illustration of a vintage wooden-trim ski boat at a dock on a calm lake with coiled dock lines and a ski rope"),
    "best-work-pants-construction-road-work": ("asphalt-work-boots", "Illustration of a pair of rugged work boots on fresh asphalt with a road roller and traffic cones in the distance"),
    "best-abs-asa-engineering-filament-bambu-x2d": ("hero-x2d-ams", "Will's Bambu Lab AMS 2 Pro loaded with four spools of filament on top of his X2D"),
}
PHOTO_HEROES = {"bambu-ams-2-pro-maintenance-drying-ptfe-tubes", "viking-3400-peak-amp-jump-starter", "best-heavy-duty-jump-starters", "bosch-live-data-plus-obd-scanner", "honda-eu3000is-inverter-generator", "honda-eu3000is-accessories", "bambu-lab-x2d-and-ams-2-pro", "best-abs-asa-engineering-filament-bambu-x2d", "best-3000w-inverter-generators-vs-honda-eu3000is"}
IMG_NOTE = "Illustration by Gear Bench, not a photo of the product."

def img_tag(name, alt, depth, small=False, eager=False, cls=""):
    r = rel(depth)
    if small:
        src, w, h = f"{r}assets/img/{name}-sm.webp", 512, 288
        extra = f' srcset="{r}assets/img/{name}-sm.webp 512w, {r}assets/img/{name}.webp 1280w" sizes="(max-width:700px) 92vw, 360px"'
    else:
        src, w, h = f"{r}assets/img/{name}.webp", 1280, 720
        extra = f' srcset="{r}assets/img/{name}-sm.webp 512w, {r}assets/img/{name}.webp 1280w" sizes="(max-width:820px) 100vw, 820px"'
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return f'<img{" class=%s" % chr(34)+cls+chr(34) if cls else ""} src="{src}"{extra} width="{w}" height="{h}" alt="{html.escape(alt, quote=True)}" {load}>'

def rel(depth):
    return "../" * depth if depth else "./"

def amz_url(asin):
    return f"https://www.amazon.com/dp/{asin}?tag={AMAZON_TAG}"

def parse_post(path):
    raw = open(path, encoding="utf8").read()
    head, body = raw.split("\n---\n", 1)
    meta = {}
    for line in head.strip().split("\n"):
        k, v = line.split(":", 1)
        meta[k.strip()] = v.strip()
    meta["slug"] = os.path.basename(path)[:-3]
    meta["body_md"] = body.strip() + "\n"
    return meta

def render_body(md_text, asins):
    # [text](amz:ASIN) -> real amazon link
    def sub(m):
        text, asin = m.group(1), m.group(2)
        asins.append(asin)
        return f'<a href="{amz_url(asin)}" rel="sponsored noopener" target="_blank">{text}</a>'
    md_text = re.sub(r"\[([^\]]+)\]\(amz:([A-Z0-9]{10})\)", sub, md_text)
    # [text](poly) -> Polymaker affiliate shop link
    def sub_poly(m):
        return f'<a href="{POLYMAKER_URL}" rel="sponsored noopener" target="_blank">{m.group(1)}</a>'
    md_text = re.sub(r"\[([^\]]+)\]\(poly\)", sub_poly, md_text)
    html_out = markdown.markdown(md_text, extensions=["tables", "sane_lists"], output_format="html5")
    def fix_poly(m):
        tag = m.group(0)
        if "rel=" not in tag:
            return tag[:-1] + ' rel="sponsored noopener" target="_blank">'
        return tag
    return re.sub(r'<a href="https://shop\.polymaker\.com/WILL3DPRINTSIT"[^>]*>', fix_poly, html_out)

def page(depth, title, desc, body, canonical_path, og_type="website", extra_head="", og_image=None, main_cls="wrap"):
    r = rel(depth)
    canon = f"{SITE_URL}/{canonical_path}" if canonical_path else SITE_URL + "/"
    nav_cats = "".join(f'<a href="{r}category/{c[0]}/">{html.escape(c[1])}</a>' for c in CATEGORIES)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}">
<meta name="author" content="{AUTHOR}">
<meta name="impact-site-verification" value="56e615c1-5d4c-46a5-99a0-c6942d29aa09">
<meta name="google-site-verification" content="QH7-cRwH-8MdXuvIMNxbW-GZProKkpScE0noOS6ppc4">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="{og_type}">
<meta property="og:url" content="{canon}">
<meta property="og:site_name" content="{SITE_NAME}">
{f'<meta property="og:image" content="{og_image}">' if og_image else ''}
<meta name="twitter:card" content="{'summary_large_image' if og_image else 'summary'}">
<meta name="twitter:title" content="{html.escape(title)}">
<meta name="twitter:description" content="{html.escape(desc)}">
{f'<meta name="twitter:image" content="{og_image}">' if og_image else ''}
<meta name="theme-color" content="#1f2a33">
<link rel="icon" href="{r}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{r}assets/style.css">
{extra_head}
</head>
<body>
<header class="site-header">
  <div class="wrap wide">
    <a class="brand" href="{r}"><svg class="logo" viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="15" fill="#b8460e"/><path d="M9 21l7-11 7 11z" fill="#fff"/><circle cx="16" cy="19" r="2" fill="#b8460e"/></svg><span class="brand-text">{SITE_NAME}<span class="tag">{TAGLINE}</span></span></a>
    <nav class="nav" aria-label="Main">
      {nav_cats}
      <a href="{r}about/">About</a>
    </nav>
  </div>
</header>
<main class="{main_cls}">
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <p class="aff-line"><strong>{DISCLOSURE}</strong> {OTHER_AFFILIATES}</p>
    <p>{SITE_NAME} &middot; by {AUTHOR} &middot; Greer, SC</p>
    <p class="fnav"><a href="{r}about/">About</a> &middot; <a href="{r}how-we-research/">How we research</a> &middot; <a href="{r}disclosure/">Affiliate disclosure</a> &middot; <a href="{r}privacy/">Privacy</a></p>
    <p class="small">Prices and availability change. Anything priced here was checked in December 2026 and may be different when you click through.</p>
  </div>
</footer>
</body>
</html>
"""

def is_hands_on(p):
    return p.get("type", "research") == "hands-on"

def card_list(posts, depth, cls=""):
    r = rel(depth)
    out = [f'<ul class="posts cards {cls}">']
    for p in posts:
        badge = '<span class="hands-on-badge">Hands-on: I own this</span>' if is_hands_on(p) else ""
        name, alt = IMAGES[p["slug"]]
        catname = CAT[p["category"]][1]
        out.append(
            f'<li class="card">'
            f'<div class="thumb">{img_tag(name, alt, depth, small=True)}</div>'
            f'<div class="card-body"><span class="chip">{html.escape(catname)}</span>{badge}'
            f'<a class="card-title" href="{r}posts/{p["slug"]}/">{html.escape(p["title"])}</a>'
            f'<span class="meta">{html.escape(p["description"])}</span></div></li>')
    out.append("</ul>")
    return "\n".join(out)

AMZ_A = re.compile(r'<a href="(https://www\.amazon\.com/dp/[A-Z0-9]{10}\?tag=[^"]+)" rel="sponsored noopener" target="_blank">')

def decorate(body_html):
    """Turn lone-link paragraphs into CTA buttons and give each ### pick a card with a CTA."""
    # paragraphs that are only one Amazon link -> button style
    body_html = re.sub(
        r'<p>(<a href="https://www\.amazon\.com/dp/[A-Z0-9]{10}\?tag=[^"]+" rel="sponsored noopener" target="_blank">[^<]+</a>)</p>',
        lambda m: '<p class="cta">' + m.group(1).replace('<a ', '<a class="btn" ', 1) + ' <span class="cta-note">amazon.com</span></p>',
        body_html)
    parts = re.split(r'(?=<h[23]>)', body_html)
    out = []
    for part in parts:
        links = AMZ_A.findall(part)
        asins = {re.search(r"/dp/([A-Z0-9]{10})", u).group(1) for u in links}
        # a product section = heading followed by text about exactly one product
        if part.startswith(('<h3>', '<h2>')) and len(asins) == 1 and '<table' not in part:
            if 'class="cta"' in part:
                part = f'<div class="pick">{part.rstrip()}</div>\n'
            else:
                btn = f'<p class="cta"><a class="btn" href="{links[0]}" rel="sponsored noopener" target="_blank">Check price on Amazon</a> <span class="cta-note">amazon.com</span></p>'
                part = f'<div class="pick">{part.rstrip()}{btn}</div>\n'
        out.append(part)
    return "".join(out)

def photo_slot(p, depth):
    """Optional photos for hands-on reviews. Front matter:  photos: file.jpg|alt text ; file2.jpg|alt text
    Files go in assets/img/photos/. With no photos listed, nothing shows."""
    raw = p.get("photos", "").strip()
    if not raw:
        return "<!-- photo slot: add 'photos: name.jpg|alt text' to this post's front matter, files in assets/img/photos/ -->"
    r = rel(depth)
    figs = []
    for item in raw.split(";"):
        fn, _, alt = item.strip().partition("|")
        try:
            from PIL import Image
            with Image.open(os.path.join(ROOT, "assets/img/photos", fn.strip())) as im:
                w, h = im.size
        except Exception:
            w, h = None, None
        dims = f' width="{w}" height="{h}"' if w else ""
        figs.append(
            f'<figure><img src="{r}assets/img/photos/{fn.strip()}"{dims} alt="{html.escape(alt.strip() or "Photo from my own gear", quote=True)}" loading="lazy" decoding="async">'
            f'<figcaption>Photo: {AUTHOR}</figcaption></figure>'
        )
    return '<section class="own-photos"><h2>My photos</h2><div class="photo-grid">' + "".join(figs) + '</div></section>'

def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf8").write(content)

def ld_json(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace("</", "<\\/") + '</script>'

def seo_title(p):
    return SEO.get(p["slug"], (p["title"], None))[0]

def seo_desc(p):
    return SEO.get(p["slug"], (None, p["description"]))[1]

def md_tables(md_text):
    tables, cur = [], []
    for line in md_text.split("\n"):
        if line.startswith("|"):
            cur.append(line)
        elif cur:
            tables.append(cur); cur = []
    if cur:
        tables.append(cur)
    return tables

def itemlist_names(p):
    """Product names, in the order the post lists them, for roundup ItemList schema.
    Uses the post's comparison table(s) of Amazon-linked products; falls back to product headings."""
    if p["slug"] in ITEMLIST_OVERRIDES:
        return list(ITEMLIST_OVERRIDES[p["slug"]])
    if is_hands_on(p):
        return []
    names, seen = [], set()
    for t in md_tables(p["body_md"]):
        rows = []
        for line in t[2:]:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            links = re.findall(r"\[([^\]]+)\]\(amz:([A-Z0-9]{10})\)", line)
            if not links or "Reference:" in line:
                continue
            first = cells[0]
            m = re.match(r"\[([^\]]+)\]\(amz:", first)
            rows.append([(m.group(1) if m else links[0][0], a) for _, a in links] if not m else [(m.group(1), links[0][1])] + [(n, a) for n, a in links[1:]])
        if len(rows) >= 2:
            for row in rows:
                for n, a in row:
                    if a not in seen:
                        seen.add(a); names.append(n.strip())
    if names:
        return names
    # fallback: product headings that carry one Amazon link
    lines = p["body_md"].split("\n")
    heads = [(i, l) for i, l in enumerate(lines) if re.match(r"#{2,3} ", l)]
    for k, (i, l) in enumerate(heads):
        end = heads[k + 1][0] if k + 1 < len(heads) else len(lines)
        chunk = "\n".join(lines[i:end])
        if len(set(re.findall(r"\(amz:([A-Z0-9]{10})\)", chunk))) >= 1 and not l.startswith("## Quick") :
            txt = re.sub(r"^#+ ", "", l)
            txt = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", txt)
            names.append(txt.strip())
    return names

def main():
    posts = [parse_post(os.path.join(ROOT, "src/posts", f)) for f in sorted(os.listdir(os.path.join(ROOT, "src/posts"))) if f.endswith(".md")]
    posts.sort(key=lambda p: (p.get("order", "99"), p["slug"]))
    link_report = {}
    urls = []

    # posts
    for p in posts:
        asins = []
        body_html = decorate(render_body(p["body_md"], asins))
        link_report[p["slug"]] = asins
        cat = CAT[p["category"]]
        by_slug = {q["slug"]: q for q in posts}
        if p["slug"] in RELATED:
            related = [by_slug[x] for x in RELATED[p["slug"]] if x in by_slug and x != p["slug"]]
        else:
            related = [q for q in posts if q["category"] == p["category"] and q["slug"] != p["slug"]][:3]
            if len(related) < 3:
                related += [q for q in posts if q["category"] != p["category"] and q["slug"] != p["slug"]][: 3 - len(related)]
        hands = is_hands_on(p)
        rel_html = '<nav class="related-guides" aria-label="Related guides"><h2>Related guides</h2><ul>' + "".join(
            f'<li><a href="../{q["slug"]}/">{html.escape(q["title"])}</a></li>' for q in related) + "</ul></nav>"
        words = len(re.sub(r"<[^>]+>", " ", body_html).split())
        kind = "Hands-on review" if hands else "Research guide"
        if hands:
            flag = '<p class="hands-on-flag"><span class="hands-on-badge">Hands-on: I own this</span> This is a first-person review of a product I own. Specs and prices in the research section come from the maker and current listings, not from measurements I took myself.</p>'
            how_we_p = "The take above is mine. Specs, variants and prices are from the manufacturer's page and the current listing. I only state numbers I actually found, and I don't invent ratings, quotes or test results. Full version on the <a href=\"../../how-we-research/\">How we research</a> page."
        else:
            flag = '<p class="research-flag">These are researched picks: I go through specs, current prices and what buyers say. When I own something, I say so. Prices are at time of writing (Dec 2026) and can change.</p>'
            how_we_p = "I read manufacturer spec sheets, independent test write-ups and a lot of buyer feedback, then check current Amazon listings for price and star rating. I only state numbers I actually found and I name the source type. I don't invent ratings, quotes or test results. When I own something, I say so. Full version on the <a href=\"../../how-we-research/\">How we research</a> page."
        body = f"""<article class="post">
<p class="crumbs"><a href="../../">Home</a> &rsaquo; <a href="../../category/{cat[0]}/">{html.escape(cat[1])}</a></p>
<h1>{html.escape(p['title'])}</h1>
<p class="byline">by {AUTHOR} &middot; {kind} &middot; Updated {datetime.date.fromisoformat(p.get('updated', TODAY)).strftime('%b %-d, %Y')}</p>
<figure class="post-hero">{img_tag(IMAGES[p['slug']][0], IMAGES[p['slug']][1], 2, eager=True)}<figcaption>{('Photo: ' + AUTHOR) if p['slug'] in PHOTO_HEROES else IMG_NOTE}</figcaption></figure>
<p class="disclosure-top"><strong>{DISCLOSURE}</strong> {OTHER_AFFILIATES} Links to Amazon and other partners on this page are affiliate links. <a href="../../disclosure/">Details</a>.</p>
{flag}
{photo_slot(p, 2) if hands else ""}
{body_html}
<aside class="how-we">
<h2>How we research</h2>
<p>{how_we_p}</p>
</aside>
{rel_html}
</article>"""
        desc = seo_desc(p)
        post_url = f"{SITE_URL}/posts/{p['slug']}/"
        img_url = f"{SITE_URL}/assets/img/{IMAGES[p['slug']][0]}.webp"
        graph = [
            {
                "@type": "BlogPosting",
                "@id": post_url + "#article",
                "headline": p["title"],
                "description": desc,
                "url": post_url,
                "mainEntityOfPage": {"@type": "WebPage", "@id": post_url},
                "image": img_url,
                "datePublished": p.get("date", TODAY),
                "dateModified": p.get("updated", TODAY),
                "author": {"@type": "Person", "name": AUTHOR},
                "publisher": {"@type": "Organization", "@id": SITE_URL + "/#organization", "name": SITE_NAME, "url": SITE_URL + "/"},
                "articleSection": cat[1],
                "inLanguage": "en-US",
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE_URL + "/"},
                    {"@type": "ListItem", "position": 2, "name": cat[1], "item": f"{SITE_URL}/category/{cat[0]}/"},
                    {"@type": "ListItem", "position": 3, "name": p["title"], "item": post_url},
                ],
            },
        ]
        items = itemlist_names(p)
        if len(items) >= 2:
            graph.append({
                "@type": "ItemList",
                "name": p["title"],
                "itemListOrder": "https://schema.org/ItemListOrderAscending",
                "numberOfItems": len(items),
                "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n} for i, n in enumerate(items)],
            })
        extra = ld_json({"@context": "https://schema.org", "@graph": graph})
        write(f"posts/{p['slug']}/index.html", page(2, seo_title(p), desc, body, f"posts/{p['slug']}/", "article", extra, og_image=img_url))
        urls.append((f"posts/{p['slug']}/", max(p.get("updated", TODAY), BUILD_DATE)))
        p["words"] = words

    # home: hands-on reviews first, then researched posts by category
    by_slug = {q["slug"]: q for q in posts}
    sections = []
    owned = [p for p in posts if is_hands_on(p)]
    if owned:
        sections.append(
            '<section class="cat featured-hands-on"><h2>Hands-on reviews</h2>'
            '<p class="blurb">Products I own and use. If I have not used it, it is not in this list.</p>'
            + card_list(owned, 0) + "</section>"
        )
    tiles = []
    for slug, name, blurb in CATEGORIES:
        cp = [p for p in posts if p["category"] == slug]
        n_img, n_alt = IMAGES[cp[0]["slug"]]
        tiles.append(f'<a class="tile" href="category/{slug}/"><img src="assets/img/{n_img}-sm.webp" srcset="assets/img/{n_img}-sm.webp 512w, assets/img/{n_img}.webp 1280w" sizes="(max-width:700px) 46vw, 260px" width="512" height="288" alt="{html.escape(n_alt, quote=True)}" loading="lazy" decoding="async"><span class="tile-label">{html.escape(name)}<small>{len(cp)} guide{"s" if len(cp)!=1 else ""}</small></span></a>')
    for slug, name, blurb in CATEGORIES:
        cp = [p for p in posts if p["category"] == slug]
        sections.append(f'<section class="cat"><h2><a href="category/{slug}/">{html.escape(name)}</a></h2><p class="blurb">{html.escape(blurb)}</p>{card_list(cp, 0)}</section>')
    start_items = owned + [by_slug[x] for x in START_HERE_GUIDES if x in by_slug and not is_hands_on(by_slug[x])]
    start_html = ('<section class="cat start-here"><h2>Start here / Best of Gear Bench</h2>'
                  '<p class="blurb">New here? Start with the gear I own and review myself, then these buying guides across 3D printing, tools, boats and outdoor work.</p><ol class="start-list">'
                  + "".join(f'<li><a href="posts/{q["slug"]}/">{html.escape(q["title"])}</a>'
                            + (' <span class="hands-on-badge">Hands-on: I own this</span>' if is_hands_on(q) else ' <span class="chip">Buying guide</span>')
                            + '</li>' for q in start_items)
                  + '</ol></section>')
    hn, ha = HOME_IMG
    home = f"""<section class="hero-banner">
<img class="hero-img" src="assets/img/{hn}.webp" srcset="assets/img/{hn}-sm.webp 512w, assets/img/{hn}.webp 1280w" sizes="100vw" width="1280" height="720" alt="{html.escape(ha, quote=True)}" fetchpriority="high">
<div class="hero-copy">
<h1>{SITE_NAME}</h1>
<p class="lead">{TAGLINE}.</p>
<p>Buying guides and comparisons for 3D printing, tools, boat and lake gear, and work boots. Written by {AUTHOR}, a heavy equipment foreman from Greer, SC. Gear I own gets a first-person review and the label <em>Hands-on: I own this</em>. The rest are researched picks: specs, current prices and what buyers say.</p>
<p class="hero-disc"><strong>{DISCLOSURE}</strong> {OTHER_AFFILIATES} <a href="disclosure/">Details</a></p>
</div>
</section>
<nav class="tiles" aria-label="Categories">{''.join(tiles)}</nav>
{start_html}
<p class="img-note">Pictures on the researched guides are illustrations, not photos of the products. Photos credited to Will 3D Prints It are my own, from gear I own.</p>
{''.join(sections)}"""
    home_ld = ld_json({"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "@id": SITE_URL + "/#website", "name": SITE_NAME, "url": SITE_URL + "/", "description": TAGLINE,
         "inLanguage": "en-US", "publisher": {"@id": SITE_URL + "/#organization"}},
        {"@type": "Organization", "@id": SITE_URL + "/#organization", "name": SITE_NAME, "url": SITE_URL + "/",
         "logo": SITE_URL + "/assets/favicon.svg", "founder": {"@type": "Person", "name": AUTHOR}},
    ]})
    write("index.html", page(0, f"{SITE_NAME} | {TAGLINE}", "Buying guides and comparisons for 3D printing gear, tools, boat and lake gear, and work boots, by Will 3D Prints It.", home, "", "website", home_ld, og_image=f"{SITE_URL}/assets/img/{hn}.webp", main_cls="wrap wide"))
    urls.append(("", max([BUILD_DATE] + [q.get("updated", TODAY) for q in posts])))

    # category pages
    for slug, name, blurb in CATEGORIES:
        cp = [p for p in posts if p["category"] == slug]
        intro = CAT_INTROS.get(slug, blurb)
        n_hands = sum(1 for q in cp if is_hands_on(q))
        count_line = f"{len(cp)} post{'s' if len(cp) != 1 else ''} in this section" + (f", including {n_hands} hands-on review{'s' if n_hands != 1 else ''} of gear I own." if n_hands else ".")
        feature_links = [f'<a href="../../posts/{fs}/">{html.escape(label)}</a>' for fs, label in CAT_FEATURED.get(slug, []) if any(q["slug"] == fs for q in cp)]
        featured_html = ('<p class="cat-featured"><strong>Start with:</strong> ' + ", ".join(feature_links[:-1]) + " and " + feature_links[-1] + '.</p>') if len(feature_links) > 1 else ''
        body = f'<div class="cat-page"><p class="crumbs"><a href="../../">Home</a> &rsaquo; {html.escape(name)}</p><h1>{html.escape(name)}</h1><p class="lead">{html.escape(intro)}</p>{featured_html}<p>{count_line}</p><p class="disclosure-top"><strong>{DISCLOSURE}</strong> {OTHER_AFFILIATES}</p>{card_list(cp, 2)}</div>'
        cat_url = f"{SITE_URL}/category/{slug}/"
        cat_ld = ld_json({"@context": "https://schema.org", "@graph": [
            {"@type": "CollectionPage", "name": name, "description": intro, "url": cat_url,
             "mainEntity": {"@type": "ItemList", "numberOfItems": len(cp), "itemListElement": [
                 {"@type": "ListItem", "position": i + 1, "name": q["title"], "url": f"{SITE_URL}/posts/{q['slug']}/"} for i, q in enumerate(cp)]}},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE_URL + "/"},
                {"@type": "ListItem", "position": 2, "name": name, "item": cat_url}]},
        ]})
        write(f"category/{slug}/index.html", page(2, f"{name} | {SITE_NAME}", blurb, body, f"category/{slug}/", "website", cat_ld, og_image=f"{SITE_URL}/assets/img/{IMAGES[cp[0]['slug']][0]}.webp", main_cls="wrap wide"))
        urls.append((f"category/{slug}/", max([BUILD_DATE] + [q.get("updated", TODAY) for q in cp])))

    # static pages from src/pages/*.html  (fragments; first line "title: ..." then "desc: ...")
    for f in sorted(os.listdir(os.path.join(ROOT, "src/pages"))):
        if not f.endswith(".html"):
            continue
        slug = f[:-5]
        raw = open(os.path.join(ROOT, "src/pages", f), encoding="utf8").read()
        m = re.match(r"title: (.*)\ndesc: (.*)\n---\n(.*)", raw, re.S)
        title, desc, body = m.group(1), m.group(2), m.group(3)
        body = body.replace("{{DISCLOSURE}}", DISCLOSURE).replace("{{OTHER_AFFILIATES}}", OTHER_AFFILIATES).replace("{{CONTACT}}", CONTACT_PLACEHOLDER).replace("{{SITE}}", SITE_NAME).replace("{{AUTHOR}}", AUTHOR)
        write(f"{slug}/index.html", page(1, f"{title} | {SITE_NAME}", desc, body, f"{slug}/"))
        urls.append((f"{slug}/", BUILD_DATE))

    # 404
    write("404.html", page(0, f"Page not found | {SITE_NAME}", "Page not found.", '<h1>Page not found</h1><p>That page moved or never existed. <a href="./">Back to the home page</a>.</p>', "404.html"))

    # sitemap + robots
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u, d in urls:
        sm.append(f"  <url><loc>{SITE_URL}/{u}</loc><lastmod>{d}</lastmod></url>")
    sm.append("</urlset>")
    write("sitemap.xml", "\n".join(sm) + "\n")
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    write(".nojekyll", "")
    write("data/amazon-links.json", json.dumps(link_report, indent=1) + "\n")
    print("posts:", len(posts))
    for p in posts:
        print(f"  {p['words']:5d} words  {len(link_report[p['slug']]):2d} amazon links  [{p['category']}] {p['title']}")
    print("total amazon links:", sum(len(v) for v in link_report.values()), "unique ASINs:", len({a for v in link_report.values() for a in v}))

if __name__ == "__main__":
    main()
