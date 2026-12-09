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
UPDATED = PUBLISHED
SUPPORT = "support@emanuele.click"
TWITTER = "@emanuele_click"
OG_IMAGE = f"{SITE}{BASE}assets/og.jpg"
OG_ALT = "SpaceKeep: Free up space. Keep every memory. App screenshots of swipe review and video compression on a violet background."
BADGE = "https://thumb.wikimedia.org/wikipedia/commons/thumb/3/3c/Download_on_the_App_Store_Badge.svg/500px-Download_on_the_App_Store_Badge.svg.png"
AUTHOR = {"@type": "Person", "name": "Emanuele", "url": f"{SITE}/"}

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "spacekeep"
BY_SLUG = {a["slug"]: a for a in ARTICLES}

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
    "check": '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M4.5 10.5l3.5 3.5 7.5-8"/></svg>',
    "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><rect x="6" y="2.5" width="12" height="19" rx="3"/><path d="M10.5 18.5h3"/></svg>',
    "lock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><rect x="4.5" y="10.5" width="15" height="10.5" rx="2.5"/><path d="M8 10.5V7.5a4 4 0 0 1 8 0v3"/></svg>',
    "infinity": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M12 12c-2-2.7-3.6-4-5.4-4a4 4 0 0 0 0 8c1.8 0 3.4-1.3 5.4-4zm0 0c2 2.7 3.6 4 5.4 4a4 4 0 0 0 0-8c-1.8 0-3.4 1.3-5.4 4z"/></svg>',
    "apple": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false"><path d="M16.4 12.6c0-2.4 2-3.5 2-3.6-1.1-1.6-2.8-1.8-3.4-1.8-1.4-.1-2.8.9-3.5.9-.7 0-1.8-.8-3-.8-1.6 0-3 .9-3.8 2.3-1.6 2.8-.4 6.9 1.2 9.2.8 1.1 1.7 2.4 2.9 2.3 1.2 0 1.6-.7 3-.7s1.8.7 3 .7c1.3 0 2.1-1.1 2.8-2.3.9-1.3 1.3-2.6 1.3-2.6s-2.5-1-2.5-3.6zM14.1 5.6c.6-.8 1.1-1.8 1-2.9-.9 0-2.1.6-2.7 1.4-.6.7-1.1 1.8-1 2.8 1 .1 2.1-.5 2.7-1.3z"/></svg>',
}


def store_cta(where: str = "") -> str:
    """App Store badge once the listing exists; a clearly labelled placeholder until then."""
    if APP_STORE_URL:
        lazy = '' if where == "hero" else ' loading="lazy"'
        return (f'<a class="store-badge" href="{APP_STORE_URL}"><img src="{BADGE}" alt="Download SpaceKeep on the App Store" '
                f'width="144" height="48"{lazy}></a>')
    # PLACEHOLDER: no App Store link yet (see APP_STORE_ID above).
    return f'<span class="button{" light" if where == "light" else ""}" data-placeholder="app-store">{ICON["apple"]}Coming soon to the App Store</span>'


