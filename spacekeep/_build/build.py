#!/usr/bin/env python3
"""Builds the static SpaceKeep minisite at /spacekeep/.

Run from anywhere:  python3 spacekeep/_build/build.py
Images (screenshots, icons, OG image) are made separately by images.mjs.

Writes plain HTML (no framework, no runtime JS), served by GitHub Pages like the
/reelstack/ and /stickersbase/ minisites. Folders starting with "_" are not published
by GitHub Pages (Jekyll), so this script stays out of the live site.

Also refreshes the /spacekeep/ entries in the root sitemap.xml (other entries untouched).
"""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

from articles import ARTICLES, PUBLISHED

# ---------------------------------------------------------------------------
# Settings to fill in before launch
# ---------------------------------------------------------------------------
# TODO(app-store): SpaceKeep has no App Store listing yet. When it does, set
# APP_STORE_ID to the number from the listing URL (apps.apple.com/app/id<NUMBER>) and run
# this script again. That switches every "Coming soon" label to the App Store badge,
# adds the listing to the JSON-LD and turns on Safari's Smart App Banner.
APP_STORE_ID = ""  # PLACEHOLDER, e.g. "6745000000"
APP_STORE_URL = f"https://apps.apple.com/app/id{APP_STORE_ID}" if APP_STORE_ID else ""

SITE = "https://emanuele.click"
BASE = "/spacekeep/"
UPDATED = "2026-12-22"
SUPPORT = "support@emanuele.click"
TWITTER = "@emanuele_click"
OG_IMAGE = f"{SITE}{BASE}assets/og.jpg"
OG_ALT = "A wall of photos above the words: Free up space. Keep every photo. SpaceKeep for iPhone."
BADGE = "https://thumb.wikimedia.org/wikipedia/commons/thumb/3/3c/Download_on_the_App_Store_Badge.svg/500px-Download_on_the_App_Store_Badge.svg.png"
AUTHOR = {"@type": "Person", "name": "Emanuele", "url": f"{SITE}/"}

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "spacekeep"
BY_SLUG = {a["slug"]: a for a in ARTICLES}
SCREENS = ("01-hero", "02-shrink", "03-clean", "04-swipe", "05-keeper", "06-yoursay", "07-private")

e = html.escape


def human_date(iso: str) -> str:
    y, m, d = iso.split("-")
    months = "January February March April May June July August September October November December".split()
    return f"{int(d)} {months[int(m) - 1]} {y}"


def post_url(slug: str) -> str:
    return f"{BASE}blog/{slug}/"


def strip_tags(s: str) -> str:
    return re.sub(r"<[^>]+>", "", s)


# ---------------------------------------------------------------------------
# Small pieces
# ---------------------------------------------------------------------------
ICON = {
    "apple": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false"><path d="M16.4 12.6c0-2.4 2-3.5 2-3.6-1.1-1.6-2.8-1.8-3.4-1.8-1.4-.1-2.8.9-3.5.9-.7 0-1.8-.8-3-.8-1.6 0-3 .9-3.8 2.3-1.6 2.8-.4 6.9 1.2 9.2.8 1.1 1.7 2.4 2.9 2.3 1.2 0 1.6-.7 3-.7s1.8.7 3 .7c1.3 0 2.1-1.1 2.8-2.3.9-1.3 1.3-2.6 1.3-2.6s-2.5-1-2.5-3.6zM14.1 5.6c.6-.8 1.1-1.8 1-2.9-.9 0-2.1.6-2.7 1.4-.6.7-1.1 1.8-1 2.8 1 .1 2.1-.5 2.7-1.3z"/></svg>',
    "lr": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M7.6 7.2 3 12l4.6 4.8M16.4 7.2 21 12l-4.6 4.8M3.4 12h17.2"/></svg>',
}


def store_cta(where: str = "") -> str:
    """App Store badge once the listing exists; a clearly labelled placeholder until then."""
    if APP_STORE_URL:
        lazy = '' if where == "hero" else ' loading="lazy"'
        return (f'<a class="store-badge" href="{APP_STORE_URL}"><img src="{BADGE}" alt="Download SpaceKeep on the App Store" '
                f'width="144" height="48"{lazy}></a>')
    # PLACEHOLDER: no App Store link yet (see APP_STORE_ID above).
    return f'<span class="button" data-placeholder="app-store">{ICON["apple"]}Coming soon to the App Store</span>'


