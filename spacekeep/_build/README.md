# /spacekeep/ build

Static pages are generated; edit these sources, not the HTML.

- `build.py`: page templates, landing, support and privacy copy. It writes `spacekeep/index.html`, `blog/`, `support/`, `privacy/` and one page per post, and refreshes the `/spacekeep/` lines in the root `sitemap.xml`. **Set `APP_STORE_ID` here once the App Store listing exists.**
- `articles.py`: the blog posts.
- `images.mjs` + `og.html`: screenshots, landing art, icons and `og.jpg`, made from `~/projects/SpaceKeep/marketing/app-store-sun`. This needs Node with `sharp` and `playwright`.
- Colours: yellow is space you get back, red only what will be deleted. Don't mention paid versions or prices on the site.
- `SEO-PLAN.md`: keywords, intent and next posts.

```bash
python3 spacekeep/_build/build.py
node spacekeep/_build/images.mjs        # only when the screenshots or icon change
python3 -m http.server 8781             # then open http://localhost:8781/spacekeep/
```