def nav_cta() -> str:
    if APP_STORE_URL:
        return f'<a class="button small" href="{APP_STORE_URL}">Get the app</a>'
    return f'<a class="button small" href="{BASE}#download">Get the app</a>'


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
<meta name="theme-color" content="#ffffff">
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
    links = ('<a class="hide-sm" href="#features">Features</a><a class="hide-sm" href="#questions">Questions</a>' if landing
             else "")
    return f"""<header class="site-header">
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
    ("What does SpaceKeep do?", "It helps you free up iPhone storage from your photo library. Swipe through your photos day by day to keep or delete them, compress large videos into smaller copies, convert large photos to HEIC, keep the best shot from sets of similar photos, and clear duplicates, screenshots and screen recordings."),
    ("Will I lose photos or videos?", "Not unless you choose to. Nothing is deleted until you confirm on a review screen, and deleted items go to Recently Deleted in Photos, where they stay for 30 days. Compressed copies are checked before they’re saved, and you decide when the originals go."),
    ("Are my photos uploaded?", "No. SpaceKeep analyses your library on your iPhone. Your photos and videos are never uploaded."),
    ("How much does it cost?", "SpaceKeep is a free download, and the free version includes 3 compressions. SpaceKeep Pro is a one-time purchase that unlocks unlimited compression and works with Family Sharing. There’s no subscription and no ads."),
    ("Does compression keep HDR, the date and the location?", "Yes. Videos are re-encoded with HEVC at High, Balanced or Compact quality. HDR and Dolby Vision are preserved, all audio tracks are passed through, and each copy keeps the original’s date, location, favourite flag and albums."),
    ("How does it pick the best photo?", "SpaceKeep uses Apple’s Vision framework to find sets of near-identical photos, then keeps the sharpest one at full quality. You can pick a different one before anything is removed."),
    ("Does it work with iCloud Photos?", "Yes. SpaceKeep works on your Photos library, so the changes you confirm sync like any change you make in Photos."),
    ("Which iPhones does it work on?", "Any iPhone running iOS 26 or later."),
]


def landing() -> str:
    title = "SpaceKeep: Free Up iPhone Storage Without Losing a Memory"
    desc = ("iPhone storage cleaner that keeps your memories: swipe to clean up, compress videos with HDR, date and "
            "location kept, keep the best shot. On device. Pay once.")
    app_ld = {
        "@context": "https://schema.org", "@type": "MobileApplication",
        "name": "SpaceKeep", "operatingSystem": "iOS 26.0 or later",
        "applicationCategory": "UtilitiesApplication", "applicationSubCategory": "Storage cleaner",
        "url": SITE + BASE,
        "description": "Free up iPhone storage without losing a memory. Swipe to keep or delete, compress videos with HEVC while keeping HDR, date, location and albums, keep the best shot from similar photos, and review everything before it’s deleted. Analysed on device.",
        "image": f"{SITE}{BASE}assets/icon-180.png",
        "screenshot": [f"{SITE}{BASE}assets/screens/{n}-720.webp" for n in ("01-hero", "02-swipe", "03-shrink", "04-best-shot", "05-review", "06-private")],
        "featureList": [
            "Swipe right to keep, left to delete, with undo",
            "Review by day, by events or On This Day",
            "HEVC video compression at High, Balanced or Compact quality",
            "Keeps HDR, Dolby Vision, all audio tracks, date, location, favourite flag and albums",
            "Large photos converted to HEIC",
            "Similar photos with the sharpest shot kept automatically",
            "Duplicates, screenshots and screen recordings",
            "Review before anything is deleted",
            "Analysed on device; photos never uploaded",
        ],
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD",
                   "description": "Free download with 3 compressions. SpaceKeep Pro is a one-time in-app purchase for unlimited compression, with Family Sharing."},
        "author": AUTHOR,
    }
    if APP_STORE_URL:
        app_ld["downloadUrl"] = app_ld["installUrl"] = APP_STORE_URL
    page_ld = {"@context": "https://schema.org", "@type": "WebPage", "name": "SpaceKeep", "url": SITE + BASE,
               "isPartOf": {"@type": "WebSite", "name": "emanuele.click", "url": f"{SITE}/"}}
    preload = ('<link rel="preload" as="image" type="image/avif" href="/spacekeep/assets/screens/01-hero-360.avif" '
               'imagesrcset="/spacekeep/assets/screens/01-hero-360.avif 360w, /spacekeep/assets/screens/01-hero-720.avif 720w" '
               'imagesizes="340px" fetchpriority="high">\n')
    guides = "".join(f'<li><a href="{post_url(a["slug"])}"><span>{e(a["title"])}</span></a></li>' for a in ARTICLES)
    check = ICON["check"]
    out = head(title=title, description=desc, path=BASE, og_title="SpaceKeep: Free up space. Keep every memory.",
               ld=(app_ld, page_ld, faq_ld(LANDING_FAQ)), preload=preload)
    out += header(landing=True)
    out += f"""
<main id="main">
<section class="hero-band">
<div class="wrap hero">
<div>
<p class="eyebrow">iPhone storage cleaner</p>
<h1>Free up space.<br><span class="serif grad">Keep every memory.</span></h1>
<p class="lead">SpaceKeep finds what’s filling your iPhone and helps you <strong>shrink it or clear it</strong>: big videos, near-identical shots, duplicates and old screenshots. Nothing is deleted until you say so.</p>
<div class="cta-row" id="download">{store_cta("hero")}</div>
<ul class="trust" aria-label="Promises">
<li>{check}Analysed on your iPhone</li>
<li>{check}Review before delete</li>
<li>{check}Pay once, no subscription</li>
</ul>
</div>
<div class="hero-shot">{picture("01-hero", "SpaceKeep's Space screen: 92.6 GB free of 256 GB, a storage bar for photos, videos and other, and a 21.4 GB freed badge over a fan of photos. Free up space. Keep every memory.", "340px", eager=True)}</div>
</div>
</section>

