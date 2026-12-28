"""Render percivalhq.dev guide pages, FAQ, guides hub, sitemap and llms.txt.

Usage: python3 build.py /path/to/percival-scan/site
"""
import html, json, sys, pathlib
from pages import PAGES, UPDATED, UPDATED_TEXT, TRY

SITE = "https://percivalhq.dev"
OUT = pathlib.Path(sys.argv[1])

LOGO = '<svg viewBox="0 0 64 64" aria-hidden="true"><path fill-rule="evenodd" fill="#fff" d="M17 11H47V37H27V53H17ZM27 20V28H37V20Z"/><rect x="27" y="20" width="10" height="8" fill="#ff7a1a"/></svg>'

ORG = {"@type": "Organization", "@id": SITE + "/#org", "name": "PercivalHQ", "alternateName": ["Percival", "Percival security scanner"], "url": SITE + "/",
       "logo": SITE + "/favicon.svg",
       "sameAs": ["https://pypi.org/project/percivalhq/", "https://github.com/RijinRaju/percival-scan"]}

FAQ_ITEMS = [
("What is Percival?", "Percival is a free security scanner for apps built with AI coding tools such as Claude Code, Cursor, Windsurf, Lovable, Bolt and v0. It runs on your laptop, finds security holes, proves each one with a real request against a private copy of your app, and lets your coding agent fix it over MCP."),
("How do I run it?", "Install uv, then run uvx percivalhq scan in your project folder. To use it from Claude Code, run claude mcp add percival -- uvx percivalhq mcp and ask for a security check."),
("Do I need to know about security?", "No. Percival explains each issue in plain English, and your coding agent writes the fix. You review and approve."),
("Does my code get uploaded anywhere?", "No. Percival runs entirely on your laptop. It never uploads your code or your .env file."),
("Do I need an OpenAI or Claude API key?", "No. Percival finds issues without AI. The fixes happen in the coding agent you already use, so there's no extra cost."),
("Is it really free?", "Yes. Every check, unlimited scans and retests, no account and no card. Later we plan paid team features that need a server, such as PR checks in CI and scan history. The scanner on your machine stays free."),
("Which frameworks does it support?", "Next.js, React, Express and FastAPI apps, including apps that use Supabase and Stripe. It reads JavaScript and Python dependencies from package.json, npm, pnpm and yarn lockfiles, requirements files, poetry.lock, uv.lock and Pipfile.lock."),
("What does it check?", "Leaked API keys, users reading each other's data (IDOR), API routes with no login, SQL and NoSQL injection, XSS, SSRF, open redirects, invented and typosquatted packages, dependency CVEs, error pages that leak, weak sessions and JWTs, CORS and security headers."),
("Can a scan change or delete my data?", "The attack checks only send GET, HEAD and OPTIONS requests and never send destructive queries. Still, point it at a local or staging database, not production."),
("Do I need Docker?", "No. If Docker is running, Percival tests your app in a container. Without it, Percival starts your app on 127.0.0.1 with fake keys, so your dependencies need to be installed."),
("Can I use it in CI or a deploy script?", "Yes. uvx percivalhq scan --static-only --fail-on high exits with code 1 when it finds anything rated high or critical."),
("Does Percival collect anything?", "Anonymous usage counts after each scan: a random install id, versions, whether it ran in CI, and the number of findings. Never your code, file names, paths, URLs or secrets. Turn it off with percivalhq telemetry off or DO_NOT_TRACK=1."),
]


def esc(s):
    return html.escape(s, quote=True)


