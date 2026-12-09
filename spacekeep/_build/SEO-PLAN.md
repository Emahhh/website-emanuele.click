# SpaceKeep SEO plan

Lives in `_build/`, so GitHub Pages doesn't publish it. Research done 9 December 2026: SERP checks, competitor App Store listings and blogs (Cleanup by Codeway, CleanMy®Phone/MacPaw, Slidebox, Swipewipe, Clever Cleaner), and Apple Support (105061, 108429, iPhone User Guide). No keyword-volume tool was used, so intent and priority below are judgement calls, not measured volumes. Check them in Search Console once pages are indexed.

## Positioning gap

- **The SERPs belong to publishers** (Tom's Guide, MacRumors, AppleInsider) and **cleaner vendors** (MacPaw, CleverFiles). Publisher articles are generic checklists. Vendor articles send readers to the app straight after step 1.
- **Competitor apps are mostly subscriptions**, often weekly (Cleanup, Swipewipe, Slidebox). CleanMy®Phone and Clever Cleaner also offer lifetime options. App Store reviews complain about subscriptions and cancelling.
- **Nobody explains what's kept when video is compressed.** Nobody covers HDR/Dolby Vision, date, location or albums surviving compression. This is SpaceKeep's clearest difference, so the compression post leads with it.
- **Near-duplicates vs Duplicates album.** Publisher articles stop at Apple's Duplicates album, which only catches exact copies. "Similar photos / best shot" is underserved.
- **Honesty is a differentiator.** Many cleaners imply they clear "junk" or System Data, which iOS doesn't allow. The System Data post says plainly what no app can do.

## Pages and target queries

| Page | Primary query | Secondary | Intent |
|---|---|---|---|
| `/spacekeep/` | iphone storage cleaner app | free up iphone storage without losing photos, iphone cleaner no subscription | Commercial |
| `blog/iphone-storage-full/` (pillar) | iphone storage full | storage almost full iphone, what to delete | Informational, high urgency |
| `blog/free-up-space-without-deleting-photos/` | free up space on iphone without deleting photos | optimize iphone storage | Informational → commercial |
| `blog/compress-videos-on-iphone/` | compress videos on iphone | reduce video size iphone, without losing quality | Informational → commercial (best fit) |
| `blog/delete-duplicate-photos-iphone/` | delete duplicate photos iphone | duplicates album not showing, merge duplicates | Informational |
| `blog/delete-similar-photos-iphone/` | delete similar photos iphone | delete burst photos, keep best photo | Informational → commercial |
| `blog/iphone-system-data/` | iphone system data | what is other storage iphone, reduce system data | Informational |
| `blog/icloud-storage-vs-iphone-storage/` | icloud storage full vs iphone storage | does icloud free up iphone storage | Informational |
| `blog/delete-screenshots-iphone/` | delete all screenshots iphone | delete screen recordings | Informational, quick task |
| `blog/clean-up-photo-library-fast/` | how to clean up iphone photos | swipe photo cleaner | Informational → commercial |
| `blog/best-iphone-cleaner-app-without-subscription/` | best iphone cleaner app no subscription | cleaner app one time purchase | Commercial investigation |

**Internal linking.** The pillar (`iphone-storage-full`) links to every sub-topic. Each post links to 3 related posts and to the landing page. The landing page links to all guides.

## On-page conventions (kept by build.py)

- Title ≤ 62 chars and meta description ≤ 160 chars. The build fails otherwise.
- Every post has a "Short answer" box for featured-snippet and AI-overview style extraction, then native iOS steps, then SpaceKeep as an option, then an FAQ (FAQPage JSON-LD).
- Every post has an Article, FAQPage and BreadcrumbList JSON-LD block. The landing page has MobileApplication, WebPage and FAQPage. There are no ratings or review counts until real ones exist.
- No invented numbers. The only sizes are the screenshots' sample values, labelled as examples. Competitor pricing is described as a model with a date, not as prices.

## Before launch

1. Set `APP_STORE_ID` in `build.py` and rebuild. This adds the badge, the Smart App Banner and `downloadUrl`.
2. Publish a SpaceKeep privacy policy page. The app needs a hosted URL (see `Docs/ReleaseReadiness.md` in the app repo). Then link it in the footer.
3. Add the site to Search Console as a URL-prefix property, or check the existing one covers `/spacekeep/`. Submit the sitemap.
4. Re-check the competitor table in the cleaner-apps post every few months.

## Suggested next posts

1. **Deleted photos but storage didn't go down** (Recently Deleted, iCloud sync lag). High intent, quick win.
2. **How to delete large videos on iPhone / find the biggest videos.** Commercial fit for Shrink.
3. **HEIC vs JPEG on iPhone: what to choose and how to convert.** Supports "large photos to HEIC".
4. **How to free up space on iPhone for an iOS update.** Seasonal spike every September.
5. **What happens to Live Photos' storage**, and how to turn them off.
6. **How to back up iPhone photos before cleaning up** (Mac, PC, external drive). Builds trust.
7. **Does deleting photos from iPhone delete them from iCloud?** Very common question; could be split out from the iCloud post.
8. **Best iPhone video compressor apps compared.** Do it only after testing each one honestly.
9. Localised versions (IT, DE, ES) of the top three posts, once the English ones rank.
