"""Content for percivalhq.dev guide pages. Rendered by build.py."""

UPDATED = "2026-12-21"
UPDATED_TEXT = "21 December 2026"

TRY = """<div class="try">
<h2>Check your app in one command</h2>
<p>Percival is a free security scanner that runs on your laptop. It reads your code, starts a private copy of your app with fake keys, attacks it, and hands each proven issue to your coding agent to fix.</p>
<pre><code>uvx percivalhq scan</code></pre>
<p>Or connect it to Claude Code: <code>claude mcp add percival -- uvx percivalhq mcp</code>, then ask “Run a security check on this app.”</p>
<p><a class="btn" href="/#install" data-umami-event="guide-start-{slug}">Start free</a></p>
</div>"""

PAGES = []

# ---------------------------------------------------------------- checklist
PAGES.append(dict(
slug="vibe-coding-security-checklist",
nav="Checklist",
title="Vibe Coding Security Checklist: 12 Checks Before You Deploy",
description="12 security checks for apps built with Cursor, Claude Code, Lovable, Bolt or v0. What to check before you deploy, and how to automate it for free.",
h1="Vibe coding security checklist: 12 checks before you deploy",
card="12 checks to run on an AI-built app before it goes live.",
lede="Before you deploy an app you built with an AI coding tool, check twelve things: secret keys in the browser bundle, committed .env files, users reading each other's data, API routes with no login, injection, invented packages, known CVEs, error pages that leak, XSS and SSRF, session and JWT settings, CORS, and security headers. You can check all twelve in about a minute with a free local scanner.",
body="""
<p>AI coding tools are good at making features work. They are much worse at the parts nobody sees in a demo: who is allowed to read which row, which key is safe to ship to the browser, and what happens when someone sends a request your UI never would. The list below covers the mistakes that show up again and again in apps built with Cursor, Claude Code, Lovable, Bolt, v0 and Replit.</p>

<h2>1. No secret keys in the browser</h2>
<p>Anything in your frontend bundle is public. A Supabase <code>service_role</code> key, a <a href="/stripe-secret-key-exposed/">Stripe secret key</a> (<code>sk_live_</code>), or an OpenAI or Anthropic key in client code gives anyone full access. Watch for secrets in variables prefixed <code>NEXT_PUBLIC_</code> or <code>VITE_</code>, because those prefixes tell the build to ship them to every visitor. Read more: <a href="/supabase-service-role-key-exposed/">Supabase service role key exposed</a>.</p>

<h2>2. No .env or key files in git</h2>
<p>Check that <code>.env</code>, <code>.env.local</code>, <code>.pem</code> and <code>.key</code> files and cloud service-account JSON files are in <code>.gitignore</code> and not in your git history. A key that was ever pushed to a public repo should be rotated, not just deleted.</p>

<h2>3. Users can't read each other's data (IDOR)</h2>
<p>This is the most damaging bug in AI-built apps. Log in as user A, copy the URL of something user A owns, such as <code>/api/invoices/42</code>, and request it as user B and with no login. If it answers, any user can read any record. Read more: <a href="/idor-check/">How to check for IDOR</a>.</p>

<h2>4. Every API route checks login</h2>
<p>AI tools often protect the page but not the API behind it. Call each <code>/api/</code> route directly without a session cookie or token. Anything that returns data should answer 401 or 403.</p>

<h2>5. No SQL or NoSQL injection</h2>
<p>Look for SQL built by joining strings, and for MongoDB filters built straight from <code>req.query</code> or <code>req.body</code>. A request like <code>?email[$ne]=</code> can turn a lookup into “return everyone”.</p>

<h2>6. Every package actually exists</h2>
<p>AI models sometimes invent package names. Attackers publish malicious packages under those names, which is called slopsquatting. Check that each dependency exists, is not a typo of a popular package, and is not brand new and unknown. Read more: <a href="/ai-hallucinated-packages/">AI-hallucinated packages</a>.</p>

<h2>7. No dependencies with known CVEs</h2>
<p>Check the exact versions in your lockfile against published advisories, and upgrade the ones with fixes available.</p>

<h2>8. Error pages don't leak</h2>
<p>Stack traces, SQL errors and file paths in a production response tell an attacker how your app is built. Production errors should be generic.</p>

<h2>9. No XSS, SSRF or open redirects</h2>
<p>Watch for <code>dangerouslySetInnerHTML</code> or <code>v-html</code> with user input, servers that <code>fetch()</code> any URL a user gives them, and redirect parameters that accept any domain.</p>

<h2>10. Sessions and JWTs are signed properly</h2>
<p>Session cookies should be <code>HttpOnly</code>, <code>Secure</code> and <code>SameSite</code>. JWT secrets must be long and random, never <code>secret</code> or <code>changeme</code>, and the server must reject tokens with <code>alg: none</code> or a broken signature.</p>

<h2>11. CORS is not wide open</h2>
<p>A server that reflects any <code>Origin</code> header back, or allows <code>null</code>, while also allowing credentials lets any website make logged-in requests as your users.</p>

<h2>12. Security headers are set</h2>
<p>Set a Content-Security-Policy, <code>X-Frame-Options</code> or <code>frame-ancestors</code>, <code>X-Content-Type-Options: nosniff</code>, a Referrer-Policy and HSTS, and hide framework version banners.</p>

<h2>How to automate this checklist</h2>
<p>Doing all twelve by hand takes an afternoon. Percival runs them for you: the static checks finish in seconds, then it starts your app on <code>127.0.0.1</code> (in Docker when available) with fake keys and sends real, read-only requests to prove each issue. If you use Claude Code, Cursor or Windsurf, the agent gets the findings <a href="/security-mcp-server/">over MCP</a>, writes the fixes, and asks Percival to re-attack until each one is closed.</p>
<p>To block a deploy when something serious is found, add this to your deploy script or CI:</p>
<pre><code>uvx percivalhq scan --static-only --fail-on high</code></pre>
""",
faq=[
("What is the biggest security risk in vibe-coded apps?", "Users being able to read or change other users' data (IDOR), followed by secret keys shipped to the browser. Both are invisible in a demo and easy to exploit."),
("Can my coding agent check its own code for security issues?", "It can review code, but it can't prove an issue exists without running the app and attacking it. A scanner that sends real requests gives the agent evidence to fix and a way to confirm the fix worked."),
("Is there a free vibe coding security scanner?", "Yes. Percival is free with no account: run uvx percivalhq scan in your project folder."),
],
))

