#!/usr/bin/env python3
"""Builds the static Unfollowa minisite at /unfollowa/.

Run from anywhere:  python3 unfollowa/_build/build.py
Writes plain HTML (no framework, no runtime JS), the same
way the /reelstack/ and /stickersbase/ minisites are served by GitHub Pages. Folders
starting with "_" are not published by GitHub Pages (Jekyll), so this script and the
notes next to it stay out of the live site.

Also refreshes the /unfollowa/ entries in the root sitemap.xml.
"""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

from articles import ARTICLES

# ---------------------------------------------------------------------------
# Settings to fill in before launch
# ---------------------------------------------------------------------------
# TODO(app-store): once Unfollowa is live, set APP_STORE_ID to the number in its
# listing URL and run this script again. That swaps every "Coming soon" label for
# the App Store badge and turns on Safari's Smart App Banner.
APP_STORE_ID = ""  # e.g. "1234567890"
APP_STORE_URL = f"https://apps.apple.com/app/id{APP_STORE_ID}" if APP_STORE_ID else ""

# Optional analytics. The other app minisites ship none; the home page uses PostHog.
# Paste a full <script>…</script> snippet here to add it to every Unfollowa page.
ANALYTICS_SNIPPET = ""

SITE = "https://emanuele.click"
BASE = "/unfollowa/"
UPDATED = "2026-12-22"
UPDATED_HUMAN = "22 December 2026"
SUPPORT = "support@emanuele.click"
TWITTER = "@emanuele_click"
OG_IMAGE = f"{SITE}{BASE}assets/og.jpg"
OG_ALT = "Unfollowa: see who doesn’t follow you back on Instagram, without your password. App screens showing the not-following-back list."
BADGE = "https://thumb.wikimedia.org/wikipedia/commons/thumb/3/3c/Download_on_the_App_Store_Badge.svg/500px-Download_on_the_App_Store_Badge.svg.png"
AUTHOR = {"@type": "Person", "name": "Emanuele", "url": f"{SITE}/"}

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "unfollowa"

DISCLAIMER = (
    "Unfollowa is an independent app. It is not affiliated with, endorsed by, sponsored by "
    "or officially connected to Instagram, Meta or their subsidiaries. Instagram and Meta are "
    "trademarks of their respective owners. App Store is a service mark of Apple Inc."
)


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def strip_tags(s: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def ld(obj) -> str:
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, indent=1) + "</script>"


def badge(lazy=True, label="Download Unfollowa on the App Store") -> str:
    if not APP_STORE_URL:
        return f'<span class="button store-soon">{APPLE}Coming soon to the App Store</span>'
    lz = ' loading="lazy"' if lazy else ""
    return (f'<a class="store-badge" href="{APP_STORE_URL}"><img src="{BADGE}" alt="{esc(label)}" '
            f'width="144" height="48"{lz}></a>')


def nav_cta() -> str:
    if not APP_STORE_URL:
        return '<span class="button small">Coming soon</span>'
    return f'<a class="button small" href="{APP_STORE_URL}">Get the app</a>'


def pic(base: str, alt: str, sizes: str, cls: str = "", lazy: bool = True, high: bool = False) -> str:
    """A 360/720 screenshot as AVIF with a WebP fallback. base: path without -360.ext"""
    b = f"{BASE}assets/{base}"
    attrs = f' class="{cls}"' if cls else ""
    attrs += ' loading="lazy"' if lazy else ""
    attrs += ' fetchpriority="high"' if high else ""
    return (f'<picture><source type="image/avif" srcset="{b}-360.avif 360w, {b}-720.avif 720w" sizes="{sizes}">'
            f'<img src="{b}-360.webp" srcset="{b}-360.webp 360w, {b}-720.webp 720w" sizes="{sizes}" '
            f'width="360" height="782" alt="{esc(alt)}" decoding="async"{attrs}></picture>')