def nav_cta() -> str:
    if APP_STORE_URL:
        return f'<a class="button small" href="{APP_STORE_URL}">Get the app</a>'
    return '<span class="button small">Coming soon</span>'


def picture(name: str, alt: str, sizes: str, eager: bool = False, cls: str = "") -> str:
    src = f"{BASE}assets/screens/{name}"
    loading = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return (f'<picture><source type="image/avif" srcset="{src}-360.avif 360w, {src}-720.avif 720w" sizes="{sizes}">'
            f'<img{c} src="{src}-360.webp" srcset="{src}-360.webp 360w, {src}-720.webp 720w" sizes="{sizes}" '
            f'width="360" height="782" alt="{e(alt)}" {loading}></picture>')


def jsonld(obj) -> str:
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, indent=1) + "</script>"


def faq_ld(faq) -> dict:
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": strip_tags(q), "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in faq]}


def crumbs_ld(items) -> dict:
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(items)]}


def head(*, title, description, path, og_type="website", og_title=None, extra="", ld=(), preload=""):
    url = SITE + path
    og_title = og_title or title
    banner = f'<meta name="apple-itunes-app" content="app-id={APP_STORE_ID}">\n' if APP_STORE_ID else ""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#ffd51e">
<meta name="author" content="Emanuele">
{banner}<link rel="canonical" href="{url}">
<link rel="icon" type="image/png" sizes="32x32" href="{BASE}assets/favicon-32.png">
<link rel="apple-touch-icon" href="{BASE}assets/icon-180.png">
<link rel="stylesheet" href="{BASE}styles.css">
{preload}{extra}<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="SpaceKeep">
<meta property="og:title" content="{e(og_title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{OG_IMAGE}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(OG_ALT)}">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="{TWITTER}">
<meta name="twitter:creator" content="{TWITTER}">
<meta name="twitter:title" content="{e(og_title)}">
<meta name="twitter:description" content="{e(description)}">
<meta name="twitter:image" content="{OG_IMAGE}">
<meta name="twitter:image:alt" content="{e(OG_ALT)}">
{chr(10).join(jsonld(x) for x in ld)}
</head>
<body>
"""


def header(landing: bool = False) -> str:
    links = "" if landing else f'<a class="hide-sm" href="{BASE}support/">Support</a>'
    return f"""<header class="site-header{" top-sun" if landing else ""}">
