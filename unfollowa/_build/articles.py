"""Article content for the Unfollowa guides. Edited by hand; build.py renders it.

Each article: slug, title (<title>, ≤70 chars), h1, description (meta, ≤160 chars),
dek, answer (the "Short answer" box), minutes, card (one line for related lists),
body (HTML; h2s need ids for the table of contents; "{CTA}" places the app card),
faq [(question, answer html)], related [slugs].

Facts only: Instagram has no unfollower list or unfollow notification; the official
export is the only way to get your full lists without a third party signing in.
No invented numbers. Instagram menu names change, so steps say so where it matters.
"""

EXPORT_STEPS = """<ol>
<li>Open Instagram, go to your <strong>profile</strong> and tap the <strong>menu</strong> (☰) in the top corner.</li>
<li>Tap <span class="path">Accounts Center</span>, then <span class="path">Your information and permissions</span>.</li>
<li>Tap <span class="path">Export your information</span>, then <span class="path">Create export</span>.</li>
<li>Choose the Instagram profile you want to check, then <span class="path">Export to device</span>.</li>
<li>Under the information to include, pick <strong>only</strong> <span class="path">Followers and following</span>. A smaller export is ready sooner.</li>
<li>Set <span class="path">Date range</span> to <strong>All time</strong> and <span class="path">Format</span> to <strong>JSON</strong>. Media quality doesn’t matter here.</li>
<li>Tap <span class="path">Start export</span>. Instagram may ask for your password on its own screen to confirm it’s you.</li>
</ol>"""