# ---------------------------------------------------------------- supabase
PAGES.append(dict(
slug="supabase-service-role-key-exposed",
nav="Supabase keys",
title="Supabase Service Role Key Exposed? How to Check and Fix It",
description="Is your Supabase service_role key exposed in the frontend? How to check, why NEXT_PUBLIC_ and VITE_ variables leak, and how to fix and rotate it.",
h1="Supabase service role key exposed in the frontend: how to check and fix it",
card="Find secret keys shipped to the browser, and rotate them.",
lede="If your Supabase service_role key is anywhere in your frontend code or build output, anyone can read and change every row in your database, because that key bypasses Row Level Security. Search your client code and built JavaScript for it, move it to server-only code, and rotate it in the Supabase dashboard. The anon key is meant to be public; the service_role key never is.",
body="""
<h2>Why this happens in AI-built apps</h2>
<p>When an AI tool hits a permissions error, the quickest “fix” is often to swap the anon key for the service role key. The error goes away, the feature works, and the key that bypasses every security rule is now in your browser bundle. The same thing happens with Stripe secret keys and OpenAI or Anthropic API keys.</p>
<p>The other common cause is an environment variable prefix. In Next.js, any variable that starts with <code>NEXT_PUBLIC_</code> is copied into the JavaScript every visitor downloads. In Vite, the same is true for <code>VITE_</code>. A secret named <code>NEXT_PUBLIC_SUPABASE_SERVICE_ROLE_KEY</code> is public by definition.</p>

<h2>How to check by hand</h2>
<ol>
<li>Build your app (<code>npm run build</code>) and search the output folder (<code>.next/static</code>, <code>dist</code>) for <code>service_role</code>, <code>sk_live_</code>, <code>sk-</code> and <code>sk-ant-</code>.</li>
<li>Search your env files for secrets behind a <code>NEXT_PUBLIC_</code> or <code>VITE_</code> prefix.</li>
<li>Open your deployed site, open the browser dev tools, and search the loaded JavaScript for the same strings.</li>
<li>Decode any Supabase JWT you find (it's base64). If its payload says <code>"role":"service_role"</code>, it's the admin key.</li>
</ol>

<h2>How to fix it</h2>
<ol>
<li>Move every use of the service role key into server-only code: an API route, a server action, or a Supabase Edge Function.</li>
<li>Rename the variable so it has no public prefix, for example <code>SUPABASE_SERVICE_ROLE_KEY</code>.</li>
<li>Rotate the key in the Supabase dashboard. A key that was ever public must be treated as stolen.</li>
<li>Make sure <a href="/supabase-rls-check/">Row Level Security</a> is turned on for every table the anon key can reach, with policies that limit each user to their own rows.</li>
</ol>

<h2>Also check: can users read each other's rows?</h2>
<p>Hiding the key is half the job. If RLS policies are missing or too loose, a logged-in user can still read other users' data through your own API. Percival's cross-user check logs in as two test users and requests each one's records as the other. See <a href="/idor-check/">how the IDOR check works</a>. Percival does not read your RLS policies directly; it tests what your app actually returns.</p>

<h2>What Percival checks for leaked keys</h2>
<p>Percival looks for Stripe, OpenAI, Anthropic, AWS, GitHub and Supabase <code>service_role</code> keys in client code and build output, secrets in <code>NEXT_PUBLIC_</code> and <code>VITE_</code> variables, env files committed to git, and private key files. During the attack scan it also checks whether your server sends a secret back in a response. It does this with fake canary values (<code>prcv_…</code>) in place of your real keys, so nothing real is ever used.</p>
""",
faq=[
("Is it safe to expose the Supabase anon key?", "Yes, the anon key is designed to be public, as long as Row Level Security is enabled with correct policies on every table. The service_role key must never be public."),
("I deleted the key from my code. Am I safe?", "No. If it was ever deployed or pushed to a public repo, rotate it in the Supabase dashboard. Old builds, caches and git history can still contain it."),
("Does Percival upload my keys?", "No. Percival runs on your machine and replaces your real keys with fake values before it starts your app."),
],
))