def head(*, title, desc, path, og_type="website", og_title=None, extra="", schema=(), preload=""):
    url = SITE + path
    og_title = og_title or title
    itunes = f'<meta name="apple-itunes-app" content="app-id={APP_STORE_ID}">\n' if APP_STORE_ID else ""
    parts = [
        "<!doctype html>",
        '<html lang="en">',
        "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f"<title>{esc(title)}</title>",
        f'<meta name="description" content="{esc(desc)}">',
        '<meta name="robots" content="index, follow, max-image-preview:large">',
        '<meta name="theme-color" content="#F6F5F9" media="(prefers-color-scheme: light)">',
        '<meta name="theme-color" content="#0E0C13" media="(prefers-color-scheme: dark)">',
        '<meta name="color-scheme" content="light dark">',
        itunes.rstrip("\n") if itunes else "",
        f'<link rel="canonical" href="{url}">',
        f'<link rel="icon" type="image/png" sizes="32x32" href="{BASE}assets/favicon-32.png">',
        f'<link rel="apple-touch-icon" href="{BASE}assets/icon-180.png">',
        f'<link rel="stylesheet" href="{BASE}styles.css">',
        preload,
        extra,
        f'<meta property="og:type" content="{og_type}">',
        '<meta property="og:site_name" content="Unfollowa">',
        f'<meta property="og:title" content="{esc(og_title)}">',
        f'<meta property="og:description" content="{esc(desc)}">',
        f'<meta property="og:url" content="{url}">',
        f'<meta property="og:image" content="{OG_IMAGE}">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        f'<meta property="og:image:alt" content="{esc(OG_ALT)}">',
        '<meta property="og:locale" content="en_US">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:site" content="{TWITTER}">',
        f'<meta name="twitter:creator" content="{TWITTER}">',
        f'<meta name="twitter:title" content="{esc(og_title)}">',
        f'<meta name="twitter:description" content="{esc(desc)}">',
        f'<meta name="twitter:image" content="{OG_IMAGE}">',
        *[ld(s) for s in schema],
        ANALYTICS_SNIPPET,
        "</head>",
    ]
    return "\n".join(p for p in parts if p)


def header(landing=False) -> str:
    links = '<a href="/unfollowa/blog/">Guides</a><a class="hide-sm" href="/unfollowa/support/">Support</a>'
    return f"""<body>
<header class="site-header{" on-violet" if landing else ""}">
<a class="skip" href="#main">Skip to content</a>
<nav class="wrap" aria-label="Main">
<a class="brand" href="/unfollowa/"><img src="/unfollowa/assets/icon-64.png" width="28" height="28" alt="">Unfollowa</a>
<div class="nav-links">{links}{nav_cta()}</div>
</nav>
</header>
"""


FOOTER = f"""<footer class="site-footer">
<div class="wrap">
<div class="footer-main">
<span>Built by <a href="https://emanuele.click/">Emanuele ↗</a></span>
<div class="footer-links">
<a href="/unfollowa/">Unfollowa</a>
<a href="/unfollowa/blog/">Guides</a>
<a href="/unfollowa/support/">Support</a>
<a href="/unfollowa/privacy/">Privacy</a>
<a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Terms</a>
<a href="mailto:{SUPPORT}?subject=Unfollowa">Contact</a>
<a href="https://x.com/emanuele_click">Follow</a>
</div>
</div>
<p class="disclaimer">{DISCLAIMER}</p>
</div>
</footer>
"""


def crumbs(items) -> tuple[str, dict]:
    lis = []
    for i, (name, path) in enumerate(items):
        cur = ' aria-current="page"' if i == len(items) - 1 else ""
        lis.append(f'<li><a href="{path}"{cur}>{esc(name)}</a></li>')
    nav = f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{"".join(lis)}</ol></nav>'
    schema = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p} for i, (n, p) in enumerate(items)]}
    return nav, schema


def faq_html(qas) -> str:
    return "".join(f"<details><summary>{esc(q)}</summary><p>{a}</p></details>" for q, a in qas)


def faq_schema(qas) -> dict:
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in qas]}


def write(rel: str, content: str) -> None:
    p = OUT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content.strip() + "\n", encoding="utf-8")


