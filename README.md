# Percival

Landing page for [percivalhq.dev](https://percivalhq.dev): a local security scanner for AI-built apps.

The site is one static file, `site/index.html`. Pushing to `main` deploys it to GitHub Pages.

The button links (waitlist, checkout, contact) are set in the `LINKS` block at the bottom of `site/index.html`.

## Guide pages and SEO files

The guide pages (`site/<slug>/index.html`), `site/guides/`, `site/faq/`, `site/sitemap.xml` and `site/llms.txt`
are generated. Edit the content in `tools/seo/pages.py`, then run:

```bash
cd tools/seo && python3 build.py ../../site
```

Shared styles for those pages are in `site/assets/page.css`. The homepage (`site/index.html`) is edited by hand.