<a class="skip" href="#main">Skip to content</a>
<nav class="wrap" aria-label="Main">
<a class="brand" href="{BASE}"><img src="{BASE}assets/icon-64.png" width="28" height="28" alt="">SpaceKeep</a>
<div class="nav-links">{links}<a href="{BASE}blog/">Guides</a>{nav_cta()}</div>
</nav>
</header>
"""


FOOTER = f"""<footer class="site-footer">
<div class="wrap">
<div class="footer-main">
<span>Built by <a href="{SITE}/">Emanuele ↗</a></span>
<div class="footer-links">
<a href="{BASE}">SpaceKeep</a>
<a href="{BASE}blog/">Guides</a>
<a href="{BASE}support/">Support</a>
<a href="{BASE}privacy/">Privacy</a>
<a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Terms</a>
<a href="mailto:{SUPPORT}?subject=SpaceKeep">Contact</a>
<a href="https://x.com/emanuele_click">Follow</a>
</div>
</div>
<p class="disclaimer">Independent app. Not affiliated with, endorsed by or sponsored by Apple Inc. iPhone, iCloud and App Store are trademarks of Apple Inc. Other app names belong to their owners.</p>
</div>
</footer>
</body>
</html>
"""


def link_fix(body: str) -> str:
    body = re.sub(r"\{L:([a-z0-9-]+)\}", lambda m: post_url(BY_SLUG[m.group(1)]["slug"]), body)
    return body.replace("{APP}", BASE)


def details(faq) -> str:
    return "\n".join(f"<details><summary>{q}</summary><p>{link_fix(a)}</p></details>" for q, a in faq)


# ---------------------------------------------------------------------------
# Landing page
# ---------------------------------------------------------------------------
LANDING_FAQ = [
    ("Will I lose photos or videos?", "Not unless you choose to. You see everything before it goes and can take any photo back with a tap. Deleted items then stay in Recently Deleted in Photos for up to 30 days."),
    ("Are my photos uploaded?", "No. SpaceKeep works on your iPhone and has no account and no server. <a href=\"/spacekeep/privacy/\">Privacy policy</a>."),
    ("How much smaller do files get?", "It depends on the photo or video. You see each before and after first, and files that wouldn’t get smaller are left alone."),
    ("Do smaller copies keep the date and place?", "Yes. Each copy keeps the original’s date, place, favourite and albums, and HDR stays HDR."),
    ("Does it work with iCloud Photos?", "Yes. Changes you confirm sync like any change in Photos, so something you delete here is also deleted from iCloud Photos and your other devices."),
    ("Which devices does it work on?", "iPhone and iPad with iOS 26 or iPadOS 26, or later."),
]


def art(name: str, w: int, h: int, alt: str, cls: str = "pic") -> str:
    return f'<img class="{cls}" src="{BASE}assets/art/{name}.webp" width="{w}" height="{h}" alt="{e(alt)}" loading="lazy" decoding="async">'


def landing() -> str:
    title = "SpaceKeep: Free Up iPhone Storage, Keep Every Photo"
    desc = ("Free up iPhone storage without losing photos. Shrink photos and videos, clear the junk, "
            "swipe through the rest. Everything stays on your iPhone.")
    app_ld = {
        "@context": "https://schema.org", "@type": "MobileApplication",
        "name": "SpaceKeep", "operatingSystem": "iOS 26.0 or later",
        "applicationCategory": "UtilitiesApplication", "applicationSubCategory": "Storage cleaner",
        "url": SITE + BASE,
        "description": "Free up iPhone storage and keep every photo. Shrink photos and videos, clear near-identical shots, screenshots, screen recordings and blurry photos, and swipe to keep or delete. Everything happens on your iPhone.",
        "image": f"{SITE}{BASE}assets/icon-180.png",
        "screenshot": [f"{SITE}{BASE}assets/screens/{n}-720.webp" for n in SCREENS],
        "featureList": [
            "Shrink photos and videos into smaller copies, with a before and after",
            "Copies keep date, place, favourite and albums",
            "Clean near-identical shots, screenshots, screen recordings and blurry photos",
            "Best shot of each similar set picked for you",
            "Swipe left to delete, right to keep, up to shrink",
            "Review before anything is deleted",
            "Works on your iPhone; photos never uploaded",
        ],
        "author": AUTHOR,
    }
    if APP_STORE_URL:
        app_ld["downloadUrl"] = app_ld["installUrl"] = APP_STORE_URL
    page_ld = {"@context": "https://schema.org", "@type": "WebPage", "name": "SpaceKeep", "url": SITE + BASE,
               "isPartOf": {"@type": "WebSite", "name": "emanuele.click", "url": f"{SITE}/"}}
    preload = (f'<link rel="preload" as="image" href="{BASE}assets/art/wall-wide.webp" media="(min-width:701px)" fetchpriority="high">\n'
               f'<link rel="preload" as="image" href="{BASE}assets/art/wall-phone.webp" media="(max-width:700px)" fetchpriority="high">\n')
    guides = "".join(f'<li><a href="{post_url(a["slug"])}"><span>{e(a["title"])}</span></a></li>' for a in ARTICLES[:6])
    out = head(title=title, description=desc, path=BASE, og_title="SpaceKeep: Free up space. Keep every photo.",
               ld=(app_ld, page_ld, faq_ld(LANDING_FAQ)), preload=preload)
    out += header(landing=True)
    out += f"""
<main id="main">
<section class="top-sun">
<div class="wall"><picture><source media="(max-width:700px)" srcset="{BASE}assets/art/wall-phone.webp"><img src="{BASE}assets/art/wall-wide.webp" width="2200" height="706" alt="" fetchpriority="high"></picture></div>
<div class="wrap hero">
<h1>Free up space. Keep every photo.</h1>
<div class="hero-foot">
<p class="sub">SpaceKeep shrinks your photos and videos, clears the junk and leaves the rest alone.</p>
<div id="download">{store_cta("hero")}</div>
</div>
</div>
</section>