ARTICLES = [
    {
        "slug": "how-to-see-who-unfollowed-you-on-instagram",
        "title": "How to See Who Unfollowed You on Instagram (No Login)",
        "h1": "How to see who unfollowed you on Instagram",
        "description": "Instagram doesn’t show who unfollowed you. Here are the three ways that work, which one is safe, and how to do it without giving any app your password.",
        "dek": "Instagram doesn’t tell you, and it doesn’t keep a list. Here’s what actually works, and which methods to avoid.",
        "answer": "Instagram has no “unfollowed you” list or notification. To see who unfollowed you, compare your followers at two points in time. The safe way is Instagram’s own data export: download it now, download it again later, and compare the two lists by hand or with an app like <a href=\"/unfollowa/\">Unfollowa</a> that reads the files on your phone without your password.",
        "minutes": 6,
        "card": "Three methods that work, and the one to avoid.",
        "body": """
<h2 id="why">Why Instagram doesn’t show you</h2>
<p>Instagram notifies you when someone <strong>follows</strong> you, but not when they leave. There’s no history of past followers in the app either: your Followers list only shows who follows you right now. So to know who unfollowed you, you need a record of who followed you <em>before</em>, and something to compare it with.</p>
<p>That’s the key to every method below. The difference is where that “before” list comes from, and who gets access to your account to make it.</p>

<h2 id="method-1">Method 1: check one person by hand</h2>
<p>If you suspect one particular person, you can check without any tools:</p>
<ol>
<li>Open their profile.</li>
<li>Tap <strong>Following</strong> and search for your username.</li>
<li>If you’re not there, they don’t follow you (any more).</li>
</ol>
<p>This only works if you can see their Following list (their account is public, or private and you follow them), and only for one person at a time. It also can’t tell you <em>when</em> they left, or whether they ever followed you at all.</p>

<h2 id="method-2">Method 2: compare two Instagram data exports</h2>
<p>Instagram lets anyone download a copy of their own data, including the full list of followers and accounts they follow. That file is a snapshot of the day you download it. Two snapshots, compared, show exactly who left in between.</p>
<ol>
<li><strong>Download your followers data today.</strong> In Instagram, go to Accounts Center → Your information and permissions → Export your information, and choose Followers and following, All time, JSON. The full walkthrough is in <a href="/unfollowa/blog/download-instagram-followers-data/">how to download your Instagram followers data</a>.</li>
<li><strong>Keep that file.</strong> It’s your baseline.</li>
<li><strong>Download a new export later</strong>: next week, next month, whenever you want to check.</li>
<li><strong>Compare the followers in both.</strong> Anyone in the old list who’s missing from the new one has unfollowed you, deactivated, or changed their username.</li>
</ol>
<p>You can compare the lists yourself, since the files are plain text (<a href="/unfollowa/blog/instagram-followers-json-files-explained/">what’s inside the files</a>), but with more than a few dozen followers that gets slow. This is the part an app should do for you.</p>
{CTA}
<h2 id="with-unfollowa">Doing it with Unfollowa</h2>
<figure>
<picture><source type="image/avif" srcset="/unfollowa/assets/store/04-history-360.avif 360w, /unfollowa/assets/store/04-history-720.avif 720w" sizes="230px"><img src="/unfollowa/assets/store/04-history-360.webp" srcset="/unfollowa/assets/store/04-history-360.webp 360w, /unfollowa/assets/store/04-history-720.webp 720w" sizes="230px" width="360" height="782" alt="Unfollowa comparing two imports: 3 unfollowed you, 12 new followers, and the history of one account." class="flat" loading="lazy" decoding="async"></picture>
<figcaption><strong>Every change, tracked</strong>Each new import is compared with the one before, so you see who left since your last check.</figcaption>
</figure>
<p>Unfollowa is an iPhone app built around method 2. It reads the ZIP Instagram gives you, on your phone, and keeps every import. When you import a newer export, it compares it with the previous one and lists who unfollowed you. It never asks for your Instagram login, and there’s no Unfollowa server your lists are sent to.</p>
<p>It also reminds you when your export is likely ready and, once a week, to check again, so the comparisons keep coming without you having to remember.</p>
<p class="note">One honest limit, true of every export-based method: <strong>your first export is the starting point.</strong> It can’t tell you who unfollowed you last year, because Instagram’s export only contains your current followers. Unfollows show up from your second import onwards.</p>

<h2 id="method-3">Method 3: login-based tracker apps (and why to skip them)</h2>
<p>Many “unfollowers” apps ask you to log in to Instagram inside the app. They then check your account on your behalf, often repeatedly in the background, and store your lists on their servers.</p>
<ul>
<li><strong>You’re handing over your login.</strong> Whoever runs the app can act as you.</li>
<li><strong>It goes against Instagram’s rules.</strong> Instagram’s Terms of Use don’t allow collecting information in an automated way without its permission, and Instagram actively blocks this kind of access. That can mean security checks, temporary blocks or a locked account.</li>
<li><strong>They stop working.</strong> When Instagram changes something, these apps break, sometimes after you’ve paid.</li>
</ul>
<p>More detail in <a href="/unfollowa/blog/are-unfollow-apps-safe/">are unfollow apps safe?</a>, and what to do if you’ve already used one in <a href="/unfollowa/blog/gave-instagram-password-to-an-app/">I gave my Instagram password to an app</a>.</p>

<h2 id="not-an-unfollow">When it isn’t really an unfollow</h2>
<p>Someone disappearing from your followers doesn’t always mean they chose to unfollow you:</p>
<ul>
<li><strong>They deactivated or deleted their account.</strong> Deactivated accounts vanish from follower lists until they come back.</li>
<li><strong>They changed their username.</strong> In a comparison, that can look like one unfollow plus one new follower.</li>
<li><strong>Instagram removed the account</strong> as spam or fake.</li>
<li><strong>They blocked you</strong>, or <strong>you removed them</strong> as a follower.</li>
</ul>
<p>Before reading too much into it, open the profile. If it says the page isn’t available, it’s probably one of the first three. There’s more on this in <a href="/unfollowa/blog/why-did-my-instagram-followers-drop/">why your Instagram followers dropped</a>.</p>
""",
        "faq": [
            ("Can you see who unfollowed you on Instagram?", "Not in the Instagram app itself. You can check one person’s Following list by hand, or compare two downloads of your Instagram data to see everyone who left between them."),
            ("Does Instagram tell you when someone unfollows you?", "No. Instagram notifies you about new followers, not about unfollows. <a href=\"/unfollowa/blog/does-instagram-notify-when-you-unfollow/\">More on what Instagram does and doesn’t notify</a>."),
            ("Can I see who unfollowed me in the past?", "Only from the point you have a record. Instagram’s export lists your current followers, so the first export you download becomes your baseline, and unfollows show up when you compare a later one."),
            ("Is there a way to see who unfollowed me without an app?", "Yes. Download your followers data twice, some time apart, and compare the two followers lists. It’s free, but slow by hand if you have many followers."),
        ],
        "related": ["instagram-unfollower-tracker-without-login", "download-instagram-followers-data", "who-doesnt-follow-you-back-on-instagram"],
    },
    {
        "slug": "who-doesnt-follow-you-back-on-instagram",
        "title": "How to See Who Doesn’t Follow You Back on Instagram",
        "h1": "How to see who doesn’t follow you back on Instagram",
        "description": "Find everyone you follow on Instagram who doesn’t follow you back: the manual way, the data-export way, and a quick way on iPhone that needs no password.",
        "dek": "Your Followers and Following lists hold the answer. The trick is comparing them without spending an evening scrolling.",
        "answer": "Compare your Following list with your Followers list: anyone in the first but not the second doesn’t follow you back. Instagram doesn’t do this for you. With a few hundred accounts it’s quickest to download your Instagram data (Followers and following, JSON) and let an app like <a href=\"/unfollowa/\">Unfollowa</a> compare the lists on your iPhone, without your password.",
        "minutes": 5,
        "card": "Compare Following with Followers, without the scrolling.",
        "body": """
<h2 id="manual">The manual way</h2>
<p>For a small account, you can do this in Instagram itself:</p>
<ol>
<li>Go to your profile and tap <strong>Following</strong>.</li>
<li>Open each account and look at whether it follows you. If someone follows you and you don’t follow them back, Instagram shows a <strong>Follow back</strong> button; when you both follow each other, there’s no label, so the reliable check is their Following list.</li>
<li>Note down anyone who doesn’t follow you.</li>
</ol>
<p>It works, but it doesn’t scale. If you follow 500 accounts, that’s 500 profiles to open. Instagram doesn’t offer a filter for “doesn’t follow me back”.</p>

<h2 id="export">The data-export way</h2>
<p>Instagram’s data export includes both lists in full: <code>followers_1.json</code> (people who follow you) and <code>following.json</code> (people you follow). Anyone in <code>following.json</code> who isn’t in the followers file doesn’t follow you back.</p>
<p>Getting the export takes a few taps (<a href="/unfollowa/blog/download-instagram-followers-data/">step-by-step guide</a>) and Instagram emails you when it’s ready. Then you need something to compare the two files, which brings us to the quick way.</p>
{CTA}
<h2 id="iphone">The quick way on iPhone</h2>
<figure>
<picture><source type="image/avif" srcset="/unfollowa/assets/screens/09-not-following-back-360.avif 360w, /unfollowa/assets/screens/09-not-following-back-720.avif 720w" sizes="230px"><img src="/unfollowa/assets/screens/09-not-following-back-360.webp" srcset="/unfollowa/assets/screens/09-not-following-back-360.webp 360w, /unfollowa/assets/screens/09-not-following-back-720.webp 720w" sizes="230px" width="360" height="782" alt="Unfollowa’s Not following back list: 10 accounts, each with the date you followed them." loading="lazy" decoding="async"></picture>
<figcaption><strong>Not following back</strong>Every account you follow that doesn’t follow you, with the date you followed it.</figcaption>
</figure>
<ol>
<li>Request your export in Instagram: Followers and following, All time, JSON. Unfollowa shows you each step with a short video that keeps playing over Instagram.</li>
<li>When Instagram’s email arrives, download the ZIP.</li>
<li>Open Unfollowa and choose the ZIP (or share it to Unfollowa from Files).</li>
<li>Open <strong>Not following back</strong>.</li>
</ol>
<p>The free version shows a preview of the list. Unfollowa Pro or a one-time unlock shows all of it. Tap any profile to open it in Instagram, where you can unfollow if you want to. Unfollowa never unfollows anyone for you, which keeps your account clear of automated actions.</p>

<h2 id="before-you-unfollow">Before you unfollow everyone on the list</h2>
<ul>
<li><strong>Brands, creators and public figures</strong> almost never follow back. That’s normal, and probably why you followed them.</li>
<li><strong>Don’t mass-unfollow in one go.</strong> Instagram limits how many actions you can take in a short time, and lots of unfollows at once can get your actions temporarily blocked. Spread them out.</li>
<li><strong>Check new follows.</strong> If you followed someone yesterday, they may not have seen it yet.</li>
</ul>

<h2 id="unfollowed">Who doesn’t follow back vs. who unfollowed you</h2>
<p>These are different questions. “Doesn’t follow you back” needs one export. “Unfollowed you” means someone used to follow you and stopped, so it needs two exports from different days to compare. Unfollowa does both: import again in a week and it shows who left. See <a href="/unfollowa/blog/how-to-see-who-unfollowed-you-on-instagram/">how to see who unfollowed you</a>.</p>
""",
        "faq": [
            ("Does Instagram show who doesn’t follow you back?", "No. Instagram has no filter for it. You can check profiles one by one, or compare your Followers and Following lists from Instagram’s data export."),
            ("Is it safe to use an app to see who doesn’t follow me back?", "It depends on how the app gets your lists. Apps that ask for your Instagram login carry real risks. Apps that read Instagram’s official export file, like Unfollowa, never touch your account."),
            ("Why doesn’t the count match Instagram?", "The export is a snapshot from the moment you requested it, and Instagram’s on-screen counts can include accounts that are deactivated or hidden from lists. Small differences are normal."),
        ],
        "related": ["how-to-see-who-unfollowed-you-on-instagram", "download-instagram-followers-data", "instagram-followers-json-files-explained"],
    },
    {
        "slug": "instagram-unfollower-tracker-without-login",
        "title": "Instagram Unfollower Tracker Without Login: How It Works",
        "h1": "Instagram unfollower tracker without login",
        "description": "How an unfollower tracker can work without your Instagram password, what “no login” should really mean, and how to check an app’s claim before you use it.",
        "dek": "“No login” is the most important thing an unfollower app can promise. It’s also the easiest to fake. Here’s how to tell.",
        "answer": "A real no-login tracker never asks for your Instagram username and password and never shows an Instagram sign-in screen inside the app. Instead, you download your own data from Instagram and give the app that file. <a href=\"/unfollowa/\">Unfollowa</a> works this way: it reads the export on your iPhone and compares imports over time to show who unfollowed you.",
        "minutes": 5,
        "card": "What “no login” should mean, and how to check it.",
        "body": """
<h2 id="how">How a tracker can work without your login</h2>
<p>A tracker needs your followers list. There are only two ways to get it:</p>
<ol>
<li><strong>Sign in as you</strong> and read it from Instagram. That’s what login-based trackers do.</li>
<li><strong>Use the copy Instagram gives you.</strong> Every account can download its own data, including followers and following, from Accounts Center. You sign in to Instagram, on Instagram, to request it. No third party is involved.</li>
</ol>
<p>A no-login tracker uses the second way. You request the export, download the ZIP, and open it in the app. The app reads the lists and shows you the results. To see who unfollowed you, it compares a new export with an older one.</p>

<h2 id="fake-no-login">When “no login” isn’t really no login</h2>
<p>Some apps say “no password needed” and then show an Instagram sign-in page inside the app. That page may look official, but you’re typing your login into a screen the app controls, and the app gets a session that lets it act as you. That’s a login, whatever the listing says.</p>
<p>Check for these before you trust the claim:</p>
<ul>
<li><strong>Does it show any Instagram sign-in screen?</strong> A real no-login app never does. It sends you to the Instagram app or website to request your export, and that’s it.</li>
<li><strong>Does it ask for your username?</strong> It doesn’t need it. Your export already says which account it’s from.</li>
<li><strong>Does it promise real-time alerts</strong> the moment someone unfollows? That’s only possible by checking your account constantly, which needs a login.</li>
<li><strong>Does it upload your file?</strong> Read the privacy policy. Some web tools process your file in the browser, some upload it. Look for an explicit statement.</li>
</ul>
{CTA}
<h2 id="unfollowa">How Unfollowa does it</h2>
<figure>
<picture><source type="image/avif" srcset="/unfollowa/assets/store/02-safe-360.avif 360w, /unfollowa/assets/store/02-safe-720.avif 720w" sizes="230px"><img src="/unfollowa/assets/store/02-safe-360.webp" srcset="/unfollowa/assets/store/02-safe-360.webp 360w, /unfollowa/assets/store/02-safe-720.webp 720w" sizes="230px" width="360" height="782" alt="Unfollowa: safe for your account. No password required, no bots or automation, data stays on your iPhone." class="flat" loading="lazy" decoding="async"></picture>
<figcaption><strong>Safe for your account</strong>Unfollowa only reads the data file Instagram gives you.</figcaption>
</figure>
<ul>
<li><strong>No Instagram login, ever.</strong> There’s no sign-in screen and no username field.</li>
<li><strong>Read on your iPhone.</strong> The ZIP is opened on your phone and only the follower lists are kept. There’s no Unfollowa server.</li>
<li><strong>Your own iCloud.</strong> Imports sync through your private iCloud if you want them on other devices. You can turn that off.</li>
<li><strong>No automation.</strong> Unfollowa doesn’t follow, unfollow or like anything. To act on a profile, it opens it in Instagram for you.</li>
</ul>
<p>What leaves the app: profile pictures are loaded from Instagram so the lists are easy to scan, and two services, RevenueCat (purchases) and PostHog (anonymous usage), receive no follower lists. All of this is in the <a href="/unfollowa/privacy/">privacy policy</a>.</p>

<h2 id="tradeoff">The trade-off</h2>
<p>A no-login tracker can’t be real-time. Results are as fresh as your latest export, so you download a new one whenever you want to check. In practice that’s a couple of minutes once a week, and Unfollowa reminds you. In return your account is never touched, which is the point.</p>
""",
        "faq": [
            ("Can you track Instagram unfollowers without logging in?", "Yes. Download your followers data from Instagram, then download it again later. An app like Unfollowa compares the two exports on your phone, without ever asking for your login."),
            ("Do no-login unfollower apps really not need a password?", "The genuine ones don’t. If an app shows an Instagram sign-in screen inside itself, it’s asking for your login, even if the listing says otherwise."),
            ("Why do I still sign in to Instagram to get my data?", "You sign in to Instagram itself to request your own export. That’s Instagram checking it’s you. No third party sees it."),
        ],
        "related": ["are-unfollow-apps-safe", "how-to-see-who-unfollowed-you-on-instagram", "instagram-unfollower-apps-compared"],
    },
    {
        "slug": "download-instagram-followers-data",
        "title": "How to Download Your Instagram Followers and Following Data",
        "h1": "How to download your Instagram followers and following data",
        "description": "Step by step: export your Instagram followers and following list from Accounts Center, which options to choose, how long it takes and where the file goes on iPhone.",
        "dek": "Instagram lets you download a full list of your followers and the accounts you follow. Here’s exactly what to tap, and which options matter.",
        "answer": "In Instagram, go to your profile → menu → Accounts Center → Your information and permissions → Export your information → Create export → Export to device. Pick only <strong>Followers and following</strong>, set the date range to <strong>All time</strong> and the format to <strong>JSON</strong>, then start the export. Instagram emails you a download link when the ZIP is ready.",
        "minutes": 5,
        "card": "Exactly what to tap in Accounts Center, and which options matter.",
        "body": """
<h2 id="steps">Step by step in the Instagram app</h2>
""" + EXPORT_STEPS + """
<p class="note">Instagram renames these menus from time to time. If a label looks different, look for the same idea: Accounts Center, your information, export or download.</p>
<p>On a computer, you can start the same export from Accounts Center in a browser, at <a href="https://accountscenter.instagram.com/info_and_permissions/dyi/">accountscenter.instagram.com</a>.</p>

<h2 id="options">Which options to pick, and why</h2>
<div class="table-wrap"><table>
<thead><tr><th>Option</th><th>Choose</th><th>Why</th></tr></thead>
<tbody>
<tr><td>Information</td><td>Followers and following</td><td>That’s where both lists are. Leaving out photos and messages keeps the file tiny and quick to prepare.</td></tr>
<tr><td>Date range</td><td>All time</td><td>A shorter range can leave out people who followed you long ago.</td></tr>
<tr><td>Format</td><td>JSON</td><td>JSON is meant for apps and tools to read. HTML is for reading in a browser.</td></tr>
<tr><td>Destination</td><td>Export to device</td><td>You get a download link by email. The other option sends data to another service.</td></tr>
</tbody></table></div>

<h2 id="how-long">How long it takes</h2>
<p>Instagram prepares the file in the background and emails you when it’s ready. A followers-and-following-only export is often ready within minutes, sometimes a few hours; large accounts and busy periods can take longer. You can close Instagram in the meantime. The status shows under Export your information while it’s in progress.</p>
<p>Unfollowa can remind you when the file is likely ready, so you don’t have to keep checking your email.</p>

<h2 id="download">Downloading the ZIP on iPhone</h2>
<ol>
<li>Open the email from Instagram and tap the download link. It takes you to Accounts Center, where you may need to confirm your password.</li>
<li>Tap <strong>Download</strong>. Safari saves the ZIP to the <strong>Files</strong> app, usually in <strong>Downloads</strong>.</li>
<li>Download it soon: the link expires after a few days, and you’d need to request a new export.</li>
</ol>
<p>You don’t need to unzip it. Unfollowa reads the ZIP as it is: tap Import and choose it, or open it in Files, tap Share, and choose Unfollowa.</p>
{CTA}
<h2 id="inside">What’s inside</h2>
<p>The lists are in a folder called <code>connections/followers_and_following</code>: <code>followers_1.json</code> for your followers (with more numbered files for large accounts) and <code>following.json</code> for the accounts you follow, plus a few other lists. <a href="/unfollowa/blog/instagram-followers-json-files-explained/">Every file explained</a>.</p>

<h2 id="problems">If something goes wrong</h2>
<p>Email not arriving, HTML instead of JSON, a missing Following file, a link that’s expired: see <a href="/unfollowa/blog/instagram-data-download-not-working/">Instagram data download not working</a>.</p>
""",
        "faq": [
            ("Can I download just my followers list from Instagram?", "Yes. When you create an export, choose only Followers and following. It contains both lists and nothing else, so it’s small and quick to prepare."),
            ("Should I pick JSON or HTML?", "JSON, if you want an app to read it. HTML is for reading in a browser and isn’t meant for tools."),
            ("Is downloading my Instagram data safe?", "Yes. It’s an official Instagram feature, and you sign in on Instagram’s own pages. The file contains personal data, so only open it in apps you trust."),
            ("How often can I download my data?", "Whenever you want a fresh snapshot. To track unfollowers, once a week or so is plenty."),
        ],
        "related": ["instagram-data-download-not-working", "instagram-followers-json-files-explained", "how-to-see-who-unfollowed-you-on-instagram"],
    },
    {
        "slug": "are-unfollow-apps-safe",
        "title": "Are Instagram Unfollow Apps Safe? What to Check First",
        "h1": "Are Instagram unfollow apps safe?",
        "description": "Unfollower apps that ask for your Instagram login put your account at risk. How to tell a safe one from a risky one, with a short checklist.",
        "dek": "Some are, many aren’t. The difference comes down to one question: does the app need to sign in to your Instagram account?",
        "answer": "Apps that ask you to log in to Instagram are the risky kind: you’re giving a third party access to your account, and automated access goes against Instagram’s Terms of Use, which can lead to security checks or blocks. Apps that only read the data file Instagram lets you download, like <a href=\"/unfollowa/\">Unfollowa</a>, never touch your account.",
        "minutes": 6,
        "card": "The risks, and a checklist for picking a safe one.",
        "body": """
<h2 id="two-kinds">Two kinds of unfollow apps</h2>
<p><strong>Login-based apps</strong> ask you to sign in to Instagram inside the app. With that access they read your followers directly, often again and again in the background, and send them to their own servers to work out changes.</p>
<p><strong>Export-based apps</strong> never sign in. You download your data from Instagram yourself and give the app the file. The app reads it and compares it with earlier files.</p>
<p>Almost every risk below applies to the first kind only.</p>

<h2 id="risks">The risks of login-based apps</h2>
<h3>Someone else has your login</h3>
<p>Whoever runs the app gets a way into your account. Even an honest developer can be hacked, sold, or shut down with your data still on their servers. And some apps in this category have been outright scams.</p>
<h3>It’s against Instagram’s rules</h3>
<p>Instagram’s Terms of Use say you can’t access or collect information in an automated way without its permission. Third-party trackers that sign in as you do exactly that, and Instagram works to block them.</p>
<h3>Your account can get flagged</h3>
<p>Instagram watches for unusual logins and automated activity. A tracker checking your account from a server in another country can trigger “suspicious login” checks, temporary action blocks, or a request to verify your identity.</p>
<h3>They break, sometimes after you’ve paid</h3>
<p>When Instagram changes how its app works, login-based trackers stop working until they’re fixed, if they’re fixed. Subscriptions keep renewing in the meantime.</p>
{CTA}
<h2 id="checklist">A checklist before you install one</h2>
<ul>
<li><strong>Does it ask for your Instagram password, or show an Instagram sign-in screen inside the app?</strong> If yes, that’s the risky kind.</li>
<li><strong>Does it promise instant, real-time unfollow alerts?</strong> That needs constant access to your account.</li>
<li><strong>Does it follow, unfollow or like for you?</strong> Automated actions are what Instagram limits most strictly.</li>
<li><strong>Where is your data processed?</strong> On your phone is better than on someone’s server. Look for a clear privacy policy that says which.</li>
<li><strong>Is it clear what’s free and what’s paid?</strong> You should see your results, or at least a preview, before a paywall.</li>
<li><strong>Does it say it isn’t affiliated with Instagram?</strong> Apps that look official when they aren’t are a red flag.</li>
</ul>

<h2 id="unfollowa">Where Unfollowa stands</h2>
<p>Unfollowa is export-based. It never asks for your login and never signs in to Instagram. It reads the ZIP Instagram gives you on your iPhone, there’s no Unfollowa server, it doesn’t automate anything, and it shows a free preview before asking you to pay. The trade-off is that it’s not real-time: you import a new export when you want to check. The full details are in the <a href="/unfollowa/privacy/">privacy policy</a>.</p>

<h2 id="already">If you’ve already used a login-based app</h2>
<p>Change your Instagram password, log out of sessions you don’t recognise and remove the app’s access. Step by step: <a href="/unfollowa/blog/gave-instagram-password-to-an-app/">I gave my Instagram password to an app: what now?</a></p>
""",
        "faq": [
            ("Can unfollow apps get you banned on Instagram?", "Apps that log in to your account and automate actions can lead to security checks, temporary blocks or account restrictions, because automated access breaks Instagram’s Terms of Use. Apps that only read your downloaded data don’t interact with your account at all."),
            ("Are unfollower apps legit?", "Some are, many aren’t. The safest kind never asks for your Instagram login and works from the data export Instagram provides."),
            ("Is it safe to upload my Instagram data to an app?", "Your export contains personal information about you and your followers. Prefer apps that read it on your device and say clearly that it isn’t uploaded."),
        ],
        "related": ["gave-instagram-password-to-an-app", "instagram-unfollower-tracker-without-login", "instagram-unfollower-apps-compared"],
    },
    {
        "slug": "does-instagram-notify-when-you-unfollow",
        "title": "Does Instagram Notify Someone When You Unfollow Them?",
        "h1": "Does Instagram notify someone when you unfollow them?",
        "description": "No, Instagram doesn’t send a notification when you unfollow someone or remove a follower. How people can still notice, and what you can see in return.",
        "dek": "The short answer is no. The longer answer is that people can still notice, if they’re looking.",
        "answer": "No. Instagram doesn’t notify anyone when you unfollow them, and it doesn’t notify you when someone unfollows you. It also doesn’t notify someone when you remove them as a follower. People can still notice by checking your Followers or Following list, or by spotting a <strong>Follow</strong> button where there wasn’t one.",
        "minutes": 3,
        "card": "No notification, but here’s how people still notice.",
        "body": """
<h2 id="what-notifies">What Instagram does and doesn’t notify</h2>
<div class="table-wrap"><table>
<thead><tr><th>Action</th><th>Does the other person get a notification?</th></tr></thead>
<tbody>
<tr><td>You follow someone</td><td>Yes</td></tr>
<tr><td>You unfollow someone</td><td>No</td></tr>
<tr><td>You remove someone as a follower</td><td>No</td></tr>
<tr><td>Someone unfollows you</td><td>No, you aren’t told</td></tr>
<tr><td>You block someone</td><td>No, but they may notice your profile is unavailable</td></tr>
</tbody></table></div>
<p>Instagram changes features often, but unfollows have been silent for as long as Instagram has existed.</p>

<h2 id="how-noticed">How people notice anyway</h2>
<ul>
<li><strong>Their follower count drops by one.</strong> Easy to miss, unless they watch it closely.</li>
<li><strong>They look at your profile.</strong> Where it used to be mutual, they may now see that you don’t follow them.</li>
<li><strong>They check their Followers list</strong> and search for your name.</li>
<li><strong>They use a tracker.</strong> Comparing exports over time shows everyone who left, including you.</li>
<li><strong>Private accounts:</strong> if you unfollow a private account, you lose access to their posts and need to request to follow again, which they’ll see.</li>
</ul>

<h2 id="alternatives">Quieter alternatives to unfollowing</h2>
<ul>
<li><strong>Mute</strong> their posts, stories or both. They stay in your Following list and aren’t told.</li>
<li><strong>Restrict</strong> someone to limit their interactions with you without unfollowing or blocking.</li>
<li><strong>Close Friends</strong>: share some stories only with a smaller group.</li>
</ul>
{CTA}
<h2 id="your-side">Want to know who unfollowed you?</h2>
<p>Since Instagram won’t tell you, the safe way is to compare two downloads of your followers data. Unfollowa does that on your iPhone, without your password: <a href="/unfollowa/blog/how-to-see-who-unfollowed-you-on-instagram/">how to see who unfollowed you on Instagram</a>.</p>
""",
        "faq": [
            ("If I unfollow someone, will they know?", "They won’t get a notification. They might notice if they check your profile, their follower list, or use a tracker."),
            ("If I remove a follower, are they notified?", "No. Instagram doesn’t tell them, though they may notice they no longer follow you."),
            ("Can I see who unfollowed me on Instagram?", "Not in Instagram. You need to compare your followers at two points in time, for example with two data exports."),
        ],
        "related": ["how-to-see-who-unfollowed-you-on-instagram", "why-did-my-instagram-followers-drop", "who-doesnt-follow-you-back-on-instagram"],
    },
    {
        "slug": "why-did-my-instagram-followers-drop",
        "title": "Why Did My Instagram Followers Drop? 6 Common Reasons",
        "h1": "Why did my Instagram followers drop?",
        "description": "A sudden drop in Instagram followers isn’t always people unfollowing you. Six common reasons, how to tell them apart, and how to find out who actually left.",
        "dek": "Before you take it personally: a lot of follower drops have nothing to do with anyone choosing to leave.",
        "answer": "Follower counts drop when Instagram removes spam or fake accounts, when followers deactivate or delete their accounts, when follow-for-follow accounts unfollow after a while, and of course when real people unfollow. To find out which, compare two downloads of your followers list and open the profiles that disappeared.",
        "minutes": 5,
        "card": "Six reasons that aren’t personal, and how to check.",
        "body": """
<h2 id="reasons">Six common reasons</h2>
<h3>1. Instagram removed fake and spam accounts</h3>
<p>Instagram regularly removes accounts it finds to be fake, automated or spam. If some of them followed you, your count drops overnight, sometimes by more than you’d expect. Nobody chose to leave.</p>
<h3>2. Followers deactivated their accounts</h3>
<p>When someone temporarily deactivates their account, they disappear from follower lists and counts until they come back. If they return, they reappear.</p>
<h3>3. Followers deleted their accounts</h3>
<p>Deleted accounts are gone for good, along with their follows.</p>
<h3>4. Follow-for-follow and bot accounts unfollowed</h3>
<p>Some accounts follow lots of people to get attention, then unfollow a few days later. If your count rose and fell again, this is a likely cause.</p>
<h3>5. People unfollowed you</h3>
<p>It happens to everyone: people’s interests change, they clean up their feed, or they followed for one post. A steady trickle of unfollows is normal.</p>
<h3>6. You removed or blocked followers</h3>
<p>Removing a follower or blocking an account lowers your count too, even if you did it a while ago and forgot.</p>

<h2 id="tell-apart">How to tell them apart</h2>
<p>Instagram only shows the number. To know <em>who</em> left, you need your followers list from before the drop and from after it, then compare.</p>
<ol>
<li>Download your followers data from Instagram (<a href="/unfollowa/blog/download-instagram-followers-data/">here’s how</a>). If you don’t have an older copy, this one becomes your baseline for next time.</li>
<li>After the next drop, download it again and compare.</li>
<li>For each account that disappeared, open the profile in Instagram. If it’s unavailable, the account was probably deactivated, deleted or removed. If it’s there and doesn’t follow you, they unfollowed.</li>
</ol>
<p class="note">A username change can also look like a disappearance: the old name leaves your list and a “new” follower appears with the new name.</p>
{CTA}
<h2 id="unfollowa">Doing it with Unfollowa</h2>
<p>Unfollowa keeps every export you import and compares each new one with the last, so after a drop you can see exactly who left and open their profile from the list. It works from Instagram’s own export, on your iPhone, without your password.</p>

<h2 id="what-not-to-do">What not to do</h2>
<ul>
<li><strong>Don’t buy followers to “fix” it.</strong> Bought followers are exactly the kind of accounts Instagram removes.</li>
<li><strong>Don’t hand your login to a tracker</strong> to find out what happened. <a href="/unfollowa/blog/are-unfollow-apps-safe/">Here’s why</a>.</li>
</ul>
""",
        "faq": [
            ("Why did I lose a lot of followers overnight?", "A big overnight drop is most often Instagram removing fake or spam accounts. Comparing your followers list before and after shows which accounts went."),
            ("Do deactivated accounts count as followers?", "While an account is deactivated, it isn’t shown in follower lists or counts. It reappears if the person reactivates."),
            ("How can I see who unfollowed me after a drop?", "Compare a download of your followers data from before the drop with one from after. Accounts in the first but not the second left; open their profiles to see why."),
        ],
        "related": ["how-to-see-who-unfollowed-you-on-instagram", "does-instagram-notify-when-you-unfollow", "download-instagram-followers-data"],
    },
    {
        "slug": "instagram-data-download-not-working",
        "title": "Instagram Data Download Not Working? Fixes That Help",
        "h1": "Instagram data download not working? How to fix it",
        "description": "Instagram export email not arriving, wrong format, missing following list or an expired link: common data-download problems and how to fix each one.",
        "dek": "Most export problems come from one of a few causes. Here they are, with the fix for each.",
        "answer": "Check your spam folder and the email address on your account, and look at the export’s status in Accounts Center → Export your information. If the file is the wrong format or misses the following list, create a new export with <strong>Followers and following</strong>, <strong>All time</strong> and <strong>JSON</strong>. If the link expired, request a new export.",
        "minutes": 5,
        "card": "Email not arriving, wrong format, missing lists, expired link.",
        "body": """
<h2 id="no-email">The email never arrived</h2>
<ul>
<li><strong>Give it time.</strong> A followers-only export is often ready within minutes, but can take hours, and longer for big accounts.</li>
<li><strong>Check the status.</strong> In Instagram go to Accounts Center → Your information and permissions → Export your information. A request in progress shows there, and so does a finished one, with a download button.</li>
<li><strong>Check spam and other inboxes.</strong> The email goes to the address on your Instagram or Accounts Center profile, which may not be the one you use most.</li>
<li><strong>Check you exported the right profile.</strong> If several accounts are linked in Accounts Center, make sure you picked the one you meant.</li>
</ul>

<h2 id="html">I got HTML instead of JSON</h2>
<p>The format is chosen when you create the export, and HTML is sometimes the default. Apps can’t read the HTML version reliably. Create a new export and set <strong>Format</strong> to <strong>JSON</strong>.</p>

<h2 id="missing-following">The export is missing the Following list</h2>
<figure>
<picture><source type="image/avif" srcset="/unfollowa/assets/screens/03-export-wait-360.avif 360w, /unfollowa/assets/screens/03-export-wait-720.avif 720w" sizes="230px"><img src="/unfollowa/assets/screens/03-export-wait-360.webp" srcset="/unfollowa/assets/screens/03-export-wait-360.webp 360w, /unfollowa/assets/screens/03-export-wait-720.webp 720w" sizes="230px" width="360" height="782" alt="Unfollowa’s guide, step 2: waiting for Instagram, with the time you requested the export and a reminder." loading="lazy" decoding="async"></picture>
<figcaption><strong>Waiting for Instagram</strong>Unfollowa keeps track of when you asked, and can remind you to check.</figcaption>
</figure>
<p>If the export was made with a different category selected, or only part of your information, it may not include <code>following.json</code>. You need both lists to see who doesn’t follow you back. Create a new export and select <strong>Followers and following</strong>. Unfollowa tells you when a file is missing the Following list.</p>

<h2 id="date-range">Some followers seem to be missing</h2>
<p>Check the date range. A range like “last year” only includes follows from that period. Choose <strong>All time</strong>.</p>

<h2 id="expired">The download link expired</h2>
<p>Download links only work for a few days. If it’s expired, create a new export. Since you only need Followers and following, it’s usually quick.</p>
{CTA}
<h2 id="iphone">I can’t find the ZIP on my iPhone</h2>
<ul>
<li>Safari saves downloads to the <strong>Files</strong> app, usually in <strong>Downloads</strong> (on iCloud Drive or On My iPhone, depending on your settings). Tap the downloads arrow in Safari to see where it went.</li>
<li><strong>Don’t unzip it.</strong> Unfollowa reads the ZIP directly. If you already unzipped it, choose the original ZIP.</li>
<li>If the link opened inside your email app, open it in Safari instead and download again.</li>
</ul>

<h2 id="password">Instagram asks for my password to download</h2>
<p>That’s normal: it’s Instagram checking that it’s really you before handing over your data, on Instagram’s own page. It’s also the only place you should ever type your Instagram password. A tracker app never needs it.</p>
""",
        "faq": [
            ("How long does an Instagram data download take?", "Often minutes for a followers-and-following-only export, sometimes hours, and longer for large accounts. Instagram emails you when it’s ready."),
            ("Why is my Instagram export in HTML?", "HTML was selected as the format when the export was created. Request a new export and choose JSON."),
            ("Can I cancel an Instagram export and start again?", "You don’t need to cancel. Create a new export with the right options; you can ignore the old one."),
        ],
        "related": ["download-instagram-followers-data", "instagram-followers-json-files-explained", "who-doesnt-follow-you-back-on-instagram"],
    },
    {
        "slug": "instagram-followers-json-files-explained",
        "title": "Instagram followers_1.json and following.json Explained",
        "h1": "Instagram’s followers_1.json and following.json, explained",
        "description": "What’s inside the followers and following files in your Instagram data export, why there are several followers files, and which files people misread.",
        "dek": "Your Instagram export is a folder of small text files. Here’s what each one means, and the one almost everyone misreads.",
        "answer": "In your Instagram export, <code>connections/followers_and_following/followers_1.json</code> lists the accounts that follow you (large accounts get <code>followers_2.json</code> and so on), and <code>following.json</code> lists the accounts you follow. Each entry has a username, a profile link and the date of the follow. <code>recently_unfollowed_profiles.json</code> is accounts <em>you</em> unfollowed, not people who unfollowed you.",
        "minutes": 5,
        "card": "What each file means, and the one everyone misreads.",
        "body": """
<h2 id="where">Where the files are</h2>
<p>Unzip your export (or let an app read the ZIP) and open <code>connections/followers_and_following</code>. Everything about who follows whom is in there, as JSON: plain text that apps can read easily.</p>

<h2 id="files">The files, one by one</h2>
<div class="table-wrap"><table>
<thead><tr><th>File</th><th>What it lists</th></tr></thead>
<tbody>
<tr><td><code>followers_1.json</code></td><td>Accounts that follow you. Large accounts get more files: <code>followers_2.json</code>, <code>followers_3.json</code>…</td></tr>
<tr><td><code>following.json</code></td><td>Accounts you follow.</td></tr>
<tr><td><code>recently_unfollowed_profiles.json</code></td><td>Accounts <strong>you</strong> unfollowed recently. Not people who unfollowed you.</td></tr>
<tr><td><code>pending_follow_requests.json</code></td><td>Follow requests you sent to private accounts that haven’t been accepted.</td></tr>
<tr><td><code>recent_follow_requests.json</code></td><td>Follow requests you sent recently.</td></tr>
<tr><td><code>close_friends.json</code></td><td>Your Close Friends list.</td></tr>
<tr><td><code>blocked_profiles.json</code>, <code>hide_story_from.json</code></td><td>Accounts you’ve blocked, and accounts you hide your stories from.</td></tr>
</tbody></table></div>
<p>Not every export has every file: a file only appears if there’s something to put in it, and Instagram adds or renames files from time to time.</p>

<h2 id="misread">The file everyone misreads</h2>
<p><code>recently_unfollowed_profiles.json</code> sounds like the answer to “who unfollowed me?”. It isn’t. It’s a list of accounts <strong>you</strong> stopped following. Instagram’s export has no list of people who unfollowed you. The only way to find them is to compare your followers files from two different exports. See <a href="/unfollowa/blog/how-to-see-who-unfollowed-you-on-instagram/">how to see who unfollowed you</a>.</p>

<h2 id="format">What an entry looks like</h2>
<p>Each follower is a small block like this:</p>
<pre><code>{
  "title": "",
  "media_list_data": [],
  "string_list_data": [
    {
      "href": "https://www.instagram.com/example.user",
      "value": "example.user",
      "timestamp": 1733700000
    }
  ]
}</code></pre>
<ul>
<li><code>value</code> is the username and <code>href</code> the profile link.</li>
<li><code>timestamp</code> is when the follow happened, as a Unix timestamp (seconds since 1 January 1970).</li>
<li><code>following.json</code> wraps its entries in <code>relationships_following</code>, and in some recent exports the username sits in <code>title</code> instead of <code>value</code>.</li>
</ul>
<p>Because the layout shifts between exports, anything that reads these files should handle both shapes. Unfollowa does.</p>
{CTA}
<h2 id="compare">Comparing the files yourself</h2>
<p>With a handful of followers you can compare by eye: anyone in <code>following.json</code> who isn’t in a followers file doesn’t follow you back. With hundreds, use a tool. Unfollowa reads the whole ZIP on your iPhone, merges the numbered followers files and keeps each import so the next one can be compared with it.</p>

<h2 id="privacy">A note on privacy</h2>
<p>These files contain your followers’ usernames as well as yours. Be careful where you upload them: prefer tools that process the file on your device and say so plainly.</p>
""",
        "faq": [
            ("Why do I have followers_1.json and followers_2.json?", "Instagram splits large follower lists across several numbered files. Together they make up your full list."),
            ("Does recently_unfollowed_profiles.json show who unfollowed me?", "No. It lists accounts you unfollowed. To see who unfollowed you, compare the followers files from two exports taken at different times."),
            ("What does the timestamp mean?", "It’s when the follow happened, as a Unix timestamp: seconds since 1 January 1970, UTC."),
        ],
        "related": ["download-instagram-followers-data", "how-to-see-who-unfollowed-you-on-instagram", "who-doesnt-follow-you-back-on-instagram"],
    },
    {
        "slug": "gave-instagram-password-to-an-app",
        "title": "Gave Your Instagram Password to an App? What to Do Now",
        "h1": "I gave my Instagram password to an app. What now?",
        "description": "Used an unfollower tracker that asked for your Instagram login? Secure your account in a few minutes: password, active sessions, app access and two-factor.",
        "dek": "If you signed in to Instagram inside a tracker app, it’s worth five minutes to lock things down. Here’s the order to do it in.",
        "answer": "Change your Instagram password, then check where you’re logged in and log out of anything you don’t recognise. Remove the app under Apps and websites, turn on two-factor authentication, and cancel the app’s subscription in your iPhone’s Settings. Then delete the app.",
        "minutes": 4,
        "card": "Five minutes to lock your account down again.",
        "body": """
<h2 id="steps">Five steps, in this order</h2>
<h3>1. Change your Instagram password</h3>
<p>In Instagram: profile → menu → <span class="path">Accounts Center</span> → <span class="path">Password and security</span> → <span class="path">Change password</span>. Use a password you don’t use anywhere else. If you used the same password on other sites, change it there too.</p>
<h3>2. Log out of sessions you don’t recognise</h3>
<p>In <span class="path">Password and security</span>, open <span class="path">Where you’re logged in</span>. Look for devices or places that aren’t yours, including servers in other countries, and log them out.</p>
<h3>3. Remove the app’s access</h3>
<p>In Instagram’s settings, look for <span class="path">Website permissions</span> → <span class="path">Apps and websites</span> and remove anything you don’t use. Trackers that took your password directly may not appear here, which is why steps 1 and 2 come first.</p>
<h3>4. Turn on two-factor authentication</h3>
<p>Also under <span class="path">Password and security</span>. With two-factor on, a password alone isn’t enough to get in.</p>
<h3>5. Cancel the subscription and delete the app</h3>
<p>Deleting an app doesn’t cancel its subscription. On iPhone go to Settings → your name → <span class="path">Subscriptions</span>, cancel it, then delete the app.</p>
<p class="note">Menu names in Instagram change from time to time. If you can’t find one, search Instagram’s settings for “password”, “logged in” or “apps”.</p>

<h2 id="signs">Signs something went wrong</h2>
<ul>
<li>Posts, follows, likes or messages you didn’t make.</li>
<li>Emails from Instagram about a new login or a changed email address.</li>
<li>Your account being locked or asking you to verify your identity.</li>
</ul>
<p>If you’ve lost access, use Instagram’s official account recovery from the login screen (“Forgot password?” or “Need more help?”). Be wary of anyone offering to “recover” your account for money.</p>
{CTA}
<h2 id="next-time">Next time: track unfollowers without a login</h2>
<p>You don’t need to give anyone your password to see who unfollowed you. Instagram lets you download your own followers list; an export-based app compares downloads over time. <a href="/unfollowa/">Unfollowa</a> does this on your iPhone and never asks for your Instagram login. More in <a href="/unfollowa/blog/instagram-unfollower-tracker-without-login/">unfollower tracker without login</a>.</p>
""",
        "faq": [
            ("Is my Instagram account at risk if I used an unfollower app?", "If you typed your login into it, the app had access to your account. Changing your password and logging out of unknown sessions removes that access."),
            ("Does deleting the app remove its access?", "No. Deleting the app doesn’t log it out of your account or cancel its subscription. Change your password, log out unknown sessions and cancel the subscription."),
        ],
        "related": ["are-unfollow-apps-safe", "instagram-unfollower-tracker-without-login", "how-to-see-who-unfollowed-you-on-instagram"],
    },
    {
        "slug": "instagram-unfollower-apps-compared",
        "title": "Instagram Unfollower Apps Compared: Login vs Data Export",
        "h1": "Instagram unfollower apps compared: login vs data export",
        "description": "The four kinds of Instagram unfollower trackers, compared honestly: how they get your data, the risks, what they cost you, and which kind to choose.",
        "dek": "There are hundreds of unfollower apps, but only four ways they actually work. Pick the way first, then the app.",
        "answer": "Login-based apps and browser extensions work from your logged-in Instagram account, which risks your account and breaks Instagram’s Terms of Use. Export-based tools read the data file Instagram gives you, on your phone or in your browser, and never touch your account. For most people an export-based app is the right choice; it just isn’t real-time.",
        "minutes": 6,
        "card": "Four kinds of tracker, and which to choose.",
        "body": """
<h2 id="kinds">The four kinds</h2>
<div class="table-wrap"><table>
<thead><tr><th></th><th>Login-based apps</th><th>Browser extensions</th><th>Web tools for your export</th><th>Apps for your export</th></tr></thead>
<tbody>
<tr><td><strong>How they get your lists</strong></td><td>Sign in as you</td><td>Run inside your logged-in Instagram tab</td><td>You upload or open your export file</td><td>You open your export file in the app</td></tr>
<tr><td><strong>Your password</strong></td><td>Given to the app</td><td>Not typed in, but the extension acts in your session</td><td>Not needed</td><td>Not needed</td></tr>
<tr><td><strong>Risk to your account</strong></td><td>Highest</td><td>Real: automated requests from your account</td><td>None to the account</td><td>None to the account</td></tr>
<tr><td><strong>Where data is processed</strong></td><td>Usually their servers</td><td>Your browser, plus whatever the extension sends</td><td>Your browser or their server: read the policy</td><td>On your phone, or their server: read the policy</td></tr>
<tr><td><strong>Real-time</strong></td><td>Sometimes</td><td>When you run it</td><td>No</td><td>No</td></tr>
<tr><td><strong>History over time</strong></td><td>Often</td><td>Rarely</td><td>Usually not: you keep the files</td><td>Depends on the app</td></tr>
</tbody></table></div>

<h2 id="login">Login-based apps</h2>
<p>The oldest kind, and still the most common in app stores. They can be convenient, but you’re trusting a third party with your account, and automated access is against Instagram’s Terms of Use. Instagram has repeatedly cut off this kind of access, so they also tend to break. <a href="/unfollowa/blog/are-unfollow-apps-safe/">The risks in detail</a>.</p>

<h2 id="extensions">Browser extensions</h2>
<p>Extensions don’t ask for your password, but they work by making requests from your logged-in Instagram session, at a speed no person would. To Instagram that looks like automation, and the extension can see everything your session can.</p>

<h2 id="web-export">Web tools for your export</h2>
<p>You download your data from Instagram and open it on a website. Good ones process the file in your browser and say so. They’re fine for a one-off check, but most don’t keep history, so finding who unfollowed you means keeping and re-uploading old files yourself.</p>

<h2 id="app-export">Apps for your export</h2>
<p>Same idea, on your phone. The better ones read the file on the device, keep each import, and compare them for you over time. This is the kind <a href="/unfollowa/">Unfollowa</a> is.</p>
{CTA}
<h2 id="unfollowa">Unfollowa, honestly</h2>
<p><strong>Good at:</strong> no Instagram login ever; reads the export on your iPhone with no Unfollowa server; keeps every import with searchable history; compares imports to show who unfollowed you; syncs through your own iCloud; reminds you when your file is ready and when to check again; free preview before you pay.</p>
<p><strong>Not for you if:</strong> you want instant alerts the moment someone unfollows (no export-based tool can do that); you don’t have an iPhone; or you want an app that unfollows people for you (Unfollowa deliberately doesn’t automate anything).</p>
<p><strong>Cost:</strong> free preview; Unfollowa Pro is $29.99 a year for full lists, unfollowers on every import and history; or $5.99 once to unlock a single list.</p>

<h2 id="choose">How to choose</h2>
<ul>
<li>Want to <strong>keep your account safe</strong>? Rule out anything that needs your login or runs in your Instagram session.</li>
<li>Want a <strong>one-off check</strong> of who doesn’t follow you back? A trustworthy export-based web tool or app works.</li>
<li>Want to <strong>know who unfollowed you over time</strong>? Choose an export-based app that keeps your imports and compares them.</li>
</ul>
""",
        "faq": [
            ("What is the safest Instagram unfollower app?", "The safest kind never asks for your Instagram login and doesn’t run in your logged-in session. Export-based apps that read the file on your device are the lowest-risk option."),
            ("Is there a free unfollower app?", "Many have free tiers. Unfollowa’s free version shows a preview of who doesn’t follow you back; full lists need Pro or a one-time unlock. You can also compare exports by hand for free."),
            ("Can any app show unfollowers in real time without a login?", "No. Real-time alerts need constant access to your account. Export-based apps are as fresh as your latest export."),
        ],
        "related": ["are-unfollow-apps-safe", "instagram-unfollower-tracker-without-login", "who-doesnt-follow-you-back-on-instagram"],
    },
]