# ---------------------------------------------------------------- lovable
PAGES.append(dict(
slug="lovable-app-security",
nav="Lovable",
title="Is My Lovable App Secure? A Security Check for Lovable, Bolt and v0",
description="How to check a Lovable, Bolt, v0 or Replit app for leaked keys, open Supabase tables and users reading each other's data. Free and local.",
h1="Is my Lovable app secure? How to check a Lovable, Bolt or v0 app",
card="Check an app from Lovable, Bolt, v0 or Replit before launch.",
lede="Lovable, Bolt, v0 and Replit apps most often fail on the same three things: Supabase tables without Row Level Security, secret keys in frontend code, and API calls that return other users' data. Lovable's built-in scan checks some of this inside Lovable. To test the app as an attacker would, sync it to GitHub, clone it, and run a local scanner against the running app.",
body="""
<h2>The common problems</h2>
<ul>
<li><b>Open tables.</b> The browser talks to Supabase directly with the anon key. Without <a href="/supabase-rls-check/">Row Level Security</a>, anyone with that key can read the whole table.</li>
<li><b>Admin keys in the frontend.</b> The service role key, or a Stripe or OpenAI secret, added to client code to make an error go away. See <a href="/supabase-service-role-key-exposed/">how to check and fix exposed keys</a>.</li>
<li><b>Cross-user data access.</b> One user changes an id in a URL or request and sees someone else's data. See <a href="/idor-check/">the IDOR check</a>.</li>
<li><b>Invented packages.</b> Dependencies that never existed, or that a stranger has since published. See <a href="/ai-hallucinated-packages/">AI-hallucinated packages</a>.</li>
</ul>

<h2>How to scan a Lovable app with Percival</h2>
<ol>
<li>Connect your Lovable project to GitHub (Lovable has a built-in GitHub sync) and clone the repo.</li>
<li>Install dependencies with <code>npm install</code>.</li>
<li>From the project folder, run <code>uvx percivalhq scan</code>.</li>
</ol>
<p>Static results (leaked keys, risky code, fake packages, CVEs) appear in a few seconds. Then Percival starts the app on <code>127.0.0.1</code> with fake keys and attacks it. To test cross-user access, run <code>uvx percivalhq init</code> and add two test users. Use a test or staging Supabase project, never production.</p>
<p>You can also scan the deployed preview: <code>uvx percivalhq scan --url https://your-preview-url</code>. Only scan apps you own.</p>

<h2>Fixing what it finds</h2>
<p>Paste the findings into Lovable's chat, or open the cloned repo in Claude Code or Cursor with <a href="/security-mcp-server/">Percival connected over MCP</a>, and ask the agent to fix and re-check each one. Percival's <code>retest</code> tool sends the same attack again so you know the hole is closed, not just hidden.</p>

<h2>Is Lovable's built-in security scan enough?</h2>
<p>It's a good first step and you should use it. It works only inside Lovable. A separate scan that sends real requests to your running app catches problems in your API logic, such as one user reading another's records through your own endpoint, that a configuration check can't see.</p>
""",
faq=[
("Does Percival work with Bolt, v0 and Replit apps?", "Yes, once you have the code locally. Percival supports Next.js, React, Express and FastAPI apps, including Supabase and Stripe."),
("Do I need to know security to use it?", "No. Each finding is explained in plain English, and your coding agent can write the fix."),
],
))

