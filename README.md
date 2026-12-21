# Percival

Website for [Percival](https://percivalhq.dev), a free security scanner for apps built with Claude Code, Cursor,
Windsurf and Lovable. It runs on your machine, finds leaked API keys, users reading each other's data (IDOR),
open API routes, injection and AI-invented packages, proves each one with a real request, and lets your coding
agent fix it over MCP.

```bash
uvx percivalhq scan
```

Guides: [vibe coding security checklist](https://percivalhq.dev/vibe-coding-security-checklist/) ·
[Supabase RLS check](https://percivalhq.dev/supabase-rls-check/) ·
[security MCP server](https://percivalhq.dev/security-mcp-server/) ·
[all guides](https://percivalhq.dev/guides/)

## This repo

The site is one static file, `site/index.html`. Pushing to `main` deploys it to GitHub Pages.

The button links (waitlist, checkout, contact) are set in the `LINKS` block at the bottom of `site/index.html`.

## Guide pages and SEO files

The guide pages (`site/<slug>/index.html`), `site/guides/`, `site/faq/`, `site/sitemap.xml` and `site/llms.txt`
are generated. Edit the content in `tools/seo/pages.py`, then run:

```bash
cd tools/seo && python3 build.py ../../site
```

Shared styles for those pages are in `site/assets/page.css`. The homepage (`site/index.html`) is edited by hand.
