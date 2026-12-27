"""Second batch of guide pages (2026-12-21). Inserted into PAGES by pages.py."""

MORE = []

# ---------------------------------------------------------------- supabase rls
MORE.append(dict(
slug="supabase-rls-check",
nav="Supabase RLS",
title="Supabase RLS Check: Is Your Table Open to the Anon Key?",
description="How to check if your Supabase tables are readable by anyone with the anon key, how to turn on Row Level Security, and how to test your policies.",
h1="Supabase RLS check: is your table open to anyone with the anon key?",
card="Check that Row Level Security protects every table.",
lede="Your Supabase anon key is public, so any table without Row Level Security can be read by anyone who opens your site. To check, look for tables with RLS disabled in the Supabase dashboard, then query them with the anon key from outside your app. Turn RLS on for every table in the public schema and add a policy such as auth.uid() = user_id.",
body="""
<h2>Why this matters</h2>
<p>Apps built with <a href="/lovable-app-security/">Lovable</a>, Bolt and other builders often talk to Supabase straight from the browser. That is safe only if every table has Row Level Security (RLS) with policies that limit each user to their own rows. Without RLS, the anon key in your page source works like a read key for the whole table.</p>

<h2>Check 1: which tables have RLS off</h2>
<p>In the Supabase dashboard, open <b>Table Editor</b>. Tables without RLS show a warning label. You can also run this in the SQL editor:</p>
<pre><code>select schemaname, tablename, rowsecurity
from pg_tables
where schemaname = 'public'
order by rowsecurity, tablename;</code></pre>
<p>Any row with <code>rowsecurity = false</code> is open to the anon key.</p>

<h2>Check 2: query as a stranger</h2>
<p>Copy your project URL and anon key from the page source (that is what an attacker would do) and call the REST API with no login:</p>
<pre><code>curl "https://YOUR-PROJECT.supabase.co/rest/v1/profiles?select=*" \\
  -H "apikey: YOUR_ANON_KEY"</code></pre>
<p>If you get rows back, anyone can. Repeat for each table that holds user data.</p>

<h2>Check 3: query as the wrong user</h2>
<p>RLS can be on and still too loose. A policy of <code>using (true)</code> lets every logged-in user read every row. Sign in as one test user, then request another test user's rows. You should get an empty result.</p>

<h2>How to fix it</h2>
<pre><code>alter table public.notes enable row level security;

create policy "Users read their own notes"
on public.notes for select
using ( auth.uid() = user_id );

create policy "Users add their own notes"
on public.notes for insert
with check ( auth.uid() = user_id );</code></pre>
<p>Add matching policies for <code>update</code> and <code>delete</code>. Never use the service role key in the browser to get around a policy; see <a href="/supabase-service-role-key-exposed/">Supabase service role key exposed</a>.</p>

<h2>Where Percival helps</h2>
<p>Percival does not read your RLS policies. It tests what your app actually returns: its cross-user check logs in as two test users and requests each one's records through your API as the other user and with no login (see <a href="/idor-check/">the IDOR check</a>), and its key scan catches a service role key shipped to the browser. Use the SQL check above for tables the browser queries directly.</p>
""",
faq=[
("Is the Supabase anon key a secret?", "No. It is designed to be public. Your data is protected by Row Level Security policies, not by hiding the anon key."),
("Does turning on RLS break my app?", "With RLS on and no policies, the anon key can read nothing, so queries return empty results until you add policies. Add a policy per action (select, insert, update, delete) for each table."),
],
))