# ---------------------------------------------------------------- mcp
PAGES.append(dict(
slug="security-mcp-server",
nav="MCP server",
title="Security MCP Server for Claude Code, Cursor and Windsurf",
description="A free security MCP server for Claude Code, Cursor and Windsurf. Your agent scans the app, fixes each finding and re-tests it. Runs locally.",
h1="A security MCP server for Claude Code, Cursor and Windsurf",
card="Let your coding agent scan, fix and re-test security issues.",
lede="Percival is a free MCP server that gives your coding agent three tools: scan, list_findings and retest. Add it to Claude Code with one command, ask for a security check, and the agent fixes each proven issue and re-attacks the app to confirm the fix. It runs on your machine, calls no AI model itself, and needs no API key.",
body="""
<h2>Install</h2>
<h3>Claude Code</h3>
<pre><code>claude mcp add percival -- uvx percivalhq mcp</code></pre>
<h3>Cursor</h3>
<p>Add this to <code>.cursor/mcp.json</code> in your project:</p>
<pre><code>{ "mcpServers": { "percival": { "command": "uvx", "args": ["percivalhq", "mcp"] } } }</code></pre>
<h3>Windsurf and other MCP clients</h3>
<p>Use the same command, <code>uvx</code> with the arguments <code>percivalhq mcp</code>, in the client's MCP settings. You need <a href="https://docs.astral.sh/uv/getting-started/installation/" rel="noopener">uv</a> installed.</p>

<h2>What to ask</h2>
<p>Try: “Run a Percival scan and fix what it finds.” The agent will:</p>
<ol>
<li>call <code>scan</code>, which runs the static checks and then attacks a private copy of your app;</li>
<li>read each finding with <code>list_findings</code>, including the proof request and a suggested fix;</li>
<li>edit your code;</li>
<li>call <code>retest</code> to send the same attack again and confirm the hole is closed.</li>
</ol>
<p>After a round of fixes, ask for a full scan again. A fix can expose a new route that was hidden behind the old bug.</p>

<h2>Why a scanner and not just “review my code for security”</h2>
<p>An agent reviewing its own code gives you opinions. A scanner that runs your app and sends real requests gives you evidence: this URL, as this user, returned that data. The agent then has something concrete to fix, and a test that proves the fix worked. Percival's checks are deterministic, so the same code gives the same result every time.</p>

<h2>What it checks</h2>
<p>Leaked keys, <a href="/idor-check/">cross-user data access (IDOR)</a>, API routes with no login, SQL and NoSQL injection, XSS, SSRF, open redirects, <a href="/ai-hallucinated-packages/">invented and typosquatted packages</a>, dependency CVEs, error leaks, weak sessions and JWTs, CORS and security headers. See the <a href="/vibe-coding-security-checklist/">full checklist</a>.</p>
""",
faq=[
("Does the MCP server send my code to an AI model?", "No. Percival itself never calls an AI model. Your coding agent already has your code; Percival only gives it findings."),
("Does it cost anything?", "No. Percival is free, with unlimited scans and retests and no account."),
],
))

