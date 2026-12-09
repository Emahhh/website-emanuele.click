"""Guides for /spacekeep/blog/. One dict per post; build.py turns them into pages.

Rules for anything written here:
- Native iOS methods first, SpaceKeep as one option.
- Every claim about SpaceKeep must match the app's README (features, free tier of 3
  compressions, one-time Pro with Family Sharing, on-device analysis, review before delete).
- No invented numbers. Sizes per minute come from Apple's own Settings screen and are
  described as estimates. Competitor pricing is described as a model, not a price.

Body HTML may use {L:slug} to link another guide and {APP} for the landing page.
"""

PUBLISHED = "2026-12-09"

ARTICLES = [
# ---------------------------------------------------------------------------
{
"slug": "iphone-storage-full",
"title": "iPhone storage full? What to do, in the right order",
"seo_title": "iPhone Storage Full? 9 Fixes in the Right Order (2026)",
"description": "“iPhone Storage Full” fixes in the order that frees the most space for the least loss: see what’s big, empty Recently Deleted, shrink videos, clear duplicates.",
"dek": "The “Storage Almost Full” alert has a fix that takes ten minutes and one that takes a weekend. Start with the first.",
"minutes": 6,
"query": "iphone storage full",
"figure": "01-hero",
"figure_alt": "SpaceKeep's Space screen showing how much of the iPhone's storage is used, with photos, videos and other data in a bar. Free up space. Keep every memory.",
"figure_caption": "<strong>See what’s actually big</strong>SpaceKeep’s Space tab breaks your photo library down by type, next to your iPhone’s free space.",
"answer": "Open <strong>Settings › General › iPhone Storage</strong> to see what’s using space. For most people it’s <strong>Photos</strong>, and inside Photos it’s <strong>videos</strong>. Empty <strong>Recently Deleted</strong> first (deleted items keep using space for up to 30 days), then shrink or remove large videos, duplicates and old screenshots. Offload apps you don’t use, and only then look at System Data.",
"body": """
<h2>1. Find out what’s actually using the space</h2>
<p>Don’t guess. Go to <strong>Settings › General › iPhone Storage</strong> and wait for the bar at the top to finish loading. It splits your storage into Apps, Photos, Media, Messages, iOS and System Data, and lists apps from largest to smallest.</p>
<p>Below the bar, iOS shows <strong>recommendations</strong>, such as offloading unused apps or reviewing large videos. They’re worth reading: they’re based on your phone, not a generic checklist.</p>
<p class="note">On most phones with a few years of history, Photos is the biggest item by far. If that’s you, steps 2–5 matter most. If an app or System Data is the problem, skip to steps 6–8.</p>

<h2>2. Empty Recently Deleted</h2>
<p>This is the one most people miss. When you delete a photo or video, it moves to <strong>Recently Deleted</strong> and stays there for up to 30 days, still taking up space. If you just deleted a lot and your storage didn’t move, this is why.</p>
<ol>
<li>Open <strong>Photos</strong>, go to <strong>Collections</strong> and scroll down to <strong>Utilities</strong>.</li>
<li>Tap <strong>Recently Deleted</strong> and unlock it with Face ID or your passcode.</li>
<li>Tap <strong>Select</strong>, then <strong>Delete All</strong>. This can’t be undone, so look before you tap.</li>
</ol>

<h2>3. Deal with your biggest videos</h2>
<p>Videos are usually where the gigabytes are. A few minutes of 4K video can weigh more than hundreds of photos. You have two choices:</p>
<ul>
<li><strong>Delete the ones you don’t need.</strong> In Photos, <strong>Collections › Media Types › Videos</strong> lists them. iPhone Storage › Photos may also offer <em>Review Personal Videos</em>, which sorts them by size.</li>
<li><strong>Keep them, but smaller.</strong> Re-encoding a video with HEVC at a sensible quality can shrink it a lot without a visible difference on a phone. We cover how in <a href="{L:compress-videos-on-iphone}">how to compress videos on iPhone</a>.</li>
</ul>

<h2>4. Remove duplicates and near-duplicates</h2>
<p>Photos has a built-in <strong>Duplicates</strong> album (Collections › Utilities) that finds exact copies and lets you merge them. It won’t catch the five almost-identical shots you took of the same sunset, though. See <a href="{L:delete-duplicate-photos-iphone}">deleting duplicates</a> and <a href="{L:delete-similar-photos-iphone}">deleting similar photos while keeping the best one</a>.</p>

<h2>5. Clear out screenshots and screen recordings</h2>
<p>Screenshots are small one by one, but people tend to have thousands. Screen recordings can be surprisingly large. Both have their own album under <strong>Collections › Media Types</strong>. Here’s <a href="{L:delete-screenshots-iphone}">the fastest way to delete them in bulk</a>.</p>

<h2>6. Offload apps you don’t use</h2>
<p>Offloading removes an app but keeps its documents and data, so you can reinstall it later and pick up where you left off. In iPhone Storage, tap an app and choose <strong>Offload App</strong>, or turn on <strong>Offload Unused Apps</strong> from the recommendations so iOS does it automatically when space runs low.</p>

<h2>7. Trim Messages</h2>
<p>Years of photos and videos in chats add up. In iPhone Storage, tap <strong>Messages</strong> to review large attachments. In <strong>Settings › Apps › Messages</strong>, <strong>Keep Messages</strong> can be changed from <em>Forever</em> to 1 year or 30 days. That deletes older messages, so only do it if you’re sure.</p>

<h2>8. Look at System Data last</h2>
<p>System Data is caches, logs and other files iOS manages itself. It can grow large, but it’s the hardest category to shrink on purpose. <a href="{L:iphone-system-data}">What System Data is, and what actually helps</a>.</p>

<h2>9. Stop it filling up again</h2>
<ul>
<li>In <strong>Settings › Camera › Formats</strong>, choose <strong>High Efficiency</strong>, so new photos and videos are saved as HEIF/HEVC instead of the larger JPEG/H.264.</li>
<li>In <strong>Settings › Camera › Record Video</strong>, pick a resolution you actually need. The screen shows roughly how much a minute of video takes at each setting. 1080p is plenty for everyday clips; save 4K for the moments that matter.</li>
<li>If you use iCloud Photos, <strong>Optimize iPhone Storage</strong> keeps full-size originals in iCloud and smaller copies on the phone. More in <a href="{L:free-up-space-without-deleting-photos}">freeing up space without deleting photos</a>.</li>
</ul>

<h2>Doing steps 3–5 in one place</h2>
<p>Steps 3 to 5 are where the space is, and doing them in the Photos app means a lot of scrolling. That’s why I made <a href="{APP}">SpaceKeep</a>. Its Space tab shows what your library weighs and splits the work into <strong>Shrink</strong> (videos, large photos, similar photos, screenshots and screen recordings, keeping everything) and <strong>Remove</strong> (duplicates, similar photos, screenshots and screen recordings). Everything is analysed on your iPhone, and nothing is deleted until you confirm.</p>
""",
"faq": [
("Why is my iPhone storage still full after deleting photos?", "Deleted photos and videos go to Recently Deleted and keep using space for up to 30 days. Empty it in Photos › Collections › Utilities › Recently Deleted to free the space now."),
("What takes up the most space on an iPhone?", "For most people it’s Photos, and within Photos it’s video. Check Settings › General › iPhone Storage to see the split on your own phone."),
("Does offloading an app delete my data?", "No. Offloading removes the app itself but keeps its documents and data. Reinstalling it from the App Store restores it as it was."),
("Will buying more iCloud storage fix “iPhone Storage Full”?", "Not by itself. iCloud storage and iPhone storage are separate. More iCloud space helps only if you also turn on iCloud Photos with Optimize iPhone Storage."),
("Is it safe to use a cleaner app?", "Look for one that shows you everything before it deletes, works on your device rather than uploading your photos, and is clear about its price. Anything deleted from Photos still goes to Recently Deleted first."),
],
"related": ["free-up-space-without-deleting-photos", "compress-videos-on-iphone", "iphone-system-data"],
},
# ---------------------------------------------------------------------------
{
"slug": "free-up-space-without-deleting-photos",
"title": "How to free up space on iPhone without deleting photos",
"seo_title": "Free Up iPhone Space Without Deleting Photos (5 Ways)",
"description": "Five ways to free up iPhone storage and keep every photo and video: Optimize iPhone Storage, compressing videos, HEIC, Messages cleanup and offloading apps.",
"dek": "You don’t have to choose between a working phone and your memories. Here’s what frees space while keeping every photo.",
"minutes": 5,
"query": "free up space on iphone without deleting photos",
"figure": "03-shrink",
"figure_alt": "A video in SpaceKeep with a before and after size meter, 1.9 GB before and 620 MB after, with HDR and date and place kept. Same videos. Smaller files.",
"figure_caption": "<strong>Same video, smaller file</strong>Shrinking re-encodes a video and keeps its date, place, favourite flag and albums. Sizes shown are an example.",
"answer": "Three things free real space without losing a single memory: <strong>Optimize iPhone Storage</strong> (if you use iCloud Photos), <strong>compressing large videos</strong> into smaller copies, and saving new photos and videos in <strong>High Efficiency</strong> format. After that, clear Messages attachments and offload apps you don’t use.",
"body": """
<h2>1. Turn on Optimize iPhone Storage (if you use iCloud Photos)</h2>
<p>With iCloud Photos on, your full-resolution originals live in iCloud and your iPhone can keep smaller, device-sized versions. When you open a photo, the full version downloads.</p>
<ol>
<li>Open <strong>Settings</strong> and tap your name, then <strong>iCloud › Photos</strong>.</li>
<li>Make sure <strong>Sync this iPhone</strong> is on.</li>
<li>Choose <strong>Optimize iPhone Storage</strong>. On iOS 27 it sits under <strong>iPhone Storage</strong> on the same screen.</li>
</ol>
<p class="note">Two catches. Your library has to fit in your iCloud plan (5 GB is free; more needs iCloud+). And with iCloud Photos on, deleting a photo on your iPhone deletes it everywhere. <a href="{L:icloud-storage-vs-iphone-storage}">iCloud storage vs iPhone storage, explained</a>.</p>

<h2>2. Compress your largest videos</h2>
<p>If you don’t use iCloud Photos, or your iCloud is full too, this is the biggest lever. A video re-encoded with HEVC at a sensible quality is often far smaller and looks the same on a phone screen. The catch is that the Photos app has no compress button, and many methods lose the date, location or album the video was in. <a href="{L:compress-videos-on-iphone}">How to compress videos on iPhone and keep the details</a>.</p>

<h2>3. Convert large photos to HEIC, and shoot in High Efficiency</h2>
<p>HEIF/HEIC photos are usually noticeably smaller than JPEGs of the same scene. In <strong>Settings › Camera › Formats</strong>, choose <strong>High Efficiency</strong> so new photos and videos use it. Existing JPEGs (imported photos, older shots, images saved from apps) stay as they are unless you convert them.</p>

<h2>4. Clean up Messages</h2>
<p>Videos and photos you’ve sent and received in chats are stored separately from your Photos library. In <strong>Settings › General › iPhone Storage › Messages</strong>, open <em>Review Large Attachments</em> to remove the biggest ones. If the photos matter, save them to Photos first.</p>

<h2>5. Offload apps instead of deleting them</h2>
<p>In iPhone Storage, tap any app and choose <strong>Offload App</strong>. The app goes, its data stays. Games and video apps with downloaded content are usually the biggest wins.</p>

<h2>Don’t forget: deleting doesn’t free space right away</h2>
<p>If you did delete things along the way, they sit in <strong>Recently Deleted</strong> for up to 30 days. Empty it (Photos › Collections › Utilities) to get the space back now.</p>

<h2>Doing it with SpaceKeep</h2>
<p>In <a href="{APP}">SpaceKeep</a>, the <strong>Shrink</strong> side of the Space tab is built for exactly this: it keeps everything. It compresses videos with HEVC at <em>High</em>, <em>Balanced</em> or <em>Compact</em> quality, keeps HDR and Dolby Vision, passes every audio track through, and saves each copy with its original date, location, favourite flag and albums. Large photos can be converted to HEIC. Each copy is checked before it’s saved, and you decide when the originals go. The free version includes 3 compressions; SpaceKeep Pro, a one-time purchase, makes them unlimited.</p>
""",
"faq": [
("Does Optimize iPhone Storage lower the quality of my photos?", "No. The full-resolution originals stay in iCloud. Your iPhone keeps smaller versions and downloads the original when you open or edit a photo."),
("Can I compress photos on iPhone without losing quality?", "Converting JPEG photos to HEIC usually saves space with no visible difference. Any re-encoding is technically lossy, so keep the originals until you’ve checked the copies."),
("Will compressing a video change its date in Photos?", "It depends on the tool. Many apps save the compressed copy as a new video with today’s date. SpaceKeep copies over the original date, location, favourite flag and albums."),
("What uses space besides photos?", "Apps and their data, Messages attachments, downloaded music, podcasts and videos, and System Data. Settings › General › iPhone Storage shows the split."),
],
"related": ["compress-videos-on-iphone", "icloud-storage-vs-iphone-storage", "iphone-storage-full"],
},
# ---------------------------------------------------------------------------
{
"slug": "compress-videos-on-iphone",
"title": "How to compress videos on iPhone (and keep the date and location)",
"seo_title": "How to Compress Videos on iPhone Without Losing Quality",
"description": "Compress videos on iPhone to free up storage: what HEVC does, which quality to pick, how to keep HDR, date, location and albums, and the free built-in options.",
"dek": "Your videos are probably the biggest thing on your phone. They can be a lot smaller without looking any different.",
"minutes": 6,
"query": "compress videos on iphone",
"figure": "03-shrink",
"figure_alt": "A 4K HDR video in SpaceKeep, 1.9 GB before and 620 MB after compression, with HDR and date and place kept. Same videos. Smaller files.",
"figure_caption": "<strong>Same video, smaller file</strong>HDR, date and place carry over to the compressed copy. Sizes shown are an example; results depend on the video.",
"answer": "iPhone has no built-in “compress” button for existing videos. For <strong>new</strong> videos, choose <strong>High Efficiency</strong> and a lower resolution in Settings › Camera. For <strong>existing</strong> videos, re-encode them with <strong>HEVC</strong> at a balanced quality in an app that keeps the original’s date, location and albums, check the copy, then delete the original.",
"body": """
<h2>Why videos get so big</h2>
<p>File size depends mostly on resolution, frame rate and codec. 4K at 60 fps records far more data per second than 1080p at 30 fps, and the older H.264 codec (“Most Compatible”) needs more data than HEVC (“High Efficiency”) for the same quality. Apple’s <strong>Settings › Camera › Record Video</strong> screen shows an estimate of how much one minute takes at each setting, and the gap between the smallest and largest is big.</p>
<p>Much of that data isn’t visible on a phone screen. That’s why re-encoding a video at a sensible bitrate can make it much smaller and still look the same.</p>

<h2>Make new videos smaller (free, built in)</h2>
<ol>
<li><strong>Settings › Camera › Formats</strong>: choose <strong>High Efficiency</strong>. New videos are saved as HEVC.</li>
<li><strong>Settings › Camera › Record Video</strong>: choose 1080p at 30 fps for everyday clips. You can still switch to 4K in the Camera app for the shots that matter.</li>
<li>If you don’t edit HDR footage, you can turn off <strong>HDR Video</strong> on the same screen. HDR looks great on recent iPhones, though, so many people keep it.</li>
</ol>

<h2>Make existing videos smaller: the free options</h2>
<ul>
<li><strong>Trim.</strong> In Photos, tap <strong>Edit</strong> on a video and drag the ends. When you save, you can choose <em>Save Video as New Clip</em>; delete the original afterwards to get the space back.</li>
<li><strong>Export from iMovie.</strong> Put the video in an iMovie project and export at a lower resolution. It works, but the new file is a new video: it usually lands at the date of export, without the original location, favourite flag or albums.</li>
<li><strong>Send it to yourself.</strong> Messaging apps compress video heavily. The quality loss is often obvious, and the details are lost too.</li>
</ul>

<h2>What to look for in a compression app</h2>
<p>If you’re going to shrink dozens of videos, these are the questions that matter:</p>
<ul>
<li><strong>Does it use HEVC?</strong> It’s the most efficient codec iPhones play natively.</li>
<li><strong>Does it keep HDR and Dolby Vision?</strong> Some converters flatten HDR to standard range, and the colours look washed out.</li>
<li><strong>Does it keep all the audio?</strong> Some videos have more than one audio track.</li>
<li><strong>Does the copy keep the date, location, favourite flag and albums?</strong> Otherwise your “memories” end up in the wrong place in your library.</li>
<li><strong>Does it run on your phone?</strong> Uploading gigabytes of personal video to a server is slow and a privacy question.</li>
<li><strong>Who deletes the original, and when?</strong> You should be able to check the copy first.</li>
</ul>

<h2>Compressing videos with SpaceKeep</h2>
<p>This is what <a href="{APP}">SpaceKeep</a> was built around. In the <strong>Space</strong> tab, open <strong>Videos</strong> under <strong>Shrink</strong>, or select videos in the Library grid, and choose a quality:</p>
<ul>
<li><strong>High</strong>: the smallest difference from the original.</li>
<li><strong>Balanced</strong>: a good default for most clips.</li>
<li><strong>Compact</strong>: the most space back, for videos you want to keep but don’t need at full quality.</li>
</ul>
<p>Videos are re-encoded with HEVC on your iPhone. HDR and Dolby Vision are preserved and every audio track is passed through. Each copy is validated, then saved with its original date, location, favourite flag and albums. Then you decide when the originals go; deleted originals stay in Recently Deleted for 30 days.</p>
<p>The free version includes 3 compressions, enough to see the result on your own videos. SpaceKeep Pro is a one-time purchase that makes compression unlimited, and it works with Family Sharing.</p>

<h2>How much space will you get back?</h2>
<p>It depends on the video. Long clips recorded in 4K or in H.264 usually shrink the most; short clips already recorded as 1080p HEVC shrink the least. Try a few of your largest videos first and compare.</p>
""",
"faq": [
("Does compressing a video reduce quality?", "Technically yes, because HEVC is lossy. At a balanced setting, the difference is usually not visible on a phone screen. Keep the original until you’ve watched the copy."),
("What is the best format for iPhone videos?", "HEVC (High Efficiency in Settings › Camera › Formats). It’s smaller than H.264 for the same quality and plays natively on iPhone, iPad and Mac."),
("Can I compress a video in the Photos app?", "No. Photos can trim a video, but it can’t re-encode it at a lower bitrate. You need iMovie or a dedicated app."),
("Will a compressed video still be HDR?", "Only if the tool preserves it. SpaceKeep keeps HDR and Dolby Vision in the compressed copy."),
("Does compressing videos also free up iCloud space?", "If you use iCloud Photos and delete the original after saving the smaller copy, the smaller copy is what syncs, so your iCloud usage goes down too."),
],
"related": ["free-up-space-without-deleting-photos", "iphone-storage-full", "icloud-storage-vs-iphone-storage"],
},
# ---------------------------------------------------------------------------
{
"slug": "delete-duplicate-photos-iphone",
"title": "How to delete duplicate photos on iPhone",
"seo_title": "How to Delete Duplicate Photos on iPhone (Free, Built In)",
"description": "Find and merge duplicate photos on iPhone with the built-in Duplicates album, what Merge keeps, why it misses near-duplicates, and how to clear those too.",
"dek": "iPhone has a free duplicate finder built in. It’s good at exact copies and ignores everything else.",
"minutes": 4,
"query": "delete duplicate photos iphone",
"figure": "04-best-shot",
"figure_alt": "A set of near-identical landscape photos in SpaceKeep: the sharpest is marked Best shot and the other three are marked for removal. Your best shot, picked for you.",
"figure_caption": "<strong>Duplicates and near-duplicates</strong>SpaceKeep groups exact and near-identical photos and keeps the sharpest one.",
"answer": "Open <strong>Photos › Collections › Utilities › Duplicates</strong>. Tap <strong>Merge</strong> on a set, or <strong>Select › Select All › Merge</strong> for every set. Photos keeps one copy and moves the others to Recently Deleted. The album only catches <strong>exact or almost exact</strong> copies; for bursts and similar shots, see the second half of this guide.",
"body": """
<h2>Use the built-in Duplicates album</h2>
<ol>
<li>Open <strong>Photos</strong> and go to <strong>Collections</strong>.</li>
<li>Scroll to <strong>Utilities</strong> and tap <strong>Duplicates</strong>. If you don’t see it, Photos hasn’t found any duplicates, or it hasn’t finished analysing your library yet (it does this in the background, mostly while charging).</li>
<li>Check each set, then tap <strong>Merge</strong> next to it. To do them all at once: <strong>Select › Select All › Merge</strong>.</li>
</ol>
<p>Merging keeps one photo (Apple describes it as combining the highest quality and the relevant data of the set) and moves the other copies to <strong>Recently Deleted</strong>. They stay there for up to 30 days, so empty Recently Deleted to get the space back.</p>
<p class="note">If you use iCloud Photos, merging applies to all your devices.</p>

<h2>What the Duplicates album won’t find</h2>
<p>Duplicates are files that are the same picture: the same photo saved twice from WhatsApp, imported twice, or saved again from an app. What most people actually have is different: <strong>near-duplicates</strong>, the six photos you took of the same view, a burst, a group shot where one person blinked. Those are different photos, so Photos leaves them alone.</p>

<h2>Clearing near-duplicates by hand</h2>
<ul>
<li>Open a busy day in your library and scroll with the photos large enough to compare.</li>
<li>Tap <strong>Select</strong>, then drag your finger across the shots you want to remove.</li>
<li>For bursts, open the burst, tap <strong>Select</strong>, tick the frames to keep and choose <em>Keep Only Favourites</em>.</li>
</ul>
<p>It works, but it’s slow, and it’s hard to tell which of six similar shots is the sharpest on a small screen.</p>

<h2>Doing both with SpaceKeep</h2>
<p><a href="{APP}">SpaceKeep</a> handles duplicates and near-duplicates in one place. It uses Apple’s Vision framework on your iPhone to group similar photos, then picks the sharpest one automatically and keeps it at full quality. You see every set before anything is deleted, and you can tap any photo to keep it instead. More in <a href="{L:delete-similar-photos-iphone}">how to delete similar photos and keep the best one</a>.</p>
""",
"faq": [
("Where is the Duplicates album on iPhone?", "In Photos, under Collections › Utilities › Duplicates. It only appears when Photos has found duplicates."),
("Which photo does iPhone keep when merging duplicates?", "Photos keeps one copy and, according to Apple, combines the highest quality and relevant data from the set. The other copies go to Recently Deleted."),
("Why don’t I see the Duplicates album?", "Either there are no duplicates, or Photos is still analysing your library. Analysis runs in the background, mostly while the iPhone is charging and locked."),
("Does the Duplicates album find similar photos?", "No. It finds exact or almost exact copies. Near-identical shots of the same moment need a manual review or an app that groups similar photos."),
],
"related": ["delete-similar-photos-iphone", "clean-up-photo-library-fast", "iphone-storage-full"],
},
# ---------------------------------------------------------------------------
{
"slug": "delete-similar-photos-iphone",
"title": "How to delete similar photos on iPhone and keep the best one",
"seo_title": "Delete Similar Photos on iPhone and Keep the Best Shot",
"description": "Clear the near-identical shots and bursts the iPhone Duplicates album misses. How to compare them, keep the sharpest, and remove the rest safely.",
"dek": "Eight shots of the same sunset is normal. Keeping all eight isn’t necessary.",
"minutes": 4,
"query": "delete similar photos iphone",
"figure": "04-best-shot",
"figure_alt": "SpaceKeep's similar photos screen: a large landscape marked Best shot above three near-duplicates marked for removal. Your best shot, picked for you.",
"figure_caption": "<strong>Your best shot, picked for you</strong>The sharpest photo in each set is kept at full quality. You can change the pick.",
"answer": "iPhone’s Duplicates album doesn’t group <strong>similar</strong> photos. Review them by hand (Select, then drag across the shots to remove), use <strong>Keep Only Favourites</strong> for bursts, or use an app that groups near-identical shots and picks the sharpest one for you, then lets you confirm.",
"body": """
<h2>Similar photos vs duplicates</h2>
<p>A duplicate is the same photo twice. A <strong>similar</strong> photo is a different picture of the same moment: you moved a little, someone blinked, the light changed. Photos’ <a href="{L:delete-duplicate-photos-iphone}">Duplicates album</a> only handles the first kind. For most libraries, the second kind takes far more space.</p>

<h2>Bursts: keep only the frames you want</h2>
<ol>
<li>In Photos, open <strong>Collections › Media Types › Bursts</strong>.</li>
<li>Open a burst and tap <strong>Select</strong>.</li>
<li>Tick the frame or frames to keep, tap <strong>Done</strong>, then choose <strong>Keep Only Favourites</strong>.</li>
</ol>

<h2>Everything else: review by day</h2>
<ol>
<li>Pinch out in the Library so you see a few photos per row and can compare.</li>
<li>Open the first photo of a series and swipe through them full screen. Zoom in on faces and text: that’s where blur shows.</li>
<li>Back in the grid, tap <strong>Select</strong> and drag across the ones to remove, then tap the bin.</li>
<li>Empty <strong>Recently Deleted</strong> when you’re done to get the space back.</li>
</ol>
<p class="note">Tip: Favourite the keeper first (tap the heart). Then you can’t delete it by accident while you select the rest.</p>

<h2>How to choose the best shot</h2>
<ul>
<li><strong>Sharpness first.</strong> A slightly worse composition that’s in focus beats a perfect one that’s soft.</li>
<li><strong>Eyes open, faces visible.</strong> For people, this matters more than anything else.</li>
<li><strong>Keep variety you’d miss.</strong> A wide shot and a close-up of the same view are different photos.</li>
</ul>

<h2>Letting SpaceKeep pick</h2>
<p><a href="{APP}">SpaceKeep</a> finds similar photos with Apple’s Vision framework, on your iPhone. In each set, the sharpest shot is picked automatically and kept at full quality; the rest are marked to remove. You can tap any photo to keep it instead. You can also choose to shrink similar photos rather than remove them. Nothing is deleted until you confirm, and deleted photos stay in Recently Deleted for 30 days.</p>
""",
"faq": [
("Does iPhone have a similar photos finder?", "Not as such. The Duplicates album finds exact or almost exact copies. Similar shots need a manual review or a third-party app."),
("How do I delete a burst but keep one photo?", "Open the burst, tap Select, tick the photo to keep, tap Done and choose Keep Only Favourites."),
("How does an app decide which photo is best?", "SpaceKeep scores sharpness and keeps the sharpest photo in each set at full quality. You can always change the choice before anything is deleted."),
("Are my photos uploaded to compare them?", "Not with SpaceKeep. The analysis runs on your iPhone and your photos are never uploaded."),
],
"related": ["delete-duplicate-photos-iphone", "clean-up-photo-library-fast", "free-up-space-without-deleting-photos"],
},
# ---------------------------------------------------------------------------
{
"slug": "iphone-system-data",
"title": "What is System Data on iPhone, and how do you reduce it?",
"seo_title": "What Is System Data on iPhone? How to Reduce It (2026)",
"description": "What iPhone System Data (formerly “Other”) contains, why it grows, what actually reduces it, and why your photos are usually the better place to free space.",
"dek": "The grey bar nobody can tap. What’s in it, what helps, and what’s a waste of time.",
"minutes": 5,
"query": "iphone system data",
"answer": "System Data (called <strong>Other</strong> on older iOS) is caches, logs, Siri voices, fonts, dictionaries, the Spotlight index and similar files iOS manages itself. It grows and shrinks on its own. What helps: clearing Safari data, limiting Messages history, offloading or reinstalling apps with big caches, and updating iOS. The last resort is backing up and restoring. Usually, Photos and apps are a better place to free space.",
"body": """
<h2>What’s in System Data?</h2>
<p>In <strong>Settings › General › iPhone Storage</strong>, the bar shows a grey <strong>System Data</strong> section. Apple describes this kind of storage as non-removable assets like Siri voices, fonts and dictionaries, non-removable logs and caches, the Spotlight index, and system data such as the Keychain and CloudKit database. Streaming caches, temporary files and downloads in progress also tend to end up here.</p>
<p>It’s different from <strong>iOS</strong>, the operating system itself, which you can’t shrink at all.</p>

<h2>Why it grows</h2>
<ul>
<li>Streaming music and video apps cache content as you use them.</li>
<li>Messages, Mail and Safari keep caches and attachments.</li>
<li>iOS updates download and unpack temporary files.</li>
<li>Logs build up, especially if something keeps crashing.</li>
</ul>
<p>iOS is designed to clear caches when space runs low, so a large System Data number on a phone with plenty of free space isn’t a problem in itself.</p>

<h2>What actually helps</h2>
<ol>
<li><strong>Restart your iPhone.</strong> It lets iOS clean up temporary files. The bar can take a while to update.</li>
<li><strong>Clear Safari data:</strong> <strong>Settings › Apps › Safari › Clear History and Website Data</strong>. This signs you out of websites.</li>
<li><strong>Limit Messages history:</strong> <strong>Settings › Apps › Messages › Keep Messages</strong>. Shorter history means less cached data, but older messages are deleted.</li>
<li><strong>Offload and reinstall</strong> apps with large caches, such as streaming and social apps. In iPhone Storage, tap the app, then <strong>Offload App</strong>, then reinstall it.</li>
<li><strong>Update iOS.</strong> Storage bugs do happen, and updates fix them.</li>
<li><strong>Back up and restore.</strong> The slow but most thorough option. Make a full backup first, and only do this if System Data is unusually large and keeps growing.</li>
</ol>

<h2>What doesn’t help</h2>
<ul>
<li>“Cleaner” apps can’t touch System Data. iOS doesn’t let apps read or delete other apps’ files or system caches. Any app that claims to “clear junk” or “boost memory” on iPhone is overselling.</li>
<li>Changing the date and time to trick caches into expiring. Results are temporary at best.</li>
</ul>

<h2>A better use of your time</h2>
<p>You can’t control System Data directly, but you can control your photo library, which is usually much bigger. Start with <a href="{L:iphone-storage-full}">the full checklist for a full iPhone</a>, or go straight to <a href="{L:compress-videos-on-iphone}">compressing your largest videos</a>.</p>
<p>To be clear about what <a href="{APP}">SpaceKeep</a> does: it works on your photo library only (videos, photos, similar shots, screenshots and screen recordings). Like every App Store app, it can’t clear System Data, and it doesn’t pretend to.</p>
""",
"faq": [
("Is System Data the same as “Other” storage?", "Yes. Older versions of iOS called it Other. Newer versions call it System Data."),
("Can I delete System Data directly?", "No. iOS manages it. You can only reduce it indirectly, by clearing app caches, browsing data and old messages, or by restoring from a backup."),
("Can a cleaner app clear System Data?", "No. iOS doesn’t allow App Store apps to access system files or other apps’ caches."),
("How big should System Data be?", "It varies a lot between phones and changes over time. It only needs attention if it’s very large and keeps growing while your phone is short on space."),
],
"related": ["iphone-storage-full", "free-up-space-without-deleting-photos", "icloud-storage-vs-iphone-storage"],
},
# ---------------------------------------------------------------------------
{
"slug": "icloud-storage-vs-iphone-storage",
"title": "iCloud storage full vs iPhone storage full: what’s the difference?",
"seo_title": "iCloud Storage Full vs iPhone Storage Full: The Difference",
"description": "Why “iCloud Storage Full” and “iPhone Storage Full” are different problems, how iCloud Photos links them, and how to fix each one without losing photos.",
"dek": "Two different alerts, two different fixes. Buying more of one doesn’t solve the other.",
"minutes": 5,
"query": "icloud storage full vs iphone storage",
"answer": "<strong>iPhone storage</strong> is the space on your phone. <strong>iCloud storage</strong> is your online space at Apple (5 GB free, more with iCloud+), used for backups, iCloud Photos, iCloud Drive and more. They’re separate. iCloud Photos connects them: your whole library counts toward iCloud, and with <strong>Optimize iPhone Storage</strong> your phone can keep smaller copies.",
"body": """
<h2>Two kinds of storage</h2>
<div class="table-wrap"><table>
<thead><tr><th></th><th>iPhone storage</th><th>iCloud storage</th></tr></thead>
<tbody>
<tr><td>What it is</td><td>The space built into your phone (128 GB, 256 GB…)</td><td>Online space in your Apple Account</td></tr>
<tr><td>Can you add more?</td><td>No</td><td>Yes, with an iCloud+ plan</td></tr>
<tr><td>Where to check</td><td>Settings › General › iPhone Storage</td><td>Settings › [your name] › iCloud</td></tr>
<tr><td>When it’s full</td><td>You can’t take photos, update or install apps</td><td>Backups, iCloud Photos and iCloud Drive stop syncing</td></tr>
</tbody></table></div>

<h2>How iCloud Photos links them</h2>
<p>With iCloud Photos on, your entire library is stored in iCloud and counts toward your iCloud plan. With <strong>Optimize iPhone Storage</strong> on, your iPhone can replace full-size originals with smaller versions when space runs low, and download the original when you open a photo.</p>
<p>Two things follow from this:</p>
<ul>
<li><strong>Deleting a photo on your iPhone deletes it from iCloud and your other devices too</strong> (after Recently Deleted). Don’t delete photos from your phone to “free up iCloud” unless you want them gone.</li>
<li>Making your library smaller, for example by <a href="{L:compress-videos-on-iphone}">replacing big videos with compressed copies</a>, frees space in both places.</li>
</ul>

<h2>If your iPhone storage is full</h2>
<ol>
<li>If you use iCloud Photos and have room in iCloud, turn on <strong>Optimize iPhone Storage</strong> in Settings › [your name] › iCloud › Photos (on iOS 27, under <strong>iPhone Storage</strong> on that screen).</li>
<li>Empty <strong>Recently Deleted</strong> in Photos.</li>
<li>Work through <a href="{L:iphone-storage-full}">the full checklist</a>: videos, duplicates, screenshots, apps, Messages.</li>
</ol>

<h2>If your iCloud storage is full</h2>
<ol>
<li>Open <strong>Settings › [your name] › iCloud</strong> and look at what’s using space: Photos, Backups, Drive, Messages.</li>
<li><strong>Backups:</strong> delete old backups of devices you no longer use, and turn off backup for apps that don’t need it.</li>
<li><strong>Photos:</strong> remove what you don’t want (duplicates, similar shots, screenshots) and shrink large videos. Changes sync, so this frees iCloud space.</li>
<li><strong>Drive and Messages:</strong> remove large files and old attachments.</li>
<li>If your library simply needs more room, an iCloud+ plan is the honest answer.</li>
</ol>

<h2>Where SpaceKeep fits</h2>
<p><a href="{APP}">SpaceKeep</a> works on the Photos library on your iPhone. If you use iCloud Photos, the changes you confirm sync like any edit in Photos: removed items leave iCloud too (after Recently Deleted), and compressed copies replace large originals once you delete them. The analysis happens on your iPhone; your photos are never uploaded by SpaceKeep.</p>
""",
"faq": [
("Does buying iCloud storage free up space on my iPhone?", "Only indirectly. It gives iCloud Photos room to store your full library, so Optimize iPhone Storage can keep smaller copies on your phone."),
("If I delete photos from my iPhone, are they still in iCloud?", "Not with iCloud Photos on. Deletions sync, so they’re removed from iCloud and your other devices too, after 30 days in Recently Deleted."),
("How much free iCloud storage do I get?", "Every Apple Account includes 5 GB. iCloud+ plans add more."),
("Can I turn off iCloud Photos to free up iCloud?", "Turning off sync on one device doesn’t delete your iCloud library. To free iCloud space you need to remove or shrink items, or delete old backups."),
],
"related": ["free-up-space-without-deleting-photos", "iphone-storage-full", "compress-videos-on-iphone"],
},
# ---------------------------------------------------------------------------
{
"slug": "delete-screenshots-iphone",
"title": "How to delete all screenshots on iPhone, fast",
"seo_title": "How to Delete All Screenshots on iPhone at Once",
"description": "Delete hundreds of screenshots and screen recordings on iPhone in a minute: the Screenshots album, drag to select, keeping the ones you need, freeing the space.",
"dek": "Thousands of screenshots, most of them useless after a day. Here’s how to clear them in a minute without losing the few that matter.",
"minutes": 3,
"query": "delete screenshots iphone",
"figure": "05-review",
"figure_alt": "SpaceKeep's review summary: 3.2 GB ready to free, a strip of items to delete with one photo tapped back to Kept, and a Confirm button. Nothing goes until you say so.",
"figure_caption": "<strong>Check before it goes</strong>A review step lists what will be deleted. Tap anything to keep it.",
"answer": "Open <strong>Photos › Collections › Media Types › Screenshots</strong>, tap <strong>Select</strong>, then drag your finger across the rows to select many at once and tap the <strong>bin</strong>. Do the same in <strong>Screen Recordings</strong>, which are often bigger. Then empty <strong>Recently Deleted</strong> to free the space.",
"body": """
<h2>Delete screenshots in bulk</h2>
<ol>
<li>Open <strong>Photos</strong> and go to <strong>Collections</strong>.</li>
<li>Under <strong>Media Types</strong>, tap <strong>Screenshots</strong>.</li>
<li>Tap <strong>Select</strong>. Then tap the first screenshot and, without lifting your finger, drag sideways and then down: Photos selects whole rows as you go. Keep dragging to the edge of the screen and it scrolls for you.</li>
<li>Tap the <strong>bin</strong> and confirm.</li>
</ol>
<p class="note">Want to keep a few? Favourite them first (open each one and tap the heart). Then deselect any favourites before you delete, or delete in batches around them.</p>

<h2>Don’t forget screen recordings</h2>
<p>A single screen recording can be larger than hundreds of screenshots. They have their own album: <strong>Collections › Media Types › Screen Recordings</strong>. Same steps.</p>

<h2>Get the space back</h2>
<p>Deleted screenshots go to <strong>Recently Deleted</strong> and stay there for up to 30 days. To free the space now: <strong>Collections › Utilities › Recently Deleted</strong>, unlock, <strong>Select › Delete All</strong>.</p>

<h2>Screenshots you need to keep</h2>
<p>Tickets, receipts and boarding passes are often screenshots. Before a big delete, it’s worth searching Photos for words like “ticket”, “order” or “booking”: Photos recognises text in images, so those screenshots come up in search.</p>

<h2>Faster with SpaceKeep</h2>
<p>In <a href="{APP}">SpaceKeep</a>’s Space tab, screenshots and screen recordings appear under both <strong>Remove</strong> and <strong>Shrink</strong>, so you can delete them or keep them smaller. Multi-select in the Library works the same way, and nothing is deleted until you confirm on the review screen.</p>
""",
"faq": [
("Is there a way to delete all screenshots at once on iPhone?", "There’s no single button, but in the Screenshots album you can tap Select and drag across rows to select hundreds in seconds, then delete them together."),
("Why didn’t deleting screenshots free up space?", "They’re in Recently Deleted for up to 30 days. Empty it in Photos › Collections › Utilities › Recently Deleted."),
("Do screenshots take up a lot of space?", "Each one is small, but thousands add up. Screen recordings are much larger and are often the bigger win."),
("Can I stop screenshots from cluttering my library?", "After taking a screenshot, tap the thumbnail and choose Done › Delete Screenshot or Copy and Delete if you only needed it briefly."),
],
"related": ["clean-up-photo-library-fast", "iphone-storage-full", "delete-duplicate-photos-iphone"],
},
# ---------------------------------------------------------------------------
{
"slug": "clean-up-photo-library-fast",
"title": "How to clean up thousands of photos on iPhone without losing a weekend",
"seo_title": "How to Clean Up Thousands of iPhone Photos Fast",
"description": "A realistic plan for cleaning up a huge iPhone photo library: big wins first, then review day by day, swipe to keep or delete, and confirm before anything goes.",
"dek": "Scrolling through 30,000 photos isn’t a plan. Here’s one that works in short sessions.",
"minutes": 5,
"query": "how to clean up iphone photos",
"figure": "02-swipe",
"figure_alt": "SpaceKeep's dark review screen for June 2024: a photo card flies off to the right with a green Keep heart, above Delete, Compress and Keep buttons. Clean up in minutes, not hours.",
"figure_caption": "<strong>Swipe right to keep, left to delete</strong>Review one day at a time, with undo, and a check before anything is removed.",
"answer": "Don’t start at the top of your library. First take the <strong>big, easy wins</strong> (Recently Deleted, large videos, duplicates, screenshots). Then review <strong>one day or event at a time</strong> in short sessions, deciding quickly: keep, delete, or shrink. Confirm deletions in one batch at the end.",
"body": """
<h2>Step 1: Take the big wins first</h2>
<p>Most of the space is in a small number of files. Ten minutes on these often does more than hours of scrolling:</p>
<ol>
<li>Empty <strong>Recently Deleted</strong>.</li>
<li>Deal with your largest <strong>videos</strong>: delete or <a href="{L:compress-videos-on-iphone}">compress</a> them.</li>
<li>Merge <a href="{L:delete-duplicate-photos-iphone}">duplicates</a>.</li>
<li>Clear <a href="{L:delete-screenshots-iphone}">screenshots and screen recordings</a>.</li>
</ol>

<h2>Step 2: Review by day, not by scrolling</h2>
<p>A day is a natural unit. You remember it, the photos are related, and you can finish one in a minute. Photos groups your library by date, so pick a busy day, decide on every photo, move on.</p>

<h2>Step 3: Decide fast</h2>
<ul>
<li><strong>Keep</strong> anything you’d be sad to lose. When in doubt, keep.</li>
<li><strong>Delete</strong> blurry shots, accidental photos, near-duplicates and pictures of things that no longer matter (parking spots, whiteboards, prices).</li>
<li><strong>Shrink</strong> videos you want to keep but will never need at full size.</li>
</ul>
<p class="note">Speed matters more than perfection. A library you’ve cleaned 80% of is better than one you gave up on.</p>

<h2>Step 4: Make it a habit</h2>
<p>Ten minutes a week keeps a library manageable. “On This Day” is a nice prompt: you’re looking at those photos anyway.</p>

<h2>Swiping through it with SpaceKeep</h2>
<p><a href="{APP}">SpaceKeep</a>’s <strong>Moments</strong> tab is made for this. Review your photos day by day, by events, or “On This Day”. Swipe right to keep, left to delete, with undo; for items that can be compressed, a third button shrinks them instead. Nothing is deleted while you swipe: you see everything you marked on a review screen and confirm it once. Deleted items stay in Recently Deleted for 30 days.</p>
<p>The <strong>Library</strong> tab shows a grid by day with multi-select, for when you want to clear a whole day at once.</p>
""",
"faq": [
("What’s the fastest way to delete lots of photos on iPhone?", "In Photos, tap Select and drag across rows to select many at once. For deciding photo by photo, a swipe-based app is faster than tapping."),
("Should I clean up my photo library or buy more storage?", "Both are valid. Cleaning up removes clutter you’d never look at; more iCloud storage helps if you want to keep everything. Compressing large videos is a middle ground."),
("Is a swipe photo cleaner app safe?", "Look for one that shows a review before deleting, works on device, and leaves deleted items in Recently Deleted so you can recover them."),
("How do I avoid deleting something important?", "Favourite photos you know you want first, review deletions before confirming, and remember Recently Deleted keeps items for 30 days."),
],
"related": ["delete-similar-photos-iphone", "delete-screenshots-iphone", "best-iphone-cleaner-app-without-subscription"],
},
# ---------------------------------------------------------------------------
{
"slug": "best-iphone-cleaner-app-without-subscription",
"title": "Best iPhone cleaner apps without a subscription",
"seo_title": "Best iPhone Cleaner App Without a Subscription (2026)",
"description": "An honest look at iPhone cleaner apps and their pricing: which offer a one-time purchase, what free really includes, and what to check before installing one.",
"dek": "Most storage cleaners are subscriptions, often weekly. Here’s what to check, and the ones with a pay-once option.",
"minutes": 6,
"query": "best iphone cleaner app no subscription",
"figure": "06-private",
"figure_alt": "SpaceKeep's privacy and pricing summary: analysed on your iPhone, pay once and keep it forever with no subscription and no ads, and Family Sharing. Private by design. Pay once.",
"figure_caption": "<strong>Private by design. Pay once.</strong>SpaceKeep’s Pro upgrade is a one-time purchase with Family Sharing.",
"answer": "Before any app: the free tools in <strong>Settings › General › iPhone Storage</strong> and the Photos <strong>Duplicates</strong> album go a long way. If you want an app, check three things: whether it’s a <strong>subscription or a one-time purchase</strong>, whether your photos are <strong>analysed on device</strong>, and whether you <strong>review everything before it’s deleted</strong>.",
"body": """
<p class="note">Disclosure: I make SpaceKeep, one of the apps below. App pricing changes often and differs by country; the pricing models here are from the App Store listings as of December 2026. Check the listing’s <em>In-App Purchases</em> section before you download.</p>

<h2>First: what you can do for free, without any app</h2>
<ul>
<li><strong>Settings › General › iPhone Storage</strong> shows what’s big and offers recommendations like offloading unused apps.</li>
<li>The <strong>Duplicates</strong> album in Photos merges exact copies.</li>
<li><strong>Media Types</strong> in Photos gives you Screenshots, Screen Recordings and Videos albums for bulk deletes.</li>
<li><strong>Optimize iPhone Storage</strong> with iCloud Photos keeps originals in iCloud.</li>
</ul>
<p>What the built-in tools don’t do: group near-identical photos and pick the best one, review your library quickly photo by photo, or compress existing videos.</p>

<h2>What to check before installing a cleaner</h2>
<ol>
<li><strong>The price model.</strong> Many cleaners are weekly or yearly subscriptions, sometimes behind a free trial that renews automatically. A cleanup is something you do now and then; paying every week for it adds up.</li>
<li><strong>What “free” includes.</strong> Can you see results before paying? Can you delete anything at all on the free tier?</li>
<li><strong>Where your photos are processed.</strong> Look for “on device” in the description and check the App Privacy section of the listing.</li>
<li><strong>A review step.</strong> You should see exactly what will be deleted, and be able to un-pick anything.</li>
<li><strong>Honest claims.</strong> On iPhone, apps can’t clear System Data, other apps’ caches or “junk files”, and they can’t “boost” memory. An app that claims to is overselling.</li>
<li><strong>Video compression details.</strong> If it compresses videos, does the copy keep HDR, the date, location and albums?</li>
</ol>

<h2>The apps, by pricing model</h2>
<div class="table-wrap"><table>
<thead><tr><th>App</th><th>Pricing model (App Store, Dec 2026)</th><th>Good at</th></tr></thead>
<tbody>
<tr><td><strong>SpaceKeep</strong></td><td>Free download with 3 compressions. Pro is a <strong>one-time purchase</strong> with Family Sharing. No subscription, no ads.</td><td>Video compression that keeps HDR, date, location and albums; best-shot picking; swipe review; on device.</td></tr>
<tr><td><strong>CleanMy®Phone</strong> (MacPaw)</td><td>Subscription, with a lifetime option listed.</td><td>Polished all-round cleaner from the makers of CleanMyMac.</td></tr>
<tr><td><strong>Clever Cleaner</strong></td><td>Free with daily limits; paid plans include a lifetime option.</td><td>A generous free tier.</td></tr>
<tr><td><strong>Slidebox</strong></td><td>Subscription; a lifetime option has been offered.</td><td>Swipe-to-sort into albums as well as delete.</td></tr>
<tr><td><strong>Cleanup</strong> (Codeway)</td><td>Weekly and yearly subscriptions.</td><td>Broad all-in-one feature set.</td></tr>
<tr><td><strong>Swipewipe</strong></td><td>Weekly and yearly subscriptions.</td><td>Simple swipe-to-delete review.</td></tr>
</tbody></table></div>
<p>This isn’t a full feature review of every app. It’s the part of the decision that’s easiest to get wrong: what you’ll pay, and how often.</p>

<h2>Why SpaceKeep is a one-time purchase</h2>
<p>I built <a href="{APP}">SpaceKeep</a> because I wanted to free up space without losing memories, and without a weekly bill. Reviewing and removing photos, finding similar shots and picking the best one work in the free app. The free version also includes 3 compressions, so you can see the results on your own library. SpaceKeep Pro unlocks unlimited compression with a single purchase, shared with your family through Family Sharing. Everything is analysed on your iPhone, photos are never uploaded, and nothing is deleted until you confirm.</p>
""",
"faq": [
("Is there an iPhone cleaner app without a subscription?", "Yes. SpaceKeep’s Pro upgrade is a one-time purchase, and some other cleaners offer a lifetime option alongside their subscriptions. Check the In-App Purchases section of each listing."),
("Are iPhone cleaner apps safe?", "Deleting through Photos is safe as long as you review what’s deleted; items stay in Recently Deleted for 30 days. Prefer apps that work on device and don’t claim to clean system files, which iOS doesn’t allow."),
("Can a cleaner app clear System Data or junk files on iPhone?", "No. App Store apps can only work with what you give them access to, such as your Photos library or Contacts."),
("Do I need a cleaner app at all?", "Not always. iPhone Storage recommendations, the Duplicates album and Media Types albums handle a lot. Apps help with near-duplicates, fast review and video compression."),
("How do I cancel a cleaner app subscription?", "Settings › [your name] › Subscriptions. Deleting the app does not cancel a subscription."),
],
"related": ["iphone-storage-full", "clean-up-photo-library-fast", "compress-videos-on-iphone"],
},
]