<div class="wrap blocks" id="features">
<section class="block wide shrink" aria-labelledby="shrink-title">
<div>
<p class="n">Shrink</p>
<h2 id="shrink-title">Smaller. Can you tell?</h2>
<p class="sub">Smaller copies of your photos and videos, with the same date, place and albums.</p>
<div class="bar" role="img" aria-label="Example: 4.1 MB before, 1.3 MB after"><b>1.3 MB</b>4.1 MB</div>
<p class="tiny">An example. Every photo is different.</p>
</div>
<div class="cmp">
{art("before", 760, 760, "A seaside town, original photo", "")}{art("after", 760, 760, "The same photo, smaller file", "after")}
<span>Before</span><span>After</span><i>{ICON["lr"]}</i>
<input type="range" min="0" max="100" value="50" aria-label="Compare before and after" oninput="this.parentNode.style.setProperty('--x',this.value+'%')">
</div>
</section>

<section class="block clean" aria-labelledby="clean-title">
<p class="n">Clean</p>
<h2 id="clean-title">The junk, already sorted.</h2>
{art("piles", 900, 1423, "Four piles: near-identical shots, screenshots, screen recordings and blurry photos")}
</section>

<section class="block swipe" aria-labelledby="swipe-title">
<p class="n">Swipe</p>
<h2 id="swipe-title"><span>Left goes.</span> <span>Right stays.</span></h2>
{art("swipe", 900, 1200, "A chat screenshot swiped off to the left, a photo of a van in the desert kept on the right")}
</section>

<section class="block keeper" aria-labelledby="keeper-title">
<h2 id="keeper-title">Five takes. One keeper.</h2>
<p class="sub">It picks the best shot. You can change it.</p>
{art("keeper", 900, 1531, "Four weaker takes above the best one, marked sharpest and better light")}
</section>

<section class="block say" aria-labelledby="say-title">
<h2 id="say-title">Nothing goes without your say.</h2>
<p class="sub">Tap any photo to take it back.</p>
{art("yoursay", 900, 1263, "Photos marked to delete, with one tapped back to Kept")}
</section>

<section class="block wide private" aria-labelledby="private-title">
<h2 id="private-title">Your photos stay on your iPhone.</h2>
<ul><li>No uploads</li><li>No account</li><li>No ads</li></ul>
<p class="tiny">If you use iCloud Photos, Apple keeps syncing your library as usual. <a href="{BASE}privacy/">Privacy policy</a></p>
</section>
</div>

<section class="section" id="questions" aria-labelledby="questions-title">
<div class="wrap faq">
<h2 id="questions-title">Questions</h2>
<div class="questions">
{details(LANDING_FAQ)}
</div>
</div>
</section>

<section class="section" id="guides" aria-labelledby="guides-title">
<div class="wrap">
<h2 id="guides-title">Phone full? Start here.</h2>
<ul class="guide-list">{guides}</ul>
<p class="back" style="margin-bottom:0"><a href="{BASE}blog/">All guides</a></p>
</div>
</section>

<section class="final-cta" aria-labelledby="final-title">
<div class="wrap">
<img class="app-icon" src="{BASE}assets/icon-192.webp" width="96" height="96" alt="" loading="lazy">
<h2 id="final-title">Make some space.</h2>
{store_cta()}
<p>For iPhone and iPad, iOS 26 or later.</p>
</div>
</section>
</main>
"""
    return out + FOOTER


# ---------------------------------------------------------------------------
# Blog
# ---------------------------------------------------------------------------
def blog_index() -> str:
    title = "iPhone Storage Guides: Free Up Space the Right Way – SpaceKeep"
    desc = ("Honest guides for a full iPhone: what to clear first, compressing videos, duplicates, similar photos, "
            "System Data, and iCloud vs iPhone storage.")
    blog_ld = {"@context": "https://schema.org", "@type": "Blog", "name": "SpaceKeep Guides", "url": f"{SITE}{BASE}blog/",
               "description": "Honest how-tos for freeing up iPhone storage without losing memories.",
               "publisher": AUTHOR,
               "blogPost": [{"@type": "BlogPosting", "headline": a["title"], "url": SITE + post_url(a["slug"]),
                             "datePublished": PUBLISHED, "author": AUTHOR} for a in ARTICLES]}
    cards = "".join(
        f'<li><a href="{post_url(a["slug"])}"><p class="q">{a["minutes"]} min read</p><h2>{e(a["title"])}</h2>'
        f'<p>{e(a["description"])}</p></a></li>' for a in ARTICLES)
    out = head(title=title, description=desc, path=f"{BASE}blog/",
               ld=(blog_ld, crumbs_ld([("SpaceKeep", BASE), ("Guides", f"{BASE}blog/")])))
    out += header()
    out += f"""