APPLE = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false"><path d="M16.4 12.6c0-2.4 2-3.5 2-3.6-1.1-1.6-2.8-1.8-3.4-1.8-1.4-.1-2.8.9-3.5.9-.7 0-1.8-.8-3-.8-1.6 0-3 .9-3.8 2.3-1.6 2.8-.4 6.9 1.2 9.2.8 1.1 1.7 2.4 2.9 2.3 1.2 0 1.6-.7 3-.7s1.8.7 3 .7c1.3 0 2.1-1.1 2.8-2.3.9-1.3 1.3-2.6 1.3-2.6s-2.5-1-2.5-3.6zM14.1 5.6c.6-.8 1.1-1.8 1-2.9-.9 0-2.1.6-2.7 1.4-.6.7-1.1 1.8-1 2.8 1 .1 2.1-.5 2.7-1.3z"/></svg>'


APP_SCHEMA = {
    "@context": "https://schema.org",
    "@type": "MobileApplication",
    "name": "Unfollowa",
    "operatingSystem": "iOS 17.0 or later",
    "applicationCategory": "UtilitiesApplication",
    "applicationSubCategory": "Instagram follower checker",
    "url": f"{SITE}{BASE}",
    **({"downloadUrl": APP_STORE_URL, "installUrl": APP_STORE_URL} if APP_STORE_URL else {}),
    "description": "See who doesn’t follow you back and who unfollowed you on Instagram, without giving your password. Unfollowa reads Instagram’s official data export on your iPhone.",
    "image": f"{SITE}{BASE}assets/icon-180.png",
    "screenshot": [f"{SITE}{BASE}assets/store/{n}-720.webp" for n in
                   ("01-hero", "02-safe", "03-not-following-back", "04-history", "05-private", "06-reminders")],
    "featureList": [
        "Reads Instagram’s official data export (ZIP) on your iPhone",
        "No Instagram login or password",
        "Who doesn’t follow you back",
        "Who unfollowed you, by comparing imports",
        "History of every import, with search",
        "Sync through your own private iCloud (optional)",
        "Reminders when your export is likely ready and to check again",
    ],
    "author": AUTHOR,
}

APP_ABOUT = {"@type": "MobileApplication", "name": "Unfollowa", "operatingSystem": "iOS",
             "applicationCategory": "UtilitiesApplication", "url": f"{SITE}{BASE}"}

# ---------------------------------------------------------------------------
# Landing page
# ---------------------------------------------------------------------------
LANDING_FAQ = [
    ("Do I need to give my Instagram password?",
     "No. Unfollowa never asks for it and never signs in to Instagram. You download your data from Instagram yourself, then open the file in Unfollowa."),
    ("How does it know who unfollowed me?",
     "It compares two files. Your first one is the starting point; open a newer one later and Unfollowa shows who is no longer there."),
    ("Is it real-time?",
     "No. Results are as fresh as your latest file. You can set a reminder to get a new one."),
    ("How long does Instagram take to prepare the file?",
     "Often a few minutes, sometimes hours, longer for big accounts. Instagram emails you when it’s ready. <a href=\"/unfollowa/blog/download-instagram-followers-data/\">Step-by-step guide</a>."),
    ("Where is my data kept?",
     "On your iPhone and, unless you turn it off, in your own private iCloud. There’s no Unfollowa server. <a href=\"/unfollowa/privacy/\">Privacy policy</a>."),
]


def art(name: str, w: int, h: int, alt: str, eager: bool = False) -> str:
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<img class="pic" src="{BASE}assets/art/{name}.webp" width="{w}" height="{h}" alt="{esc(alt)}" decoding="async" {load}>'