# ---------------------------------------------------------------- idor
PAGES.append(dict(
slug="idor-check",
nav="IDOR",
title="How to Check if Users Can See Other Users' Data (IDOR)",
description="How to test your app for IDOR, where one user can read another user's data by changing an id. Manual steps and a free automated check.",
h1="How to check if users can see other users' data (IDOR)",
card="Test whether one user can read another user's records.",
lede="To test for IDOR (insecure direct object reference), log in as two test users, take a URL for a record user A owns, and request it as user B and with no login. If either request returns the record, any user can read any record by changing the id. The fix is to check ownership on the server for every request, not just hide the link in the UI.",
body="""
<h2>Why AI-built apps get this wrong</h2>
<p>A route like <code>/api/invoices/[id]</code> usually does exactly what it was asked: look up the invoice with that id and return it. What it often doesn't do is check that the invoice belongs to the person asking. The UI only ever shows your own invoices, so in testing everything looks fine.</p>

<h2>Manual test</h2>
<ol>
<li>Create two test accounts, Alice and Bob, on a local or staging database.</li>
<li>As Alice, create a record and note its API URL, for example <code>/api/notes/1</code>.</li>
<li>Copy Bob's session cookie or bearer token from the browser dev tools.</li>
<li>Request Alice's URL with Bob's cookie: <code>curl -H "Cookie: sb-access-token=BOB" http://127.0.0.1:3000/api/notes/1</code></li>
<li>Request it again with no cookie at all.</li>
<li>Repeat for every route that takes an id. Anything other than 401, 403 or 404 is a leak.</li>
</ol>

<h2>Automated test with Percival</h2>
<p>Run <code>uvx percivalhq init</code> and add the two test users to <code>percival.toml</code>:</p>
<pre><code>[[users]]
name = "alice"
cookie = "sb-access-token=..."   # or: bearer = "eyJ..."
owns = ["/api/notes/1"]

[[users]]
name = "bob"
cookie = "sb-access-token=..."
owns = ["/api/notes/2"]</code></pre>
<p>Then run <code>uvx percivalhq scan</code>. Percival requests each object as the other user and with no login, and reports any that leak, with the exact request as proof. Use test accounts only, never production ones.</p>

<h2>How to fix it</h2>
<ul>
<li>In every handler, filter by the current user: <code>where id = :id and user_id = :currentUser</code>.</li>
<li>With Supabase, enable <a href="/supabase-rls-check/">Row Level Security</a> and add a policy such as <code>auth.uid() = user_id</code>.</li>
<li>Return 404 rather than 403 for records the user doesn't own, so ids can't be probed.</li>
<li>Re-run the test after the fix. With Percival connected to your agent, <code>retest</code> does this for you.</li>
</ul>
""",
faq=[
("What does IDOR stand for?", "Insecure direct object reference: the app trusts an id in the request and returns the object without checking the requester is allowed to see it. OWASP groups it under Broken Access Control, the top web app risk."),
("Can a static code scanner find IDOR?", "Rarely, because the code looks correct. It takes two real users and real requests to prove one can read the other's data."),
],
))

# ---------------------------------------------------------------- packages
PAGES.append(dict(
slug="ai-hallucinated-packages",
nav="Fake packages",
title="AI-Hallucinated Packages (Slopsquatting): How to Check Yours",
description="AI tools invent npm and PyPI package names that attackers then publish. How to check your dependencies for fake and typosquatted packages.",
h1="AI-hallucinated packages and slopsquatting: how to check your dependencies",
card="Catch invented, typosquatted and brand-new packages.",
lede="AI coding tools sometimes add dependencies that don't exist. Attackers watch for those invented names and publish malware under them, which is called slopsquatting. Check every package in package.json, requirements.txt or pyproject.toml: it should exist, not be a near-miss spelling of a popular package, and not be a brand-new package with almost no downloads.",
body="""
<h2>How the attack works</h2>
<ol>
<li>A model suggests <code>npm install some-plausible-name</code> for a package that was never published.</li>
<li>The same invented names come up for many users, so attackers register them.</li>
<li>The next person who follows the suggestion installs the attacker's code, which runs during install.</li>
</ol>

<h2>How to check by hand</h2>
<ul>
<li>Look up each dependency on npmjs.com or pypi.org. Confirm it exists and is the project you meant.</li>
<li>Compare names character by character with the popular package you expected (<code>reqeusts</code> is not <code>requests</code>).</li>
<li>Be suspicious of packages published in the last few weeks with very few downloads and no repository link.</li>
</ul>

<h2>Automated check</h2>
<p>Percival checks every dependency against npm and PyPI. It flags names that don't exist, typosquats of popular packages, and brand-new unknown packages. It also checks the exact versions in your lockfile against published advisories (CVEs) and tells you which version to upgrade to. Only package names and versions are sent to the registries; use <code>--offline</code> to skip this.</p>
<pre><code>uvx percivalhq scan --static-only</code></pre>
""",
faq=[
("What is slopsquatting?", "Registering a package under a name that AI models tend to invent, so people who trust the AI's suggestion install the attacker's code."),
("Does Percival support Python and JavaScript?", "Yes. It reads package.json and npm, pnpm and yarn lockfiles, plus requirements files, poetry.lock, uv.lock and Pipfile.lock."),
],
))

