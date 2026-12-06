#!/usr/bin/env python3
"""Gear Bench static site builder.

Usage:  python3 build.py            (writes the site into the repo root)
Config: edit SITE_URL below once the real GitHub Pages URL is known, then rebuild.
Amazon tag: every Amazon link is built from AMAZON_TAG. Change it here and rebuild
(or find/replace WILLTAG-20 across the repo) once Will's real Associates tag is approved.
"""
import re, os, json, html, datetime, shutil, sys
import markdown

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE_URL = "https://gearbench06.github.io"   # GitHub user site (repo GearBench06.github.io)
AMAZON_TAG = "gearbench03-20"
SITE_NAME = "Gear Bench"
TAGLINE = "Honest gear research from a working foreman"
AUTHOR = "Will Causey"
DISCLOSURE = "As an Amazon Associate I earn from qualifying purchases."
CONTACT_PLACEHOLDER = '<a href="mailto:gearbench06@gmail.com">gearbench06@gmail.com</a>'
TODAY = "2026-12-06"

CATEGORIES = [
    ("3d-printing", "3D printing gear & filament", "Filament, dryers and add-ons for Bambu-style printers. Will runs a Bambu Lab X2D."),
    ("tools", "Tools", "Cordless tools and hand tools, researched from specs and buyer feedback."),
    ("boat-lake", "Boat & lake gear", "Care and gear for older fiberglass ski boats and a day at the lake."),
    ("work-boots-gear", "Work boots & gear", "Boots, socks and gear for people who work outside on their feet."),
]
CAT = {c[0]: c for c in CATEGORIES}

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
    return markdown.markdown(md_text, extensions=["tables", "sane_lists"], output_format="html5")

def page(depth, title, desc, body, canonical_path, og_type="website", extra_head=""):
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
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="{og_type}">
<meta property="og:url" content="{canon}">
<meta property="og:site_name" content="{SITE_NAME}">
<meta name="twitter:card" content="summary">
<meta name="theme-color" content="#1f2a33">
<link rel="icon" href="{r}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{r}assets/style.css">
{extra_head}
</head>
<body>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{r}">{SITE_NAME}<span class="tag">{TAGLINE}</span></a>
    <nav class="nav" aria-label="Main">
      {nav_cats}
      <a href="{r}about/">About</a>
    </nav>
  </div>
</header>
<main class="wrap">
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <p class="aff-line"><strong>{DISCLOSURE}</strong></p>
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

def card_list(posts, depth):
    r = rel(depth)
    out = ['<ul class="posts">']
    for p in posts:
        badge = '<span class="hands-on-badge">Hands-on: I own this</span>' if is_hands_on(p) else ""
        out.append(f'<li>{badge}<a href="{r}posts/{p["slug"]}/">{html.escape(p["title"])}</a><span class="meta">{html.escape(p["description"])}</span></li>')
    out.append("</ul>")
    return "\n".join(out)

def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf8").write(content)

