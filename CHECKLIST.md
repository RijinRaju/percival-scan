# Vibe coding security checklist

12 checks to run before you deploy an app built with Cursor, Claude Code, Lovable, Bolt, v0 or Replit.
Each one is a mistake AI coding tools make often. You can check them by hand in an afternoon, or
automatically in about a minute with [PercivalHQ](https://percivalhq.dev), a free local scanner:

```bash
uvx percivalhq scan
```

## The checklist

- [ ] **1. No secret keys in the browser.** Search your build output (`.next/static`, `dist`) for
  `service_role`, `sk_live_`, `sk-` and `sk-ant-`. Anything in a `NEXT_PUBLIC_` or `VITE_` variable ships to
  every visitor. [Details](https://percivalhq.dev/supabase-service-role-key-exposed/)
- [ ] **2. No env or key files in git.** Env files, `.pem` and `.key` files and cloud service-account JSON
  belong in `.gitignore`. Rotate any key that was ever pushed.
- [ ] **3. Users can't read each other's data (IDOR).** Request a record user A owns as user B, and with no
  login. [Details](https://percivalhq.dev/idor-check/)
- [ ] **4. Every API route and server action checks login.** Protecting the page doesn't protect the API
  behind it. [Details](https://percivalhq.dev/nextjs-api-route-security/)
- [ ] **5. Row Level Security is on for every Supabase table** the browser can reach.
  [Details](https://percivalhq.dev/supabase-rls-check/)
- [ ] **6. No SQL or NoSQL injection.** No SQL built from strings, no raw `req.query` in Mongo filters
  (`?email[$ne]=` returns everyone).
- [ ] **7. Every package actually exists.** AI invents package names and attackers register them
  (slopsquatting). [Details](https://percivalhq.dev/ai-hallucinated-packages/)
- [ ] **8. No dependencies with known CVEs.** Check the exact versions in your lockfile.
- [ ] **9. Error pages don't leak** stack traces, SQL or file paths.
- [ ] **10. No XSS, SSRF or open redirects.** Watch `dangerouslySetInnerHTML`, `fetch(userUrl)` and
  redirect parameters.
- [ ] **11. Sessions and JWTs are signed properly.** Long random secrets, `HttpOnly`/`Secure`/`SameSite`
  cookies, and the server rejects `alg: none`.
- [ ] **12. CORS and security headers.** Don't reflect any origin with credentials; set CSP,
  frame-ancestors, nosniff, Referrer-Policy and HSTS.

The full guide, with examples for each check: <https://percivalhq.dev/vibe-coding-security-checklist/>

## Automate it

PercivalHQ runs on your machine. It reads your code, starts a private copy of your app with fake keys,
proves each issue with a real read-only request, and hands the findings to Claude Code, Cursor or Windsurf
over MCP so your agent fixes and re-tests them:

```bash
claude mcp add percival -- uvx percivalhq mcp
```

Free, no account, no API key. More guides: <https://percivalhq.dev/guides/>
