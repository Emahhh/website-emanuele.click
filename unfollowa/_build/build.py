#!/usr/bin/env python3
"""Builds the static Unfollowa minisite at /unfollowa/.

Run from anywhere:  python3 unfollowa/_build/build.py
Writes plain HTML (no framework, no runtime JS except the screenshot strip), the same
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
UPDATED = "2026-12-09"
UPDATED_HUMAN = "9 December 2026"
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
        return '<span class="button store-soon">Coming soon to the App Store</span>'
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
    if landing:
        links = ('<a class="hide-sm" href="#how">How it works</a><a class="hide-sm" href="#privacy">Privacy</a>'
                 '<a class="hide-sm" href="#pricing">Pricing</a><a href="/unfollowa/blog/">Guides</a>')
    else:
        links = '<a href="/unfollowa/blog/">Guides</a><a class="hide-sm" href="/unfollowa/support/">Support</a>'
    return f"""<body>
<header class="site-header">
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


ICON = {  # Lucide-style strokes (ISC licence), drawn inline so there are no extra requests.
    "user-x": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="m17 8 5 5M22 8l-5 5"/>',
    "user-minus": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 11h-6"/>',
    "history": '<path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5M12 7v5l4 2"/>',
    "cloud": '<path d="M17.5 19H9a7 7 0 1 1 6.71-9h1.79a4.5 4.5 0 1 1 0 9Z"/>',
    "bell": '<path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/>',
    "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10"/><path d="m9 12 2 2 4-4"/>',
}


def icon(name: str) -> str:
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true" focusable="false">{ICON[name]}</svg>')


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
    "offers": [
        {"@type": "Offer", "name": "Free", "price": "0", "priceCurrency": "USD",
         "description": "Import your export and see a preview of who doesn’t follow you back."},
        {"@type": "Offer", "name": "Unfollowa Pro (yearly)", "price": "29.99", "priceCurrency": "USD",
         "description": "Full lists for every import, who unfollowed you on every import, searchable history. Auto-renewing yearly subscription."},
        {"@type": "Offer", "name": "One-time unlock", "price": "5.99", "priceCurrency": "USD",
         "description": "Unlocks a single list."},
    ],
    "author": AUTHOR,
}

APP_ABOUT = {"@type": "MobileApplication", "name": "Unfollowa", "operatingSystem": "iOS",
             "applicationCategory": "UtilitiesApplication", "url": f"{SITE}{BASE}"}

# ---------------------------------------------------------------------------
# Landing page
# ---------------------------------------------------------------------------
LANDING_FAQ = [
    ("Do I need to give Unfollowa my Instagram password?",
     "No. Unfollowa never asks for your Instagram username or password and never signs in to Instagram. You download your own data from Instagram (Instagram may ask you to confirm it’s you, on Instagram’s own page), then open the file in Unfollowa."),
    ("Can using Unfollowa get my Instagram account banned?",
     "Unfollowa doesn’t log in to your account, doesn’t automate anything and doesn’t follow or unfollow for you. It only reads the data file Instagram gives you. That’s the main difference from trackers that sign in as you. <a href=\"/unfollowa/blog/are-unfollow-apps-safe/\">More on whether unfollow apps are safe</a>."),
    ("How does it know who unfollowed me?",
     "Each import is a snapshot of your followers on the day you downloaded it. Import a newer export later and Unfollowa compares the two: anyone in the old list but not the new one is shown as having unfollowed you. Your first import is the starting point, so unfollows show up from your second import on."),
    ("Is it real-time?",
     "No, and no app that respects Instagram’s rules can be. Results are as fresh as your latest export. Unfollowa reminds you each week to download a new one, which takes a couple of minutes."),
    ("How long does Instagram take to prepare my data?",
     "Often a few minutes, sometimes a few hours, and longer for big accounts. Instagram emails you when it’s ready. Unfollowa can remind you to check. <a href=\"/unfollowa/blog/download-instagram-followers-data/\">Step-by-step guide</a>."),
    ("Where is my data stored?",
     "On your iPhone. If iCloud sync is on (the default), a copy is kept in your own private iCloud so your imports come back on a new phone. You can turn sync off and delete imports at any time. There’s no Unfollowa server. <a href=\"/unfollowa/privacy/\">Privacy policy</a>."),
    ("What’s free and what’s paid?",
     "Importing and a preview of who doesn’t follow you back are free. Unfollowa Pro ($29.99 a year) shows full lists for every import, who unfollowed you each time and your searchable history. If you only need one list, a one-time unlock is $5.99."),
    ("Does it work with private or large accounts?",
     "Yes. The export comes from your own account, so it includes your followers whether your account is public or private. Instagram may split very large follower lists across several files in the ZIP; Unfollowa reads them all."),
]