def landing() -> str:
    title = "Unfollowa: See Who Doesn’t Follow You Back on Instagram, No Login"
    desc = ("See who doesn’t follow you back and who unfollowed you on Instagram, without giving your password. "
            "It reads Instagram’s official data export on your iPhone.")
    webpage = {"@context": "https://schema.org", "@type": "WebPage", "name": "Unfollowa", "url": f"{SITE}{BASE}",
               "isPartOf": {"@type": "WebSite", "name": "emanuele.click", "url": f"{SITE}/"}}
    h = head(title=title, desc=desc, path=BASE, og_title="Unfollowa: who doesn’t follow you back, without your password",
             schema=[APP_SCHEMA, webpage, faq_schema(LANDING_FAQ)])
    guides = "".join(f'<li><a href="/unfollowa/blog/{a["slug"]}/"><span>{esc(a["h1"])}</span></a></li>'
                     for a in ARTICLES[:6])
    body = f"""{header(landing=True)}
<main id="main">
<section class="on-violet hero-band">
<div class="wrap hero">
<div>
<h1>Who doesn’t follow you back?</h1>
<p class="sub">Find out on Instagram without giving anyone your password.</p>
{badge(lazy=False)}
</div>
{art("01-hero", 960, 1124, "Unfollowa’s Unfollowed you list, with one person lifted out and rubbed away by the eraser mascot", eager=True)}
</div>
</section>

<div class="wrap blocks">
<section class="block wide how" id="how" aria-labelledby="how-title">
<h2 id="how-title">Three steps.</h2>
<ol class="steps">
<li><h3>Ask Instagram for your data.</h3><p>Unfollowa shows you where to tap.</p></li>
<li><h3>Open the file.</h3><p>Instagram emails you when it’s ready.</p></li>
<li><h3>See who’s missing.</h3><p>Open a newer file later to see what changed.</p></li>
</ol>
</section>

<section class="block pink" aria-labelledby="back-title">
<h2 id="back-title">Not following back.</h2>
{art("03-not-following-back", 960, 1302, "Unfollowa’s Not following back list: 27 don’t follow you back")}
</section>

<section class="block mint" aria-labelledby="left-title">
<h2 id="left-title">Who left, and when.</h2>
{art("04-history", 960, 1047, "3 unfollowed you, 12 new followers, and one person’s history: followed you, you followed back, unfollowed you")}
</section>

<section class="block wide safe" id="privacy" aria-labelledby="privacy-title">
<div>
<h2 id="privacy-title">No password. No bots.</h2>
<p class="sub">Unfollowa never signs in to Instagram. It reads your file on your iPhone, and we never see your lists.</p>
<p class="tiny">Profile pictures are loaded from Instagram. Two services check purchases and count anonymous use, never your lists. <a href="/unfollowa/privacy/">Privacy policy</a></p>
</div>
<img class="mascot" src="/unfollowa/assets/mascot-424.webp" width="424" height="600" alt="" loading="lazy" decoding="async">
</section>
</div>

<section class="section" id="questions" aria-labelledby="questions-title">
<div class="wrap faq">
<h2 id="questions-title">Questions</h2>
<div class="questions">{faq_html(LANDING_FAQ)}</div>
</div>
</section>

<section class="section" id="guides" aria-labelledby="guides-title">
<div class="wrap">
<h2 id="guides-title">Good to know.</h2>
<ul class="guide-list">{guides}</ul>
<p class="back" style="margin-bottom:0"><a href="/unfollowa/blog/">All guides</a></p>
</div>
</section>

<section class="on-violet final-cta" aria-labelledby="final-title">
<div class="wrap">
<h2 id="final-title">Keep your password to yourself.</h2>
{badge()}
<p>For iPhone, iOS 17 or later.</p>
</div>
</section>
</main>
{FOOTER}
</body>
</html>"""
    return h + "\n" + body


# ---------------------------------------------------------------------------
# Blog
# ---------------------------------------------------------------------------
CTA_CARD = f"""<aside class="cta-card" aria-label="Get Unfollowa">
<img class="app-icon" src="/unfollowa/assets/icon-64.png" width="56" height="56" alt="">
<p><strong>Unfollowa for iPhone</strong>See who doesn’t follow you back and who unfollowed you. No Instagram login.</p>
{badge()}
</aside>"""