# ---------------------------------------------------------------- nextjs api
MORE.append(dict(
slug="nextjs-api-route-security",
nav="Next.js API",
title="Next.js API Route Security: Protect Every Route and Server Action",
description="How to check that every Next.js API route and server action checks login and ownership, why middleware alone is not enough, and how to test it.",
h1="Next.js API route security: protect every route and server action",
card="Make sure every API route and server action checks login.",
lede="In a Next.js app, every API route handler and every server action is a public endpoint that anyone can call directly. Each one must check the session and check that the user owns the data it touches. Middleware and hidden UI buttons are not enough. Test by calling each route with no cookie and with another user's cookie.",
body="""
<h2>The common mistakes</h2>
<ul>
<li><b>Only the page is protected.</b> The dashboard redirects to login, but <code>/api/projects</code> behind it answers anyone.</li>
<li><b>Login is checked, ownership is not.</b> <code>/api/invoices/[id]</code> checks that someone is logged in, then returns any invoice by id. See <a href="/idor-check/">IDOR</a>.</li>
<li><b>Server actions are trusted.</b> A server action is an HTTP endpoint too. If it takes a <code>userId</code> or <code>orgId</code> argument from the client, a user can change it.</li>
<li><b>Middleware matcher gaps.</b> The middleware <code>matcher</code> leaves out a path, or the route is reachable under another path.</li>
</ul>

<h2>The pattern to use</h2>
<pre><code>// app/api/invoices/[id]/route.ts
export async function GET(req: Request, { params }: { params: { id: string } }) {
  const session = await auth();              // your auth library
  if (!session) return new Response(null, { status: 401 });

  const invoice = await db.invoice.findFirst({
    where: { id: params.id, userId: session.user.id },  // ownership in the query
  });
  if (!invoice) return new Response(null, { status: 404 });
  return Response.json(invoice);
}</code></pre>
<p>In server actions, read the user from the session on the server. Never take the user or organisation id from the arguments.</p>

<h2>How to test it</h2>
<ol>
<li>List every file under <code>app/api</code> (or <code>pages/api</code>) and every <code>"use server"</code> function.</li>
<li>Call each GET route with no cookie. Anything that returns data is open.</li>
<li>Call each route that takes an id with another test user's cookie. Anything other than 401, 403 or 404 is a leak.</li>
<li>Check that error responses don't include stack traces or SQL.</li>
</ol>

<h2>Automate it</h2>
<p>Percival reads your routes from the code, starts your Next.js app on <code>127.0.0.1</code> with fake keys, calls each route with no login, and with two test users runs the cross-user check. It also flags secrets in <code>NEXT_PUBLIC_</code> variables, error leaks, injection, and missing security headers.</p>
""",
faq=[
("Is Next.js middleware enough to protect API routes?", "No. Use middleware for redirects, but check the session and ownership inside each route handler and server action, so a matcher mistake can't expose data."),
("Are server actions public?", "Yes. Each server action can be called with a POST request by anyone who can load your site, so treat its arguments as untrusted input."),
],
))

# ---------------------------------------------------------------- stripe
MORE.append(dict(
slug="stripe-secret-key-exposed",
nav="Stripe key",
title="Stripe Secret Key Exposed? What to Do in the First Hour",
description="Leaked your Stripe secret key (sk_live_) in frontend code or a public repo? How to roll it, check for misuse, and stop it happening again.",
h1="Stripe secret key exposed: what to do in the first hour",
card="Roll a leaked sk_live_ key and stop it leaking again.",
lede="If your Stripe secret key (sk_live_...) was in frontend code, a public repo or a build log, roll it in the Stripe dashboard right away, put the new key on your server, then check recent activity for charges, refunds, payouts or webhook changes you didn't make. Only the publishable key (pk_live_...) belongs in the browser.",
body="""
<h2>Step by step</h2>
<ol>
<li><b>Roll the key.</b> In the Stripe dashboard, open <b>Developers → API keys</b> and roll the secret key. Stripe lets you choose when the old key stops working; choose now unless your server can't be updated in time.</li>
<li><b>Deploy the new key</b> to your server's environment variables only.</li>
<li><b>Check for misuse.</b> Review recent payments, refunds, payouts, customers and webhook endpoints, and the request logs under <b>Developers → Logs</b>.</li>
<li><b>Remember the history.</b> Deleting the line isn't enough if it was pushed: the old key is in git history and old builds. Rolling the key is what makes it useless.</li>
<li><b>Use restricted keys.</b> For a server that only needs a few actions, create a restricted key with just those permissions.</li>
</ol>

<h2>How it ends up in the browser</h2>
<ul>
<li>A variable named <code>NEXT_PUBLIC_STRIPE_SECRET_KEY</code> or <code>VITE_STRIPE_SECRET_KEY</code>. Those prefixes ship the value to every visitor.</li>
<li>Checkout or refund code written in a client component instead of an API route.</li>
<li>An env file committed to a public repo.</li>
</ul>

<h2>Check before you deploy</h2>
<p>Percival scans your client code and build output for Stripe, OpenAI, Anthropic, AWS, GitHub and Supabase secret keys, flags secrets in <code>NEXT_PUBLIC_</code> and <code>VITE_</code> variables, and finds env and key files committed to git. It runs locally and never sends your keys anywhere. See also <a href="/supabase-service-role-key-exposed/">exposed Supabase keys</a>.</p>
""",
faq=[
("Is the Stripe publishable key safe to expose?", "Yes. Keys starting with pk_ are meant for the browser. Keys starting with sk_ or rk_ must stay on the server."),
("I leaked a test key (sk_test_). Do I need to roll it?", "Test keys can't move real money, but roll it anyway and fix the leak, because the same mistake will leak the live key next."),
],
))