def landing() -> str:
    title = "Unfollowa: See Who Doesn’t Follow You Back on Instagram, No Login"
    desc = ("See who doesn’t follow you back and who unfollowed you on Instagram, without giving your password. "
            "It reads Instagram’s official data export on your iPhone.")
    webpage = {"@context": "https://schema.org", "@type": "WebPage", "name": "Unfollowa", "url": f"{SITE}{BASE}",
               "isPartOf": {"@type": "WebSite", "name": "emanuele.click", "url": f"{SITE}/"}}
    h = head(title=title, desc=desc, path=BASE, og_title="Unfollowa: who doesn’t follow you back, without your password",
             schema=[APP_SCHEMA, webpage, faq_schema(LANDING_FAQ)])

    strip = "".join(pic(f"store/{n}", alt, "(max-width:860px) 200px, 236px") for n, alt in [
        ("01-hero", "See who unfollowed you. No Instagram login. The Unfollowed you list in Unfollowa."),
        ("02-safe", "Safe for your account. Uses Instagram’s official data download: no password, no bots, no automation."),
        ("03-not-following-back", "Who doesn’t follow back? The list of profiles that don’t follow you back."),
        ("04-history", "Every change, tracked. Each import shows who unfollowed you and who’s new."),
        ("05-private", "Your data stays on your iPhone. Read on this iPhone, no password, delete anytime."),
        ("06-reminders", "A reminder on the lock screen: time to check who unfollowed you."),
    ])

    features = [
        ("user-x", "Who doesn’t follow you back", "Free preview",
         "Everyone you follow who doesn’t follow you, from your latest export. Tap a profile to open it in Instagram."),
        ("user-minus", "Who unfollowed you", "",
         "Import a newer export and Unfollowa compares it with the last one: who left, and when you noticed."),
        ("history", "Full history and search", "",
         "Every import is kept, so you can look back at any date and search any username across your history."),
        ("cloud", "iCloud sync", "",
         "Imports sync through your own private iCloud, so they’re on your other devices and survive a reinstall. On by default, off in one tap."),
        ("bell", "Reminders", "",
         "A nudge when your Instagram file is likely ready, and a weekly one to check again. Only if you turn them on."),
        ("shield", "No login, no bots", "",
         "Unfollowa never signs in to Instagram and never follows or unfollows for you. Your account is left alone."),
    ]
    feat_html = "".join(
        f'<li>{icon(i)}<h3>{esc(t)}{f" <span class=\"tag\">{tag}</span>" if tag else ""}</h3><p>{esc(p)}</p></li>'
        for i, t, tag, p in features)

    guides = "".join(f'<li><a href="/unfollowa/blog/{a["slug"]}/"><span>{esc(a["h1"])}</span></a></li>'
                     for a in ARTICLES[:8])

    body = f"""{header(landing=True)}
<main id="main">
<section>
<div class="wrap hero">
<div>
<p class="eyebrow">Instagram follower checker for iPhone</p>
<h1>See who doesn’t follow you back on Instagram, <span>without giving your password.</span></h1>
<p class="lead">Unfollowa reads <strong>Instagram’s own data export</strong> on your iPhone. No login, no bots, nothing that can put your account at risk. Import again later to see <strong>who unfollowed you.</strong></p>
<div class="cta-row">{badge(lazy=False)}</div>
<ul class="cta-note"><li>No Instagram login</li><li>Processed on your iPhone</li><li>Free preview</li></ul>
</div>
<div class="phone-wrap">
<div class="phone">{pic("screens/09-not-following-back", "Unfollowa’s Not following back list: 10 accounts from your latest import, each with its follow date.", "(max-width:860px) 260px, 290px", lazy=False, high=True)}</div>
<img class="mascot" src="/unfollowa/assets/mascot-212.webp" srcset="/unfollowa/assets/mascot-212.webp 212w, /unfollowa/assets/mascot-424.webp 424w" sizes="96px" width="212" height="300" alt="" decoding="async">
</div>
</div>
</section>

<section class="section" id="how" aria-labelledby="how-title">
<div class="wrap">
<h2 id="how-title">How it works.<br><span>Three steps, no password.</span></h2>
<p class="section-lead">Instagram lets everyone download a copy of their own data. Unfollowa turns that file into clear lists, and walks you through getting it.</p>
<ol class="steps">
<li><h3>Request your Instagram data</h3><p>In Instagram: <b>Accounts Center → Your information and permissions → Export your information</b>. Pick <b>Followers and following</b>, <b>All time</b> and <b>JSON</b>. Unfollowa shows you each tap.</p>{pic("screens/01-welcome", "Unfollowa’s first screen: see who doesn’t follow you back. Unfollowa reads the data export Instagram gives you. No login, and your data never leaves your phone.", "240px")}</li>
<li><h3>Import the ZIP</h3><p>Instagram emails you when the file is ready, usually within minutes to hours. Download it, then choose it in Unfollowa or share it from Files. No need to unzip.</p>{pic("screens/05-export-confirmation", "Unfollowa asks whether you requested your export, and offers to remind you when Instagram’s email is likely to arrive.", "240px")}</li>
<li><h3>See your results</h3><p>Your followers, who doesn’t follow you back, and from your second import on, who unfollowed you. All worked out on your iPhone.</p>{pic("screens/08-single-import", "Unfollowa’s dashboard after the first import: 21 followers, 19 following, and the Not following back list.", "240px")}</li>
</ol>
</div>
</section>

<section class="screens" aria-label="App screenshots" tabindex="0">
<div class="screens-track">{strip}</div>
</section>

<section class="section" id="features" aria-labelledby="features-title">
<div class="wrap">
<h2 id="features-title">Everything you wanted to know.<br><span>Nothing Instagram doesn’t give you.</span></h2>
<ul class="features">{feat_html}</ul>
</div>
</section>

<section class="section band" id="privacy" aria-labelledby="privacy-title">
<div class="wrap">
<h2 id="privacy-title">Your account stays yours.<br><span>Your lists stay on your phone.</span></h2>
<p class="section-lead">Most unfollower trackers ask you to sign in to Instagram inside their app, then check your account for you. That hands a third party your login, and automated access goes against Instagram’s Terms of Use. Unfollowa works the other way round.</p>
<div class="compare"><table>
<thead><tr><th scope="col"><span class="visually-hidden">Question</span></th><th scope="col" class="us">Unfollowa</th><th scope="col">Login-based trackers</th></tr></thead>
<tbody>
<tr><th scope="row">Asks for your Instagram password</th><td class="us yes">Never</td><td class="no">Yes, or a login inside the app</td></tr>
<tr><th scope="row">Signs in or acts on your account</th><td class="us yes">Never</td><td class="no">Yes, often in the background</td></tr>
<tr><th scope="row">Where your follower lists are processed</th><td class="us yes">On your iPhone</td><td class="no">Usually on the developer’s servers</td></tr>
<tr><th scope="row">Follower lists sent to the developer</th><td class="us yes">No, there’s no Unfollowa server</td><td class="no">Usually</td></tr>
<tr><th scope="row">Real-time updates</th><td class="us">No: as fresh as your last export</td><td>Sometimes, while Instagram allows it</td></tr>
</tbody></table></div>
<ul class="leaves">
<li><b>What leaves your iPhone</b>Profile pictures are loaded from Instagram for the accounts in your lists.</li>
<li><b>Purchases</b>RevenueCat checks your purchases with an anonymous ID. It never receives your follower lists.</li>
<li><b>Anonymous usage</b>PostHog receives anonymous usage events, like “import finished”. Never usernames or lists.</li>
<li><b>Your control</b>iCloud sync is optional. Delete one import or everything, any time, from Settings.</li>
</ul>
<p class="muted-note">Read the full <a href="/unfollowa/privacy/">privacy policy</a>, or why <a href="/unfollowa/blog/instagram-unfollower-tracker-without-login/">a tracker without login</a> is the safer kind.</p>
</div>
</section>

<section class="section" id="pricing" aria-labelledby="pricing-title">
<div class="wrap">
<h2 id="pricing-title">Simple pricing.<br><span>Try it free first.</span></h2>
<p class="section-lead">You see your own results before anything is for sale. No trial that turns into a charge.</p>
<ul class="plans">
<li><h3>Free</h3><p class="price">$0</p><p>See what Unfollowa finds in your export.</p><ul><li>Import as many exports as you like</li><li>Your follower and following counts</li><li>A preview of who doesn’t follow you back</li></ul></li>
<li class="best"><span class="badge">Best value</span><h3>Unfollowa Pro</h3><p class="price">$29.99<small> / year</small></p><p>For keeping an eye on things over time.</p><ul><li>Full lists for every import</li><li>Who unfollowed you, on every import</li><li>Searchable history</li></ul></li>
<li><h3>One-time unlock</h3><p class="price">$5.99</p><p>For a one-off check.</p><ul><li>Unlocks a single list</li><li>No subscription</li></ul></li>
</ul>
<p class="fine">Prices in US dollars; the App Store shows the price for your country. Pro renews yearly until you cancel in your iPhone’s Settings. Questions? See <a href="/unfollowa/support/">Support</a>.</p>
</div>
</section>

<section class="section" id="guides" aria-labelledby="guides-title">
<div class="wrap">
<h2 id="guides-title">Guides.</h2>
<p class="section-lead">Straight answers to what people ask about Instagram followers, written by the maker of Unfollowa. <a href="/unfollowa/blog/" style="color:var(--accent);text-decoration:underline;text-underline-offset:3px">All guides</a></p>
<ul class="guide-list">{guides}</ul>
</div>
</section>

<section class="section" id="questions" aria-labelledby="questions-title">
<div class="wrap faq">
<h2 id="questions-title">Questions</h2>
<div class="questions">{faq_html(LANDING_FAQ)}</div>
</div>
</section>

<section class="band final-cta">
<div class="wrap">
<img class="mascot-inline" src="/unfollowa/assets/mascot-212.webp" width="212" height="300" alt="" loading="lazy">
<h2>Know who’s still there.<br><span>Keep your password to yourself.</span></h2>
{badge()}
<p>Questions? <a href="mailto:{SUPPORT}?subject=Unfollowa">{SUPPORT}</a></p>
</div>
</section>
</main>
{FOOTER}
{STRIP_JS}
</body>
</html>"""
    return h + "\n" + body