<main id="main" class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="{BASE}">SpaceKeep</a></li><li><a href="{BASE}blog/" aria-current="page">Guides</a></li></ol></nav>
<header class="blog-head">
<h1>Phone full?</h1>
<p class="sub">Short answers, starting with what your iPhone can already do.</p>
</header>
<ul class="post-cards">{cards}</ul>
</main>
"""
    return out + FOOTER


def post(a: dict) -> str:
    url = post_url(a["slug"])
    article_ld = {
        "@context": "https://schema.org", "@type": "Article", "headline": a["title"], "description": a["description"],
        "image": [OG_IMAGE] + ([f"{SITE}{BASE}assets/screens/{a['figure']}-720.webp"] if a.get("figure") else []),
        "datePublished": PUBLISHED, "dateModified": UPDATED, "author": AUTHOR, "publisher": AUTHOR,
        "mainEntityOfPage": SITE + url, "inLanguage": "en",
        "about": {"@type": "MobileApplication", "name": "SpaceKeep", "operatingSystem": "iOS",
                  "applicationCategory": "UtilitiesApplication", "url": SITE + BASE},
    }
    ld = (article_ld, faq_ld(a["faq"]),
          crumbs_ld([("SpaceKeep", BASE), ("Guides", f"{BASE}blog/"), (a["title"], url)]))
    extra = (f'<meta property="article:published_time" content="{PUBLISHED}">\n'
             f'<meta property="article:modified_time" content="{UPDATED}">\n'
             f'<meta property="article:author" content="{SITE}/">\n')
    fig = ""
    if a.get("figure"):
        fig = (f'<figure class="result">{picture(a["figure"], a["figure_alt"], "(max-width:600px) 70vw, 190px")}'
               f'<figcaption>{a["figure_caption"]}</figcaption></figure>')
    related = "".join(
        f'<li><a href="{post_url(s)}"><span>{e(BY_SLUG[s]["title"])}<small>{e(BY_SLUG[s]["dek"])}</small></span></a></li>'
        for s in a["related"])
    out = head(title=a["seo_title"], description=a["description"], path=url, og_type="article",
               og_title=a["title"], extra=extra, ld=ld)
    out += header()
    out += f"""
