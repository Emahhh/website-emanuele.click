# Unfollowa minisite: SEO notes

Not published: GitHub Pages (Jekyll) skips folders starting with `_`.

## Rebuild

```bash
python3 unfollowa/_build/build.py
```

The script writes every page in `/unfollowa/` and replaces the `/unfollowa/` entries in the root `sitemap.xml`. Edit the content in `build.py` (landing, support, privacy) and `articles.py` (guides). Don't hand-edit the generated HTML: the next build overwrites it.

**Before launch:** set `APP_STORE_ID` at the top of `build.py`, then rebuild. The ID also turns on Safari's Smart App Banner. `ANALYTICS_SNIPPET` is empty, like the other app minisites. The home page uses PostHog; paste a snippet there to track these pages too.

Don't mention paid versions or prices on the site; the App Store page covers that. The landing art comes from `images.mjs`.

## How the topics were chosen (December 2026)

Research: web searches on the main queries, plus a review of who ranks for them. Exact search volumes weren't available, so topics were picked by how consistently the query shows up across results and autosuggest-style phrasings, how weak the current answers are, and how closely the query matches what Unfollowa does.

What ranks today:
- Big tech blogs (Digital Trends, Laptop Mag, Android Authority, MakeUseOf) explain that Instagram has no unfollower list, then mostly recommend login-based apps such as FollowMeter.
- Affiliate listicles ("best apps to see who unfollowed you") recommend login apps with few caveats.
- A newer wave of small export-based tools: App Store apps, `*.pages.dev` sites and GitHub projects. Their pages are thin, often one long page with no clear steps, no honest limits and vague privacy claims.

The gap: nobody explains the safe method (the official export) clearly, step by step, from someone who built a tool for it, while also being honest about its limits. These limits are that results aren't real-time, the first export is only a baseline, and deactivated or renamed accounts can look like unfollows. Every guide leads with a short answer, uses accurate Instagram menu paths (with a note that labels change), and links to the landing page and two or three related guides.

| Guide | Target queries | Why it's worth it |
|---|---|---|
| how-to-see-who-unfollowed-you-on-instagram | how to see who unfollowed you on instagram, who unfollowed me on instagram | The head term and the main intent. Pillar page that the other guides link into. |
| who-doesnt-follow-you-back-on-instagram | who doesn't follow me back on instagram, not following back | High-intent, and the app answers it directly. |
| instagram-unfollower-tracker-without-login | unfollower tracker without login, no login unfollowers app | Matches the main differentiator. It also teaches people to spot fake "no login" claims. |
| download-instagram-followers-data | download instagram followers list, export instagram followers, instagram data download json | A required step for every export-based tool. People outside the app's audience search for it too. |
| are-unfollow-apps-safe | are unfollow apps safe, can unfollow apps get you banned | A trust and fear query. It ends with a checklist that only export-based apps pass. |
| does-instagram-notify-when-you-unfollow | does instagram notify when you unfollow | A very common question, easy to answer well. Top-of-funnel. |
| why-did-my-instagram-followers-drop | why did my followers drop, lost followers overnight | An emotional query where the honest answer ("often not unfollows") builds trust. It leads naturally to comparing exports. |
| instagram-data-download-not-working | instagram data download not working, export email not arriving, html instead of json | A support-style long tail. It also lowers drop-off between requesting and importing the export. |
| instagram-followers-json-files-explained | followers_1.json, following.json, recently_unfollowed_profiles.json | A technical long tail with almost no good answers. It corrects a common misreading of `recently_unfollowed_profiles.json`. |
| gave-instagram-password-to-an-app | gave my instagram password to an app, remove third party access instagram | Catches people who were burned by login apps, the exact audience for "no login". |
| instagram-unfollower-apps-compared | best instagram unfollower app, unfollower apps compared | A commercial comparison done by category, not by naming rivals, so every claim is defensible. It lists Unfollowa's own downsides. |

Skipped on purpose:
- "Who viewed my Instagram profile" and "Instagram stalker" queries. They're huge, but no legitimate app can do this, and the app can't serve them.
- "Free unlimited unfollower app". It doesn't match the pricing.
- Head-to-head pages naming specific competitors. Their claims can't be verified, and the brief asked for comparisons only where truthful.

## Ideas for later
- Localised guides (Italian, Spanish, Portuguese) once the English pages have rankings.
- A short page for the in-app guide video, if it's published somewhere hostable.
- Refresh menu paths in the export guides whenever Instagram changes Accounts Center (check twice a year).