def main():
    posts = [parse_post(os.path.join(ROOT, "src/posts", f)) for f in sorted(os.listdir(os.path.join(ROOT, "src/posts"))) if f.endswith(".md")]
    posts.sort(key=lambda p: (p.get("order", "99"), p["slug"]))
    link_report = {}
    urls = []

    # posts
    for p in posts:
        asins = []
        body_html = render_body(p["body_md"], asins)
        link_report[p["slug"]] = asins
        cat = CAT[p["category"]]
        related = [q for q in posts if q["category"] == p["category"] and q["slug"] != p["slug"]][:3]
        if len(related) < 3:
            related += [q for q in posts if q["category"] != p["category"] and q["slug"] != p["slug"]][: 3 - len(related)]
        hands = is_hands_on(p)
        rel_heading = "More from Gear Bench" if hands else "More research"
        rel_html = f"<h2>{rel_heading}</h2>" + card_list(related, 2)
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
<p class="disclosure-top"><strong>{DISCLOSURE}</strong> Links to Amazon on this page are affiliate links. <a href="../../disclosure/">Details</a>.</p>
{flag}
{body_html}
<aside class="how-we">
<h2>How we research</h2>
<p>{how_we_p}</p>
</aside>
{rel_html}
</article>"""
        desc = p["description"]
        ld = {
            "@context": "https://schema.org", "@type": "Article", "headline": p["title"],
            "author": {"@type": "Person", "name": AUTHOR}, "dateModified": p.get("updated", TODAY),
            "datePublished": p.get("date", TODAY), "description": desc,
        }
        extra = f'<script type="application/ld+json">{json.dumps(ld)}</script>'
        write(f"posts/{p['slug']}/index.html", page(2, f"{p['title']} | {SITE_NAME}", desc, body, f"posts/{p['slug']}/", "article", extra))
        urls.append((f"posts/{p['slug']}/", p.get("updated", TODAY)))
        p["words"] = words

    # home: hands-on reviews first, then researched posts by category
    sections = []
    owned = [p for p in posts if is_hands_on(p)]
    if owned:
        sections.append(
            '<section class="cat featured-hands-on"><h2>Hands-on reviews</h2>'
            '<p class="blurb">Products I own and use. If I have not used it, it is not in this list.</p>'
            + card_list(owned, 0) + "</section>"
        )
    for slug, name, blurb in CATEGORIES:
        cp = [p for p in posts if p["category"] == slug]
        sections.append(f'<section class="cat"><h2><a href="category/{slug}/">{html.escape(name)}</a></h2><p class="blurb">{html.escape(blurb)}</p>{card_list(cp, 0)}</section>')
    home = f"""<section class="hero">
<h1>{SITE_NAME}</h1>
<p class="lead">{TAGLINE}.</p>
<p>Buying guides and comparisons for 3D printing, tools, boat and lake gear, and work boots. Written by {AUTHOR}, a heavy equipment foreman from Greer, SC. First-person reviews of gear I own are labeled Hands-on: I own this and sit at the top. The rest are researched picks: I go through specs, current prices and what buyers say.</p>
<p class="disclosure-top"><strong>{DISCLOSURE}</strong> <a href="disclosure/">Details</a>.</p>
</section>
{''.join(sections)}"""
    write("index.html", page(0, f"{SITE_NAME} | {TAGLINE}", "Buying guides and comparisons for 3D printing gear, tools, boat and lake gear, and work boots, by Will Causey.", home, ""))
    urls.append(("", TODAY))

    # category pages
    for slug, name, blurb in CATEGORIES:
        cp = [p for p in posts if p["category"] == slug]
        body = f'<p class="crumbs"><a href="../../">Home</a> &rsaquo; {html.escape(name)}</p><h1>{html.escape(name)}</h1><p class="lead">{html.escape(blurb)}</p><p class="disclosure-top"><strong>{DISCLOSURE}</strong></p>{card_list(cp, 2)}'
        write(f"category/{slug}/index.html", page(2, f"{name} | {SITE_NAME}", blurb, body, f"category/{slug}/"))
        urls.append((f"category/{slug}/", TODAY))

    # static pages from src/pages/*.html  (fragments; first line "title: ..." then "desc: ...")
    for f in sorted(os.listdir(os.path.join(ROOT, "src/pages"))):
        if not f.endswith(".html"):
            continue
        slug = f[:-5]
        raw = open(os.path.join(ROOT, "src/pages", f), encoding="utf8").read()
        m = re.match(r"title: (.*)\ndesc: (.*)\n---\n(.*)", raw, re.S)
        title, desc, body = m.group(1), m.group(2), m.group(3)
        body = body.replace("{{DISCLOSURE}}", DISCLOSURE).replace("{{CONTACT}}", CONTACT_PLACEHOLDER).replace("{{SITE}}", SITE_NAME).replace("{{AUTHOR}}", AUTHOR)
        write(f"{slug}/index.html", page(1, f"{title} | {SITE_NAME}", desc, body, f"{slug}/"))
        urls.append((f"{slug}/", TODAY))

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