# ---------------------------------------------------------------- claude code scan
MORE.append(dict(
slug="claude-code-security-scan",
nav="Claude Code scan",
title="Free Security Scan for Apps Built with Claude Code",
description="How to scan a vibe-coded app built with Claude Code for security holes for free: /security-review, a security MCP server, and a live attack scan.",
h1="Free security scan for apps built with Claude Code",
card="Scan a Claude Code app for free and let Claude fix what it finds.",
lede="To scan an app built with Claude Code for security issues for free, combine two things. Claude Code's built-in /security-review reads your changes for risky code. A local scanner such as Percival runs your app and attacks it, then hands each proven finding to Claude over MCP so Claude can fix it and re-test. Both run on your machine and Percival needs no account or API key.",
body="""
<h2>Option 1: /security-review (reads code)</h2>
<p>Claude Code ships a <code>/security-review</code> command that reviews your pending changes for security problems. It is a good first pass on new code. It is a review, not a test: it does not run your app, so it cannot show that a route really returns another user's data.</p>

<h2>Option 2: Percival over MCP (attacks the running app)</h2>
<p>Percival is a free scanner built for vibe-coded apps. Add it to Claude Code once:</p>
<pre><code>claude mcp add percival -- uvx percivalhq mcp</code></pre>
<p>Then ask Claude: “Run a Percival scan and fix what it finds.” Percival reads your code, starts a private copy of your app with fake keys, and sends real attacks. Each finding comes with the exact request that proved it. Claude edits the code, then calls <code>retest</code> to send the same attack again. Setup details for Cursor and Windsurf are on the <a href="/security-mcp-server/">security MCP server</a> page.</p>
<p>Without MCP, run it in a terminal from your project folder:</p>
<pre><code>uvx percivalhq scan</code></pre>

<h2>What a Claude Code app usually gets wrong</h2>
<ul>
<li>API routes that check login but not ownership, so one user can read another's data (<a href="/idor-check/">IDOR</a>).</li>
<li>Secret keys in the browser bundle, such as a <a href="/supabase-service-role-key-exposed/">Supabase service role key</a> or a <a href="/stripe-secret-key-exposed/">Stripe secret key</a>.</li>
<li>Tables with <a href="/supabase-rls-check/">Row Level Security</a> off.</li>
<li><a href="/nextjs-api-route-security/">Next.js API routes and server actions</a> with no session check.</li>
<li><a href="/ai-hallucinated-packages/">Packages that do not exist</a> or are typosquats.</li>
</ul>
<p>The full list is in the <a href="/vibe-coding-security-checklist/">vibe coding security checklist</a>.</p>

<h2>Other free options</h2>
<p>Gitleaks finds secrets in git history, and Supabase's Security Advisor flags database settings. For hosted scanners that check a deployed URL, see the <a href="/alternatives/">comparison of free vibe coding security scanners</a>.</p>
""",
faq=[
("Is there a free Claude Code security scanner?", "Yes. Claude Code's /security-review is built in, and Percival is a free MCP server and CLI that attacks a local copy of your app and lets Claude fix each finding."),
("Does Percival send my code to Anthropic or anyone else?", "No. Percival runs on your machine and calls no AI model. Claude Code already has your code; Percival only gives it findings."),
],
))