def head(title, desc, path, ld, extra=""):
    url = SITE + path
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">
<meta name="theme-color" content="#000000">
<meta property="og:type" content="article">
<meta property="og:site_name" content="PercivalHQ">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{SITE}/og.png?v=2">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{SITE}/og.png?v=2">
<script type="application/ld+json">
{json.dumps({"@context": "https://schema.org", "@graph": ld}, ensure_ascii=False)}
</script>
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600;700&family=Geist+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/page.css">
<script defer src="https://cloud.umami.is/script.js" data-website-id="f9bb66a2-b641-4eef-b996-7d9be3f3c8c2"></script>
{extra}</head>
<body>
<nav><div class="wrap">
<a class="logo" href="/" aria-label="Percival home">{LOGO}Percival</a>
<div class="links"><a href="/guides/">Guides</a><a href="/faq/">FAQ</a><a class="btn" href="/#install" data-umami-event="subpage-nav-start">Start free</a></div>
</div></nav>
"""


FOOT = """<footer><div class="wrap">
<span>© PercivalHQ · Free security scanner for AI-built apps</span>
<span><a href="/">Home</a> · <a href="/guides/">Guides</a> · <a href="/vibe-coding-security-checklist/">Checklist</a> · <a href="/alternatives/">Compare</a> · <a href="/faq/">FAQ</a> · <a href="https://pypi.org/project/percivalhq/" rel="noopener">PyPI</a> · <a href="/#report">Report an issue</a> · <a href="https://buymeacoffee.com/rijin" target="_blank" rel="noopener" data-umami-event="subpage-footer-coffee">Buy me a coffee</a></span>
</div></footer>
</body>
</html>
"""


def crumbs(items):
    """items: list of (name, path)."""
    ld = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p} for i, (n, p) in enumerate(items)]}
    links = " / ".join(f'<a href="{p}">{esc(n)}</a>' if i < len(items) - 1 else esc(n) for i, (n, p) in enumerate(items))
    return ld, f'<div class="crumbs">{links}</div>'


def faq_ld(items):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


def faq_html(items):
    return "\n".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in items)


def write(path, text):
    f = OUT / path.strip("/") / "index.html"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text)


def related(cur):
    # Rotate through the guides so every page gets related links, not just the first four.
    i = next(n for n, p in enumerate(PAGES) if p["slug"] == cur)
    others = [PAGES[(i + k) % len(PAGES)] for k in range(1, 5)]
    return '<h2>Related guides</h2><div class="cards">' + "".join(
        f'<a href="/{p["slug"]}/"><b>{esc(p["h1"].split(":")[0])}</b><span>{esc(p["card"])}</span></a>' for p in others) + "</div>"


for p in PAGES:
    path = f"/{p['slug']}/"
    bc_ld, bc = crumbs([("Home", "/"), ("Guides", "/guides/"), (p["h1"].split(":")[0], path)])
    article = {"@type": "TechArticle", "headline": p["h1"], "description": p["description"],
               "url": SITE + path, "datePublished": UPDATED, "dateModified": UPDATED,
               "author": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"},
               "about": {"@type": "SoftwareApplication", "name": "Percival", "url": SITE + "/"}}
    ld = [ORG, article, bc_ld] + ([faq_ld(p["faq"])] if p.get("faq") else [])
    body = (head(p["title"], p["description"], path, ld) + "<main>\n" + bc +
            f"\n<h1>{esc(p['h1'])}</h1>\n<p class=\"meta\">Updated {UPDATED_TEXT}</p>\n"
            f"<p class=\"lede\">{esc(p['lede'])}</p>\n" + p["body"] + TRY.format(slug=p["slug"]) +
            (f"<h2>Questions</h2>\n{faq_html(p['faq'])}\n" if p.get("faq") else "") +
            related(p["slug"]) + "\n</main>\n" + FOOT)
    write(path, body)

# guides hub
bc_ld, bc = crumbs([("Home", "/"), ("Guides", "/guides/")])
hub_ld = [ORG, bc_ld, {"@type": "CollectionPage", "name": "Percival security guides", "url": SITE + "/guides/",
          "hasPart": [{"@type": "TechArticle", "headline": p["h1"], "url": f"{SITE}/{p['slug']}/"} for p in PAGES]}]
cards = "".join(f'<a href="/{p["slug"]}/"><b>{esc(p["h1"].split(":")[0])}</b><span>{esc(p["card"])}</span></a>' for p in PAGES)
write("/guides/", head("Security Guides for Vibe-Coded and AI-Built Apps · Percival",
      "Plain-English guides to securing apps built with Cursor, Claude Code, Lovable, Bolt and v0: leaked keys, IDOR, Supabase, fake packages and more.",
      "/guides/", hub_ld) + "<main>\n" + bc + """
<h1>Security guides for AI-built apps</h1>
<p class="lede">Short, plain-English guides to the security holes AI coding tools leave most often, how to check for each one by hand, and how to automate the check for free.</p>
<div class="cards">""" + cards + "</div>\n" + TRY.format(slug="guides") + "</main>\n" + FOOT)

# faq
bc_ld, bc = crumbs([("Home", "/"), ("FAQ", "/faq/")])
write("/faq/", head("Percival FAQ: Free Local Security Scanner for AI-Built Apps",
      "Answers about Percival: what it checks, how to run it, frameworks, privacy, Docker, CI, MCP and pricing (free).",
      "/faq/", [ORG, bc_ld, faq_ld(FAQ_ITEMS)]) + "<main>\n" + bc +
      "\n<h1>Frequently asked questions</h1>\n" + faq_html(FAQ_ITEMS).replace("<details>", "<details open>") +
      TRY.format(slug="faq") + "</main>\n" + FOOT)

# sitemap
urls = [("/", "1.0"), ("/guides/", "0.8"), ("/faq/", "0.7")] + [(f"/{p['slug']}/", "0.8") for p in PAGES]
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
sm += [f"  <url><loc>{SITE}{u}</loc><lastmod>{UPDATED}</lastmod><priority>{pr}</priority></url>" for u, pr in urls]
sm.append("</urlset>")
(OUT / "sitemap.xml").write_text("\n".join(sm) + "\n")

# llms.txt
llms = f"""# Percival

> Percival is a free, local security scanner for apps built with AI coding tools (Claude Code, Cursor, Windsurf, Lovable, Bolt, v0, Replit). It finds security holes, proves each one with a real request against a private copy of the app started with fake keys, and gives the findings to the user's coding agent over MCP so the agent can fix them and re-test. Code and keys never leave the machine. No account, no API key.

Install and run (needs uv): `uvx percivalhq scan` in the project folder.
Add to Claude Code: `claude mcp add percival -- uvx percivalhq mcp`, then ask "Run a Percival scan and fix what it finds."
MCP tools: `scan`, `list_findings`, `retest`.
Supports Next.js, React, Express and FastAPI, including Supabase and Stripe.
Checks: leaked API keys (Supabase service_role, Stripe, OpenAI, Anthropic, AWS, GitHub), cross-user data access (IDOR), unauthenticated API routes, SQL and NoSQL injection, XSS, SSRF, open redirects, AI-hallucinated and typosquatted packages, dependency CVEs, error leaks, weak sessions and JWTs, CORS, security headers.
CI gate: `uvx percivalhq scan --static-only --fail-on high` exits 1 on high or critical findings.

## Docs

- [Home]({SITE}/): what Percival does and how to install it
- [FAQ]({SITE}/faq/): privacy, frameworks, Docker, CI, pricing
- [Package on PyPI](https://pypi.org/project/percivalhq/): full README with every check and command

## Guides

""" + "\n".join(f"- [{p['h1'].split(':')[0]}]({SITE}/{p['slug']}/): {p['card']}" for p in PAGES) + "\n"
(OUT / "llms.txt").write_text(llms)
print("built", len(PAGES) + 2, "pages")