def article_page(a: dict) -> str:
    path = f"{BASE}blog/{a['slug']}/"
    url = SITE + path
    nav, bc = crumbs([("Unfollowa", BASE), ("Guides", f"{BASE}blog/"), (a["h1"], path)])
    art = {"@context": "https://schema.org", "@type": "Article", "headline": a["h1"], "description": a["description"],
           "image": [OG_IMAGE], "datePublished": UPDATED, "dateModified": UPDATED, "author": AUTHOR,
           "publisher": AUTHOR, "mainEntityOfPage": url, "inLanguage": "en", "about": APP_ABOUT}
    schema = [art, bc] + ([faq_schema(a["faq"])] if a.get("faq") else [])
    extra = (f'<meta property="article:published_time" content="{UPDATED}">\n'
             f'<meta property="article:modified_time" content="{UPDATED}">')
    h = head(title=a["title"], desc=a["description"], path=path, og_type="article", extra=extra, schema=schema)

    body_html = a["body"].strip()
    # Table of contents from the article's h2s (they carry ids).
    toc_items = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body_html)
    toc = ""
    if len(toc_items) >= 3:
        toc = ('<nav class="toc" aria-labelledby="toc-title"><h2 id="toc-title">In this guide</h2><ol>'
               + "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc_items) + "</ol></nav>")
    if "{CTA}" in body_html:
        body_html = body_html.replace("{CTA}", "</div>\n" + CTA_CARD + '\n<div class="prose">')
        tail_cta = ""
    else:
        tail_cta = CTA_CARD
    faq = ""
    if a.get("faq"):
        faq = (f'<section class="article-faq" aria-labelledby="faq-title"><h2 id="faq-title">Questions</h2>'
               f'<div class="questions">{faq_html(a["faq"])}</div></section>')
    by_slug = {x["slug"]: x for x in ARTICLES}
    rel = "".join(f'<li><a href="/unfollowa/blog/{s}/"><span>{esc(by_slug[s]["h1"])}<small>{esc(by_slug[s]["card"])}</small></span></a></li>'
                  for s in a["related"])
    return h + "\n" + f"""{header()}
<main id="main" class="narrow">
{nav}
<article>
<header class="article-head">
<h1>{esc(a["h1"])}</h1>
<p class="dek">{a["dek"]}</p>
<p class="byline">By <a href="https://emanuele.click/">Emanuele</a>, maker of Unfollowa · Updated <time datetime="{UPDATED}">{UPDATED_HUMAN}</time> · {a["minutes"]} min read</p>
</header>
<aside class="answer" aria-labelledby="answer-title"><h2 id="answer-title">Short answer</h2><p>{a["answer"]}</p></aside>
{toc}
<div class="prose">
{body_html}
</div>
{tail_cta}
{faq}
</article>
<section class="related" aria-labelledby="related-title">
<h2 id="related-title">Keep reading</h2>
<ul class="guide-list">{rel}</ul>
</section>
<p class="back"><a href="/unfollowa/">← About Unfollowa</a></p>
</main>
{FOOTER}
</body>
</html>"""


def blog_index() -> str:
    path = f"{BASE}blog/"
    title = "Instagram Follower Guides: Unfollowers, Data, Safety – Unfollowa"
    desc = ("Honest guides: who unfollowed you on Instagram, who doesn’t follow you back, downloading your "
            "data, and trackers that don’t need your password.")
    nav, bc = crumbs([("Unfollowa", BASE), ("Guides", path)])
    blog = {"@context": "https://schema.org", "@type": "Blog", "name": "Unfollowa Guides", "url": SITE + path,
            "description": desc, "publisher": AUTHOR, "blogPost": [
                {"@type": "BlogPosting", "headline": a["h1"], "url": f"{SITE}{BASE}blog/{a['slug']}/",
                 "datePublished": UPDATED, "author": AUTHOR} for a in ARTICLES]}
    h = head(title=title, desc=desc, path=path, schema=[blog, bc])
    cards = "".join(f'<li><a href="/unfollowa/blog/{a["slug"]}/"><p class="q">{a["minutes"]} min read</p>'
                    f'<h2>{esc(a["h1"])}</h2><p>{esc(a["description"])}</p></a></li>' for a in ARTICLES)
    return h + "\n" + f"""{header()}
<main id="main" class="wrap">
{nav}
<header class="blog-head">
<h1>Good to know.</h1>
<p class="sub">Instagram followers, explained without tricks.</p>
</header>
<ul class="post-cards">{cards}</ul>
</main>
{FOOTER}
</body>
</html>"""


# ---------------------------------------------------------------------------
# Support and privacy
# ---------------------------------------------------------------------------
SUPPORT_FAQ = [
    ("Unfollowa says my export is missing Following.",
     "The export was created without the Following list. In Instagram, create a new export and make sure <strong>Followers and following</strong> is selected, with <strong>All time</strong> and <strong>JSON</strong>. <a href=\"/unfollowa/blog/instagram-data-download-not-working/\">More fixes for export problems</a>."),
    ("I chose HTML instead of JSON.",
     "Unfollowa needs the JSON format. Create a new export and pick JSON under Format. The old request doesn’t need to be cancelled."),
    ("Instagram’s email hasn’t arrived.",
     "Check spam and the email address on your Instagram account. You can also see the export’s status in Instagram under Accounts Center → Your information and permissions → Export your information. Exports are often ready within minutes, but can take hours."),
    ("Where did the ZIP go after I downloaded it?",
     "Safari saves it to the Files app, usually in Downloads. In Unfollowa tap Import and choose it, or open it in Files, tap Share and choose Unfollowa. There’s no need to unzip it."),
    ("Someone shows as unfollowed, but they still follow me.",
     "Comparisons can only see what’s in each export. If an account was deactivated or changed its username between your two exports, it can look like an unfollow. Tap the profile and open it in Instagram to check."),
    ("Profile pictures don’t load.",
     "Pictures are loaded from Instagram and need a connection. Some accounts, or a lot of pictures at once, may load slowly or not at all. Your lists are complete either way."),
    ("How do I move my imports to a new iPhone?",
     "With iCloud sync on (the default), sign in with the same Apple Account and your imports come back. You can also save a backup file in Settings and restore it on the new phone."),
    ("How do I restore a purchase on a new iPhone?",
     "Open Unfollowa, go to Settings and tap Restore purchases, signed in with the Apple Account you used to buy."),
    ("How do I cancel my subscription?",
     "Subscriptions are managed by Apple. On your iPhone go to Settings → your name → Subscriptions → Unfollowa. Cancel at least 24 hours before renewal to avoid the next charge."),
    ("How do I get a refund?",
     "Refunds are handled by Apple at <a href=\"https://reportaproblem.apple.com\">reportaproblem.apple.com</a>."),
    ("How do I delete my data?",
     "In Settings, swipe left on an import to delete it, or delete everything. With iCloud sync on, that also removes it from iCloud and your other devices."),
]


def support_page() -> str:
    path = f"{BASE}support/"
    nav, bc = crumbs([("Unfollowa", BASE), ("Support", path)])
    h = head(title="Unfollowa Support: Export, Import and Purchase Help",
             desc="Help with Unfollowa: Instagram export problems, importing the ZIP, comparisons, iCloud sync and purchases.",
             path=path, schema=[bc, faq_schema(SUPPORT_FAQ)])
    return h + "\n" + f"""{header()}
<main id="main" class="narrow page">
{nav}
<h1>Support</h1>
<p class="dek">Something not working? Most answers are below. Otherwise, write to <a href="mailto:{SUPPORT}?subject=Unfollowa%20support">{SUPPORT}</a>: a real person reads every email, usually within two working days.</p>
<section class="article-faq" aria-labelledby="sfaq">
<h2 id="sfaq">Common questions</h2>
<div class="questions">{faq_html(SUPPORT_FAQ)}</div>
</section>
<div class="prose">
<h2>Contact</h2>
<p>Email <a href="mailto:{SUPPORT}?subject=Unfollowa%20support">{SUPPORT}</a>. Please include your iPhone model, iOS version and what you were doing when it went wrong. Never send your Instagram password or your export file; we don’t need either.</p>
<h2>Guides</h2>
<p>Step by step: <a href="/unfollowa/blog/download-instagram-followers-data/">how to download your Instagram followers data</a> and <a href="/unfollowa/blog/instagram-data-download-not-working/">what to do when the download doesn’t work</a>.</p>
<h2>Terms and privacy</h2>
<p>Unfollowa is provided under Apple’s <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Standard End User License Agreement</a>. Read how data is handled in the <a href="/unfollowa/privacy/">privacy policy</a>.</p>
<p class="note">{DISCLAIMER}</p>
</div>
</main>
{FOOTER}
</body>
</html>"""


def privacy_page() -> str:
    path = f"{BASE}privacy/"
    nav, bc = crumbs([("Unfollowa", BASE), ("Privacy", path)])
    h = head(title="Unfollowa Privacy Policy",
             desc="How Unfollowa handles your data: your Instagram export is read on your iPhone, there’s no Unfollowa server, and no Instagram login is ever asked for.",
             path=path, schema=[bc])
    return h + "\n" + f"""{header()}
<main id="main" class="narrow page">
{nav}
<h1>Privacy policy</h1>
<div class="prose">
<p>Last updated {UPDATED_HUMAN}.</p>
<p>This policy explains how Unfollowa (“we”, “the App”) handles information. The short version: the App reads your Instagram export on your iPhone, never asks for your Instagram password, and there is no Unfollowa server, so your follower lists are never uploaded to us.</p>
<h2>Your Instagram export</h2>
<p>You download your data from Instagram yourself and choose the ZIP file in the App, or share it to the App. The App reads it <strong>on your device</strong> and keeps only the lists of accounts connected to yours: usernames, profile links and dates. These are your followers and the accounts you follow and, when your export includes them, close friends, favourites, blocked accounts, accounts you hide your story from, pending and recent follow requests, and accounts you recently unfollowed. The App uses these extra lists to add labels to profiles. It doesn’t keep messages, photos or anything else in the file. We never receive, collect or see your export or your lists.</p>
<h2>Where your imports are kept</h2>
<p>On your iPhone, as files protected by iOS. With <strong>iCloud sync</strong> on (the default), a copy is also kept in your own private iCloud, including all the lists above, so your imports are on your other devices and come back after a reinstall. That copy is stored by Apple in your iCloud account; we can’t access it. You can turn sync off in Settings. You can also save a backup file yourself; where it goes is up to you.</p>
<h2>What leaves the App</h2>
<ul>
<li><strong>Profile pictures.</strong> To show pictures for the accounts in your lists, the App requests them from Instagram. Those requests go from your device to Instagram and include the usernames being looked up, like visiting those profiles in a browser. They don’t include your login, because the App doesn’t have it.</li>
<li><strong>Purchases.</strong> Purchases and subscriptions are processed by Apple. We use RevenueCat to check your purchases. RevenueCat receives an anonymous app user ID, your purchase history and basic device information (such as iOS version and country). See <a href="https://www.revenuecat.com/privacy/">RevenueCat’s privacy policy</a>.</li>
<li><strong>Anonymous usage analytics.</strong> We use PostHog to understand how the App is used, for example that an import finished or a screen was opened. Events carry the same anonymous ID and never include Instagram usernames, profile names, file names, export contents or follower lists. See <a href="https://posthog.com/privacy">PostHog’s privacy policy</a>.</li>
</ul>
<p>None of these services receive your lists. Instagram only sees which profile pictures are requested, as described above.</p>
<h2>Reminders</h2>
<p>If you allow notifications, the App schedules reminders on your device: when your Instagram file is likely ready, and to check again later. They’re created and delivered on your iPhone.</p>
<h2>What we don’t do</h2>
<ul><li>No Instagram login, and no access to your Instagram account.</li><li>No account or sign-up with us.</li><li>No advertising and no tracking across other apps or websites.</li><li>We don’t sell, rent or share your data.</li></ul>
<h2>Deleting your data</h2>
<p>Delete single imports or all your data at any time in the App’s Settings. With iCloud sync on, deleting also removes them from iCloud and your other devices. Deleting the App removes the copy on that device.</p>
<h2>Emails</h2>
<p>If you email us, we use your message and email address only to reply, and keep them only as long as needed to help you.</p>
<h2>Your rights</h2>
<p>Depending on where you live, you may have rights to access, correct, delete or object to the processing of your information, and to complain to a supervisory authority. To make a request, contact <a href="mailto:{SUPPORT}">{SUPPORT}</a>. Because your lists never reach us, we hold no follower data to return or delete; you control it in the App.</p>
<p>The App isn’t directed at children under 13. We may update this policy; the date above shows the latest version.</p>
<h2>Disclaimer</h2>
<p>{DISCLAIMER}</p>
<hr>
<h2 lang="it">Informativa sulla privacy (italiano)</h2>
<div lang="it">
<p>Ultimo aggiornamento: 22 dicembre 2026.</p>
<p>In breve: l’App legge l’esportazione dei dati di Instagram sul tuo iPhone, non chiede mai la password di Instagram e non esiste un server di Unfollowa: le tue liste di follower non vengono mai caricate da noi.</p>
<p><strong>Esportazione di Instagram.</strong> Scarichi tu i dati da Instagram e scegli il file ZIP nell’App. L’App lo legge <strong>sul dispositivo</strong> e conserva solo le liste di account collegati al tuo: follower, persone seguite e, se presenti nell’esportazione, amici più stretti, preferiti, account bloccati, account a cui nascondi le storie, richieste di follow in attesa e recenti e account che hai smesso di seguire di recente. Le liste aggiuntive servono a mostrare etichette sui profili. Messaggi, foto e tutto il resto del file non vengono conservati. Non riceviamo né vediamo mai i tuoi dati.</p>
<p><strong>Dove sono salvati.</strong> Sul tuo iPhone. Con la sincronizzazione iCloud attiva (predefinita) una copia di tutte queste liste è conservata nel tuo iCloud privato; puoi disattivarla nelle Impostazioni.</p>
<p><strong>Cosa esce dall’App.</strong> Le foto profilo vengono richieste a Instagram per gli account nelle tue liste. RevenueCat gestisce la verifica degli acquisti con un ID anonimo. PostHog riceve eventi d’uso anonimi. Nessuno di questi servizi riceve le tue liste.</p>
<p><strong>Cosa non facciamo.</strong> Nessun accesso a Instagram, nessun account, nessuna pubblicità o tracciamento tra app. Non vendiamo né condividiamo i tuoi dati.</p>
<p><strong>I tuoi diritti.</strong> Puoi eliminare le importazioni in qualsiasi momento dalle Impostazioni. Per richieste scrivi a <a href="mailto:{SUPPORT}">{SUPPORT}</a>.</p>
<p>Unfollowa è un’app indipendente, non affiliata a Instagram o Meta.</p>
</div>
<p style="margin-top:40px;font-size:14px">Contact: <a href="mailto:{SUPPORT}">{SUPPORT}</a></p>
</div>
</main>
{FOOTER}
</body>
</html>"""


# ---------------------------------------------------------------------------
def update_sitemap(paths) -> None:
    sm = ROOT / "sitemap.xml"
    lines = [l for l in sm.read_text().splitlines() if "/unfollowa/" not in l]
    end = next(i for i, l in enumerate(lines) if l.strip() == "</urlset>")
    new = [f"  <url><loc>{SITE}{p}</loc><lastmod>{UPDATED}</lastmod></url>" for p in paths]
    sm.write_text("\n".join(lines[:end] + new + lines[end:]) + "\n")


def main() -> None:
    slugs = [a["slug"] for a in ARTICLES]
    assert len(slugs) == len(set(slugs)), "duplicate slug"
    for a in ARTICLES:
        for s in a["related"]:
            assert s in slugs and s != a["slug"], f"bad related link {s} in {a['slug']}"
        assert len(a["description"]) <= 165, f"description too long: {a['slug']} ({len(a['description'])})"
        assert len(a["title"]) <= 70, f"title too long: {a['slug']} ({len(a['title'])})"
    write("index.html", landing())
    write("blog/index.html", blog_index())
    for a in ARTICLES:
        write(f"blog/{a['slug']}/index.html", article_page(a))
    write("support/index.html", support_page())
    write("privacy/index.html", privacy_page())
    update_sitemap([BASE, f"{BASE}blog/"] + [f"{BASE}blog/{s}/" for s in slugs] + [f"{BASE}support/", f"{BASE}privacy/"])
    print(f"Built {len(ARTICLES) + 4} pages into {OUT}")


if __name__ == "__main__":
    main()