<section class="section" aria-labelledby="ways-title">
<div class="wrap">
<h2 id="ways-title">Two ways to make room.<br><span class="serif grad">You choose which.</span></h2>
<p class="section-lead">The Space tab shows what your photo library weighs and splits the work in two: shrink what you want to keep, remove what you don’t need.</p>
<div class="ways">
<div class="way">
<h3 class="c-shrink">Shrink</h3>
<p>Keeps everything. Same photos and videos, smaller files.</p>
<ul>
<li>Videos <span>HEVC, HDR kept</span></li>
<li>Large photos <span>converted to HEIC</span></li>
<li>Similar photos</li>
<li>Screenshots</li>
<li>Screen recordings</li>
</ul>
</div>
<div class="way">
<h3 class="c-delete">Remove</h3>
<p>Clears what you won’t miss, after you’ve checked it.</p>
<ul>
<li>Duplicates</li>
<li>Similar photos <span>best shot kept</span></li>
<li>Screenshots</li>
<li>Screen recordings</li>
</ul>
</div>
</div>
</div>
</section>

<section class="section tint" id="features" aria-labelledby="swipe-title">
<div class="wrap feature">
<div class="feature-copy">
<p class="eyebrow">Moments</p>
<h2 id="swipe-title">Clean up in<br><span class="serif c-keep">minutes, not hours.</span></h2>
<p>Go through your photos <strong>day by day</strong>, by events, or <strong>On This Day</strong>. Swipe right to keep, left to delete. Changed your mind? Undo.</p>
<p>For videos and large photos, a third button <strong>shrinks</strong> them instead of deleting. And when you’d rather clear a whole day, the <strong>Library</strong> grid has multi-select.</p>
</div>
<div class="shot-wrap">{picture("02-swipe", "SpaceKeep's review screen for June 2024, photo 13 of 248: a photo card flies off to the right with a green Keep heart above Delete, Compress and Keep buttons. Clean up in minutes, not hours.", "(max-width:600px) 78vw, 320px", cls="shot")}</div>
</div>
</section>

<section class="section" aria-labelledby="shrink-title">
<div class="wrap feature flip">
<div class="feature-copy">
<p class="eyebrow">Video compression</p>
<h2 id="shrink-title">Same videos.<br><span class="serif c-shrink">Smaller files.</span></h2>
<p>Videos are re-encoded with <strong>HEVC</strong> at the quality you pick. Every copy is checked before it’s saved, and <strong>you decide when the originals go</strong>.</p>
<ul class="pills" aria-label="Quality options"><li>High</li><li>Balanced</li><li>Compact</li></ul>
<ul class="checks">
<li>{check}HDR and Dolby Vision preserved</li>
<li>{check}Every audio track passed through</li>
<li>{check}Original date, location, favourite flag and albums</li>
</ul>
<p><a href="{post_url("compress-videos-on-iphone")}">How video compression on iPhone works</a></p>
</div>
<div class="shot-wrap">{picture("03-shrink", "A 4K HDR concert video in SpaceKeep with a size meter: 1.9 GB before, 620 MB after, minus 68 percent, with HDR and date and place kept. Same videos. Smaller files. Sizes are an example.", "(max-width:600px) 78vw, 320px", cls="shot")}</div>
</div>
</section>

<section class="section tint" aria-labelledby="best-title">
<div class="wrap feature">
<div class="feature-copy">
<p class="eyebrow">Similar photos</p>
<h2 id="best-title">Your best shot,<br><span class="serif c-keep">picked for you.</span></h2>
<p>SpaceKeep finds sets of near-identical photos (bursts, retakes, the same view six times) using Apple’s Vision framework on your iPhone.</p>
<p>The <strong>sharpest shot is picked automatically</strong> and kept at full quality. Prefer another one? Tap it. Exact duplicates are found too.</p>
</div>
<div class="shot-wrap">{picture("04-best-shot", "A mountain river photo marked Best shot in SpaceKeep, above three near-duplicates marked for removal: remove 3 near-duplicates, 14.6 MB. Your best shot, picked for you.", "(max-width:600px) 78vw, 320px", cls="shot")}</div>
</div>
</section>