STRIP_JS = """<script>
// The screenshot strip scrolls on its own as an endless loop, but the visitor is always
// in control: swiping, dragging, the wheel/trackpad or the keyboard take over at once,
// and auto-scroll resumes a few seconds after they stop. Reduced motion: a plain strip.
(() => {
  const strip = document.querySelector('.screens');
  const track = strip && strip.querySelector('.screens-track');
  if (!track || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  [...track.children].forEach(el => {
    const copy = el.cloneNode(true);
    copy.querySelectorAll('img').forEach(i => { i.alt = ''; i.loading = 'lazy'; });
    copy.setAttribute('aria-hidden', 'true');
    track.appendChild(copy);
  });
  strip.classList.add('auto');
  const SPEED = 0.045, RESUME_AFTER = 3000;
  let pos = 0, last = 0, hovering = false, holdUntil = 0, ours = -1, drag = null;
  const half = () => track.scrollWidth / 2;
  const hold = () => { holdUntil = performance.now() + RESUME_AFTER; };
  strip.addEventListener('scroll', () => {
    const x = strip.scrollLeft, h = half();
    if (Math.abs(x - ours) > 1) hold();
    if (x > h) strip.scrollLeft = x - h;
    else if (x < 1 && performance.now() < holdUntil) strip.scrollLeft = x + h;
    pos = strip.scrollLeft;
  }, { passive: true });
  ['wheel', 'touchstart', 'keydown', 'focusin'].forEach(e => strip.addEventListener(e, hold, { passive: true }));
  strip.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') hovering = true; });
  strip.addEventListener('pointerleave', () => { hovering = false; hold(); });
  strip.addEventListener('pointerdown', e => {
    if (e.pointerType !== 'mouse' || e.button !== 0) return;
    drag = { x: e.clientX, left: strip.scrollLeft };
    strip.classList.add('dragging');
  });
  addEventListener('pointermove', e => { if (drag) { strip.scrollLeft = drag.left - (e.clientX - drag.x); hold(); } });
  addEventListener('pointerup', () => { if (drag) { drag = null; strip.classList.remove('dragging'); hold(); } });
  strip.addEventListener('dragstart', e => e.preventDefault());
  const step = t => {
    const gap = last ? t - last : 0; last = t;
    const dt = gap > 1000 ? 0 : gap, h = half();
    if (!hovering && !drag && t > holdUntil && h > strip.clientWidth) {
      pos = (pos + dt * SPEED) % h; strip.scrollLeft = pos; ours = strip.scrollLeft;
    }
    requestAnimationFrame(step);
  };
  requestAnimationFrame(step);
})();
</script>"""