<main id="main" class="narrow">
<nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="{BASE}">SpaceKeep</a></li><li><a href="{BASE}blog/">Guides</a></li><li><a href="{url}" aria-current="page">{e(a["title"])}</a></li></ol></nav>
<article>
<header class="article-head">
<h1>{e(a["title"])}</h1>
<p class="dek">{e(a["dek"])}</p>
<p class="byline">By <a href="{SITE}/" rel="author">Emanuele</a>, maker of SpaceKeep · Updated <time datetime="{UPDATED}">{human_date(UPDATED)}</time> · {a["minutes"]} min read</p>
</header>
<aside class="answer" aria-labelledby="answer-title"><h2 id="answer-title">Short answer</h2><p>{link_fix(a["answer"])}</p></aside>
{fig}
<div class="prose">
{link_fix(a["body"]).strip()}
</div>
<aside class="cta-card" aria-label="Get SpaceKeep">
<img class="app-icon" src="{BASE}assets/icon-64.png" width="56" height="56" alt="" loading="lazy">
<p><strong>SpaceKeep</strong>Free up space. Keep every photo.</p>
{store_cta() if APP_STORE_URL else f'<a class="button light" href="{BASE}">See the app</a>'}
</aside>
<section class="article-faq" aria-labelledby="faq-title">
<h2 id="faq-title">Questions</h2>
<div class="questions">
{details(a["faq"])}
</div>
</section>
</article>
<section class="related" aria-labelledby="related-title">
<h2 id="related-title">Keep reading</h2>
<ul class="guide-list">{related}</ul>
</section>
<p class="back"><a href="{BASE}">← About SpaceKeep</a> · <a href="{BASE}blog/">All guides</a></p>
</main>
"""
    return out + FOOTER


# ---------------------------------------------------------------------------
# Support and privacy
# ---------------------------------------------------------------------------
SUPPORT_FAQ = [
    ("I deleted photos but my storage hasn’t changed.", "They’re in Recently Deleted, where Photos keeps them for up to 30 days. To free the space now, open Photos › Collections › Utilities › Recently Deleted and delete them there. This can’t be undone."),
    ("How do I get a deleted photo back?", "Open Photos › Collections › Utilities › Recently Deleted, choose the photo and tap Recover. This works until the 30 days are up or the album is emptied."),
    ("SpaceKeep doesn’t show all my photos.", "It only sees what you allow. On your iPhone go to Settings › Apps › SpaceKeep › Photos and choose Full Access."),
    ("Some photos or videos weren’t shrunk.", "Files that wouldn’t get smaller are left as they are. If the original is only in iCloud, your iPhone needs a connection to download it first."),
    ("Shrinking stopped halfway.", "Open SpaceKeep again and the job carries on. Your originals stay in place until you confirm."),
    ("Does deleting here delete from iCloud too?", "If you use iCloud Photos, yes. Photos treats it like any other deletion, on all your devices."),
    ("How do I restore a purchase or ask for a refund?", "Tap Restore Purchase in SpaceKeep’s settings, signed in with the Apple Account you used. Refunds are handled by Apple at <a href=\"https://reportaproblem.apple.com\">reportaproblem.apple.com</a>."),
]


def plain_page(slug: str, name: str, title: str, desc: str, body: str, ld=()) -> str:
    path = f"{BASE}{slug}/"
    out = head(title=title, description=desc, path=path, ld=(crumbs_ld([("SpaceKeep", BASE), (name, path)]), *ld))
    out += header()
    out += f"""
<main id="main" class="narrow page">
<nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="{BASE}">SpaceKeep</a></li><li><a href="{path}" aria-current="page">{name}</a></li></ol></nav>
{body.strip()}
</main>
"""
    return out + FOOTER


def support_page() -> str:
    return plain_page("support", "Support", "SpaceKeep Support", "Help with SpaceKeep: getting photos back, freeing the space right away, photo access, iCloud Photos and contact.", f"""
<h1>Support</h1>
<p class="dek">Write to <a href="mailto:{SUPPORT}?subject=SpaceKeep%20support">{SUPPORT}</a>, or find your answer here.</p>
<section class="article-faq" aria-labelledby="sfaq">
<h2 id="sfaq">Common questions</h2>
<div class="questions">
{details(SUPPORT_FAQ)}
</div>
</section>
<div class="prose">
<h2>When you write</h2>
<p>Tell us your iPhone model, your iOS version and what happened. Please don’t send personal photos.</p>
<p>SpaceKeep is provided under Apple’s <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">standard licence agreement</a>. See also the <a href="{BASE}privacy/">privacy policy</a>.</p>
</div>
""", ld=(faq_ld(SUPPORT_FAQ),))


def privacy_page() -> str:
    return plain_page("privacy", "Privacy", "SpaceKeep Privacy Policy", "SpaceKeep works on your iPhone. Your photos are never uploaded to us, there is no account, no analytics and no tracking.", f"""
