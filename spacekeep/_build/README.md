# /spacekeep/ build

Static pages are generated; edit these sources, not the HTML.

- `build.py`: page templates and landing copy. It writes `spacekeep/index.html`, `blog/index.html` and one page per post, and refreshes the `/spacekeep/` lines in the root `sitemap.xml`. **Set `APP_STORE_ID` here once the App Store listing exists.**
- `articles.py`: the blog posts.
- `images.mjs` + `og.html`: responsive AVIF/WebP screenshots, icons and `og.jpg`, made from `~/projects/SpaceKeep/marketing/app-store`. This needs Node with `sharp` and `playwright`.
- `SEO-PLAN.md`: keywords, intent and next posts.

```bash
python3 spacekeep/_build/build.py
node spacekeep/_build/images.mjs        # only when the screenshots or icon change
python3 -m http.server 8781             # then open http://localhost:8781/spacekeep/
```