# ---------------------------------------------------------------------------
# Blog
# ---------------------------------------------------------------------------
CTA_CARD = f"""<aside class="cta-card" aria-label="Get Unfollowa">
<img class="app-icon" src="/unfollowa/assets/icon-64.png" width="56" height="56" alt="">
<p><strong>Unfollowa for iPhone</strong>See who doesn’t follow you back and who unfollowed you. No Instagram login. Free preview.</p>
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
<h1>Guides.<br><span>Your Instagram followers, explained.</span></h1>
<p class="section-lead">Short answers first, honest steps, and no tricks that put your account at risk. Written by the maker of Unfollowa.</p>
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
    ("How do I restore Pro on a new iPhone?",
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
             desc="Help with Unfollowa: Instagram export problems, importing the ZIP, comparisons, iCloud sync, restoring purchases and cancelling a subscription.",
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
<p>You download your data from Instagram yourself and choose the ZIP file in the App, or share it to the App. The App reads it <strong>on your device</strong> and keeps only the follower and following lists (usernames, profile links and the dates in the export). We never receive, collect or see your export or your lists.</p>
<h2>Where your imports are kept</h2>
<p>On your iPhone, as files protected by iOS. With <strong>iCloud sync</strong> on (the default), a copy is also kept in your own private iCloud, so your imports are on your other devices and come back after a reinstall. That copy is stored by Apple in your iCloud account; we can’t access it. You can turn sync off in Settings. You can also save a backup file yourself; where it goes is up to you.</p>
<h2>What leaves the App</h2>
<ul>
<li><strong>Profile pictures.</strong> To show pictures for the accounts in your lists, the App requests them from Instagram. Those requests go from your device to Instagram and include the usernames being looked up, like visiting those profiles in a browser. They don’t include your login, because the App doesn’t have it.</li>
<li><strong>Purchases.</strong> Purchases and subscriptions are processed by Apple. We use RevenueCat to check whether you have Pro or an unlock. RevenueCat receives an anonymous app user ID, your purchase history and basic device information (such as iOS version and country). See <a href="https://www.revenuecat.com/privacy/">RevenueCat’s privacy policy</a>.</li>
<li><strong>Anonymous usage analytics.</strong> We use PostHog to understand how the App is used, for example that an import finished or a screen was opened. Events carry the same anonymous ID and never include Instagram usernames, profile names, file names, export contents or follower lists. See <a href="https://posthog.com/privacy">PostHog’s privacy policy</a>.</li>
</ul>
<p>None of these services receive your follower lists.</p>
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
<p>Ultimo aggiornamento: 9 dicembre 2026.</p>
<p>In breve: l’App legge l’esportazione dei dati di Instagram sul tuo iPhone, non chiede mai la password di Instagram e non esiste un server di Unfollowa: le tue liste di follower non vengono mai caricate da noi.</p>
<p><strong>Esportazione di Instagram.</strong> Scarichi tu i dati da Instagram e scegli il file ZIP nell’App. L’App lo legge <strong>sul dispositivo</strong> e conserva solo le liste di follower e di persone seguite. Non riceviamo né vediamo mai i tuoi dati.</p>
<p><strong>Dove sono salvati.</strong> Sul tuo iPhone. Con la sincronizzazione iCloud attiva (predefinita) una copia è conservata nel tuo iCloud privato; puoi disattivarla nelle Impostazioni.</p>
<p><strong>Cosa esce dall’App.</strong> Le foto profilo vengono richieste a Instagram per gli account nelle tue liste. RevenueCat gestisce la verifica degli acquisti con un ID anonimo. PostHog riceve eventi d’uso anonimi. Nessuno di questi servizi riceve le tue liste di follower.</p>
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