<section class="section" aria-labelledby="review-title">
<div class="wrap feature flip">
<div class="feature-copy">
<p class="eyebrow">Review</p>
<h2 id="review-title">Nothing goes<br><span class="serif c-delete">until you say so.</span></h2>
<p>Swiping only marks photos. Before anything is deleted, you see <strong>everything you marked</strong> in one place, and can tap any photo to keep it after all.</p>
<p>Confirmed deletions go to <strong>Recently Deleted</strong> in Photos, where they stay for 30 days.</p>
</div>
<div class="shot-wrap">{picture("05-review", "SpaceKeep's review summary for June 2024: 3.2 GB ready to free, 201 kept, 18 to compress, 29 to delete, one photo tapped back to Kept, a Confirm button and a note that Recently Deleted keeps items for 30 days. Nothing goes until you say so.", "(max-width:600px) 78vw, 320px", cls="shot")}</div>
</div>
</section>

<section class="section dark" aria-labelledby="private-title">
<div class="wrap">
<h2 id="private-title">Private by design.<br><span class="serif soft">Pay once.</span></h2>
<p class="section-lead">Your library is personal. SpaceKeep treats it that way, and doesn’t charge you every week to clean it.</p>
<ul class="promises">
<li>{ICON["phone"]}<h3>Analysed on your iPhone</h3><p>Photos and videos are analysed and compressed on device. They’re never uploaded.</p></li>
<li>{ICON["lock"]}<h3>You confirm every delete</h3><p>A review step before anything goes, and 30 days in Recently Deleted after.</p></li>
<li>{ICON["infinity"]}<h3>No subscription, no ads</h3><p>The upgrade is a one-time purchase, shared with your family through Family Sharing.</p></li>
</ul>
<div class="price">
<div class="plan"><h3>SpaceKeep</h3><p class="what">Free download</p><ul><li>Swipe review, undo and review screen</li><li>Similar photos with best shot</li><li>Duplicates, screenshots, screen recordings</li><li>3 compressions to try</li></ul></div>
<div class="plan pro"><h3>SpaceKeep Pro</h3><p class="what">One-time purchase</p><ul><li>Unlimited compression</li><li>Family Sharing</li><li>Pay once, keep it</li></ul></div>
</div>
</div>
</section>

<section class="section" id="guides" aria-labelledby="guides-title">
<div class="wrap">
<h2 id="guides-title">Guides.</h2>
<p class="section-lead">Honest how-tos for a full iPhone. Built-in iOS fixes first.</p>
<ul class="guide-list">{guides}</ul>
</div>
</section>

<section class="section" id="questions" aria-labelledby="questions-title">
<div class="wrap faq">
<h2 id="questions-title">Questions</h2>
<div class="questions">
{details(LANDING_FAQ)}
</div>
</div>
</section>

<section class="final-cta" aria-labelledby="final-title">
<div class="wrap">
<img class="app-icon" src="{BASE}assets/icon-192.webp" width="80" height="80" alt="" loading="lazy">
<h2 id="final-title">Make room for new memories.<br><span class="serif">Keep the old ones.</span></h2>
{store_cta("light")}
<p>Free on iPhone with iOS 26 or later. Questions? <a href="mailto:{SUPPORT}?subject=SpaceKeep">{SUPPORT}</a></p>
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
<h1>Guides.<br><span class="serif grad">More space, same memories.</span></h1>
<p class="section-lead">Short answers first, then the built-in iOS steps, then the faster way. Written by Emanuele, the maker of SpaceKeep.</p>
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
<p><strong>SpaceKeep</strong>Free up iPhone storage without losing a memory. On device, review before delete, pay once.</p>
{store_cta() if APP_STORE_URL else f'<a class="button light" href="{BASE}">See how it works</a>'}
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
# Sitemap: replace only the /spacekeep/ lines
# ---------------------------------------------------------------------------
def update_sitemap() -> None:
    path = ROOT / "sitemap.xml"
    text = path.read_text()
    lines = [l for l in text.splitlines() if f"{SITE}{BASE}" not in l]
    urls = [BASE, f"{BASE}blog/"] + [post_url(a["slug"]) for a in ARTICLES]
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
    update_sitemap()
    print(f"Built {2 + len(ARTICLES)} pages into {OUT}")


if __name__ == "__main__":
    main()