# ---------------------------------------------------------------- alternatives
PAGES.append(dict(
slug="alternatives",
nav="Compare",
title="Free Vibe Coding Security Scanners Compared (2026)",
description="ScanVibe, SimplyScan, VibeGuard, VibeWShield, VibeDoctor and Percival compared: how each scans, what's free, and which one fits your app.",
h1="Free vibe coding security scanners compared (2026)",
card="ScanVibe, SimplyScan, VibeGuard, VibeWShield, VibeDoctor and Percival.",
lede="The free scanners for vibe-coded apps split by what they look at. ScanVibe, SimplyScan and VibeWShield scan your deployed URL. VibeGuard scans code you paste or connect. VibeDoctor scans your GitHub repo and your live site. Percival is the one that runs entirely on your laptop: it reads your code, starts a private copy of your app with fake keys, proves each issue with a real request, including one user reading another's data, and your coding agent fixes it over MCP.",
body="""
<h2>The free scanners, side by side</h2>
<table>
<thead><tr><th>Tool</th><th>What it scans</th><th>Signup</th><th>Free tier</th><th>Attacks a running app</th><th>MCP for your agent</th></tr></thead>
<tbody>
<tr><td><a href="https://scanvibe.dev/en" rel="noopener nofollow">ScanVibe</a></td><td>Your deployed URL, passively</td><td>No</td><td>Unlimited scans; Pro $9/mo</td><td>No (passive checks)</td><td>Not mentioned</td></tr>
<tr><td><a href="https://simplyscan.io/" rel="noopener nofollow">SimplyScan</a></td><td>Your public URL; public GitHub repo on Pro</td><td>Yes</td><td>27 checks, 2 rescans; Pro $14.99 a scan</td><td>Not stated</td><td>Paid plans</td></tr>
<tr><td><a href="https://vibeg.io/" rel="noopener nofollow">VibeGuard</a></td><td>Code you paste, upload or connect from GitHub</td><td>Yes</td><td>1 scan a month, JS/TS; Pro $19/mo</td><td>No (code analysis)</td><td>Not mentioned</td></tr>
<tr><td><a href="https://vibewshield.com/" rel="noopener nofollow">VibeWShield</a></td><td>Your deployed URL, black-box</td><td>Quick scan: no. Deep scan: yes</td><td>Quick scan</td><td>Yes, from outside</td><td>Not for your agent (it audits MCP servers)</td></tr>
<tr><td><a href="https://vibedoctor.io/" rel="noopener nofollow">VibeDoctor</a></td><td>Your GitHub repo and live site</td><td>Yes</td><td>“Free Week”, one project</td><td>Not stated</td><td>Yes</td></tr>
<tr><td><b>Percival</b></td><td>Your code and a private local copy of your app</td><td>No</td><td>Everything, unlimited</td><td>Yes, read-only requests, with two test users</td><td>Yes, free</td></tr>
</tbody>
</table>
<p class="meta">From each tool's own homepage on 21 December 2026. Plans change; check their sites.</p>

<h2>Which one to use</h2>
<ul>
<li><b>You only have a live URL and want a 15-second check:</b> ScanVibe or VibeWShield's quick scan. Good for headers, TLS and exposed files on what's already deployed.</li>
<li><b>You want security plus speed, SEO and uptime in one report:</b> SimplyScan or VibeDoctor.</li>
<li><b>You want to check a snippet of code:</b> VibeGuard.</li>
<li><b>You want to find and fix holes before you deploy, without uploading code or keys:</b> Percival. It tests your app logged in as two different users, which is how cross-user data leaks (the most damaging bug in AI-built apps) are proven.</li>
</ul>
<p>They work well together. A sensible routine: Percival on your machine before each deploy, and a URL scanner on the live site after.</p>

<h2>Scanner types</h2>
<table>
<thead><tr><th></th><th>URL scanners</th><th>Repo-upload scanners</th><th>SAST and dependency platforms</th><th>Percival</th></tr></thead>
<tbody>
<tr><td>Where it runs</td><td>Their servers, against your live site</td><td>Their servers, with access to your repo</td><td>Their cloud or your CI</td><td>Your laptop</td></tr>
<tr><td>Your code leaves your machine</td><td>No (but needs a public URL)</td><td>Yes</td><td>Usually</td><td>No</td></tr>
<tr><td>Reads your code</td><td>No</td><td>Yes</td><td>Yes</td><td>Yes</td></tr>
<tr><td>Attacks the running app</td><td>From outside, limited</td><td>Usually not</td><td>Usually not</td><td>Yes, with real requests</td></tr>
<tr><td>Tests users reading each other's data</td><td>No</td><td>Pattern-based at best</td><td>Pattern-based at best</td><td>Yes, with two test users</td></tr>
<tr><td>Fixes</td><td>Advice</td><td>Advice or AI suggestions</td><td>Advice or auto-PRs</td><td>Your own agent fixes over MCP, then Percival re-tests</td></tr>
<tr><td>Price</td><td>Varies</td><td>Varies</td><td>Free tiers, paid teams</td><td>Free</td></tr>
</tbody>
</table>
<p class="meta">General descriptions of each category as of December 2026. Individual products vary; check their sites for details.</p>

<h2>URL scanners</h2>
<p>You paste your deployed URL and get a report on headers, TLS and exposed files. They're quick and need no setup, but they can't see your code, can't log in as two users, and only test what's public. Useful as a final outside check.</p>

<h2>Repo scanners</h2>
<p>Web tools that connect to GitHub and scan your source. They're good at finding keys and risky patterns. The trade-off is that your code is uploaded, and without running the app they can't prove an issue is real.</p>

<h2>Code and dependency platforms (Snyk, Semgrep, Aikido and others)</h2>
<p>Mature tools for teams, strong on dependency CVEs and code patterns, often wired into CI. They're built for developers who already know security, and they mostly read code rather than attack the running app.</p>

<h2>Builder scans (Lovable and others)</h2>
<p>Built into the app builder and worth running. They cover that platform's setup, such as database rules, and work only inside it.</p>

<h2>When Percival fits</h2>
<ul>
<li>You build with <a href="/claude-code-security-scan/">Claude Code</a>, Cursor, Windsurf or <a href="/lovable-app-security/">Lovable</a> and want a check before you deploy.</li>
<li>You don't want to upload your code or your keys anywhere.</li>
<li>You want proof, not a list of maybes, and you want your agent to do the fixing.</li>
</ul>
<p>Percival works well alongside the others. For example, run Percival before you deploy and a URL scanner after.</p>
""",
faq=[
("What is the best free security scanner for vibe-coded apps?", "It depends on what you have. For a deployed URL, ScanVibe and VibeWShield's quick scan are fast and free. To test your app before it's deployed, with your code and a real login as two users, Percival is free, local and fixes issues through your coding agent."),
("Which vibe coding scanner doesn't upload my code?", "Percival runs entirely on your machine. URL scanners like ScanVibe also don't need your code, but they can only test what's public on your live site."),
("Is Percival a Snyk alternative?", "For solo builders checking an AI-built app before launch, yes. Percival covers leaked keys, dependency CVEs and risky code, and adds attack-based checks like cross-user data access. Teams that need dashboards and policy enforcement across many repos may still want a platform like Snyk."),
],
))


# Second batch: insert after the first two guides so the hub reads in a sensible order.
from pages_more import MORE  # noqa: E402
PAGES[2:2] = MORE