<h1>Privacy policy</h1>
<div class="prose">
<p>Last updated <time datetime="{UPDATED}">{human_date(UPDATED)}</time>.</p>
<p><strong>In short: your photos stay with you. SpaceKeep has no server, no account, no analytics and no ads. We don’t collect any data from the app.</strong></p>
<h2>Your photos and videos</h2>
<p>With your permission, SpaceKeep reads your photo library to find similar shots, screenshots, recordings and blurry photos, to make smaller copies and to delete what you confirm. All of this happens on your device. We never receive your photos, videos or anything about them. You can change or remove access at any time in your iPhone’s Settings.</p>
<h2>iCloud Photos</h2>
<p>If you use iCloud Photos and an original is only in iCloud, your iPhone downloads it from Apple so SpaceKeep can work on it. Copies you save and items you delete then sync through your own iCloud, as with any change in Photos. Apple provides that service; we can’t see it.</p>
<h2>What is saved on your device</h2>
<p>Your settings, what SpaceKeep has already looked at, your progress and the totals shown in the app and its widget. They stay on the device and are removed when you delete the app. Your photo library is not affected by deleting the app.</p>
<h2>Purchases</h2>
<p>Purchases are handled by Apple. We don’t receive your name, email or payment details.</p>
<h2>Reminders</h2>
<p>If you turn on reminders, your iPhone creates them itself.</p>
<h2>Emails</h2>
<p>If you write to us, we use your message and address only to reply, and keep them only as long as needed to help you.</p>
<h2>Your rights</h2>
<p>Depending on where you live, you may have the right to access, correct or delete your personal data, and to complain to a supervisory authority. As the app sends us nothing, this concerns only emails you have sent us. Write to <a href="mailto:{SUPPORT}">{SUPPORT}</a>.</p>
<p>If this policy changes, the date above changes too.</p>
<hr>
<div lang="it">
<h2>Informativa sulla privacy (italiano)</h2>
<p><strong>In breve: le tue foto restano a te. SpaceKeep non ha server, account, statistiche d’uso o pubblicità. Non raccogliamo dati dall’app.</strong></p>
<p><strong>Foto e video.</strong> Con il tuo permesso, SpaceKeep legge la libreria per trovare foto simili, screenshot, registrazioni e foto sfocate, creare copie più leggere ed eliminare ciò che confermi. Tutto avviene sul dispositivo: non riceviamo mai le tue foto o i tuoi video. Puoi togliere l’accesso nelle Impostazioni.</p>
<p><strong>Foto di iCloud.</strong> Se un originale è solo su iCloud, l’iPhone lo scarica da Apple. Le modifiche si sincronizzano con il tuo iCloud, come ogni modifica in Foto.</p>
<p><strong>Sul dispositivo.</strong> Impostazioni, avanzamento e totali restano sul dispositivo e vengono rimossi eliminando l’app.</p>
<p><strong>Acquisti.</strong> Sono gestiti da Apple. Non riceviamo nome, email o dati di pagamento.</p>
<p><strong>Contatti e diritti.</strong> Usiamo le email solo per risponderti. Per accedere ai tuoi dati o farli eliminare scrivi a <a href="mailto:{SUPPORT}">{SUPPORT}</a>. Puoi anche rivolgerti al Garante per la protezione dei dati personali.</p>
</div>
</div>
""")


# ---------------------------------------------------------------------------
# Sitemap: replace only the /spacekeep/ lines
# ---------------------------------------------------------------------------
def update_sitemap() -> None:
    path = ROOT / "sitemap.xml"
    text = path.read_text()
    lines = [l for l in text.splitlines() if f"{SITE}{BASE}" not in l]
    urls = [BASE, f"{BASE}blog/", f"{BASE}support/", f"{BASE}privacy/"] + [post_url(a["slug"]) for a in ARTICLES]
    new = [f"  <url><loc>{SITE}{u}</loc><lastmod>{UPDATED}</lastmod></url>" for u in urls]
    end = next(i for i, l in enumerate(lines) if "</urlset>" in l)
    lines[end:end] = new
    path.write_text("\n".join(lines) + "\n")


def write(rel: str, content: str) -> None:
    p = OUT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content)


def main() -> None:
    for a in ARTICLES:
        for s in a["related"]:
            assert s in BY_SLUG, f"{a['slug']}: unknown related {s}"
        assert len(a["description"]) <= 160, f"{a['slug']}: description {len(a['description'])} chars"
        assert len(a["seo_title"]) <= 62, f"{a['slug']}: title {len(a['seo_title'])} chars"
    write("index.html", landing())
    write("blog/index.html", blog_index())
    for a in ARTICLES:
        write(f"blog/{a['slug']}/index.html", post(a))
    write("support/index.html", support_page())
    write("privacy/index.html", privacy_page())
    update_sitemap()
    print(f"Built {4 + len(ARTICLES)} pages into {OUT}")


if __name__ == "__main__":
    main()
