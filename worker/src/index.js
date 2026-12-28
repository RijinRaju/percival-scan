// Percival issue reporter.
// The "Report an issue" form on percivalhq.dev posts here, and this worker opens
// a GitHub issue in RijinRaju/percival-scan with a token that never reaches the browser.
//
// Secrets / vars (set by .github/workflows/worker.yml):
//   GH_ISSUES_TOKEN  fine-grained GitHub token, Issues: read & write on percival-scan only
//   GH_REPO          "RijinRaju/percival-scan"
//   ALLOWED_ORIGINS  comma-separated origins allowed to post

const LIMITS = { title: [5, 120], details: [10, 5000], steps: [0, 3000], version: [0, 40] };
const KINDS = { bug: "Bug", idea: "Idea", question: "Question" };

export default {
  async fetch(request, env) {
    const origin = request.headers.get("Origin") || "";
    const allowed = (env.ALLOWED_ORIGINS || "").split(",").map((s) => s.trim()).filter(Boolean);
    const cors = allowed.includes(origin)
      ? { "Access-Control-Allow-Origin": origin, "Access-Control-Allow-Methods": "POST, OPTIONS",
          "Access-Control-Allow-Headers": "Content-Type", "Access-Control-Max-Age": "86400", Vary: "Origin" }
      : {};
    const reply = (status, data) =>
      new Response(JSON.stringify(data), { status, headers: { "Content-Type": "application/json", ...cors } });

    if (request.method === "OPTIONS") return new Response(null, { status: 204, headers: cors });
    if (request.method !== "POST" || new URL(request.url).pathname !== "/report") return reply(404, { error: "Not found." });
    // Browsers must come from percivalhq.dev. The percivalhq CLI sends no Origin header
    // (crash reports, only after the user says yes).
    if (origin && !cors["Access-Control-Allow-Origin"]) return reply(403, { error: "Reports are only accepted from percivalhq.dev." });

    if (env.REPORT_LIMITER) {
      const ip = request.headers.get("CF-Connecting-IP") || "unknown";
      const { success } = await env.REPORT_LIMITER.limit({ key: ip });
      if (!success) return reply(429, { error: "Too many reports from you in a short time. Try again in a minute." });
    }
    // Cap for everyone together, so rotating IPs can't flood the repo.
    if (env.GLOBAL_LIMITER) {
      const { success } = await env.GLOBAL_LIMITER.limit({ key: "all" });
      if (!success) return reply(429, { error: "We're getting a lot of reports right now. Try again in a minute." });
    }

    let input;
    try {
      input = await request.json();
    } catch {
      return reply(400, { error: "Couldn't read the report." });
    }
    // Honeypot: real people never see or fill this field.
    if (input.website) return reply(200, { ok: true });

    const clean = {};
    for (const [field, [min, max]] of Object.entries(LIMITS)) {
      const value = typeof input[field] === "string" ? input[field].trim() : "";
      if (value.length < min || value.length > max) {
        return reply(400, { error: `Please give a ${field} between ${min} and ${max} characters.`, field });
      }
      clean[field] = value;
    }
    const kind = typeof input.kind === "string" && Object.hasOwn(KINDS, input.kind) ? input.kind : "bug";
    // Versions look like 0.3.0 or 0.3.0rc1; anything else is dropped.
    if (!/^[0-9A-Za-z.+-]*$/.test(clean.version)) clean.version = "";
    const fromCli = !origin && input.source === "cli";
    if (!origin && !fromCli) return reply(403, { error: "Reports are only accepted from percivalhq.dev." });

    const payload = {
      title: `[${KINDS[kind]}] ${quiet(clean.title)}`,
      body: issueBody(kind, clean, fromCli),
      labels: [fromCli ? "from-cli" : "from-site", kind],
    };
    let res = await createIssue(env, payload);
    if (res.status === 403 || res.status === 422) {
      // A token that can't apply labels still gets the report through.
      console.log("GitHub refused with labels:", res.status, await res.text());
      delete payload.labels;
      res = await createIssue(env, payload);
    }
    if (!res.ok) {
      console.log("GitHub said", res.status, await res.text());
      return reply(502, { error: `We couldn't save your report just now (code ${res.status}). Please try again in a few minutes.` });
    }
    const issue = await res.json();
    return reply(201, { ok: true, number: issue.number });
  },
};

function createIssue(env, payload) {
  return fetch(`https://api.github.com/repos/${env.GH_REPO}/issues`, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${env.GH_ISSUES_TOKEN}`,
      Accept: "application/vnd.github+json",
      "X-GitHub-Api-Version": "2022-11-28",
      "User-Agent": "percival-issue-reporter",
    },
    body: JSON.stringify(payload),
  });
}

// Stop reporters from pinging GitHub users or teams with @mentions.
// Also show HTML entities literally (so &#64; can't become an @) and turn images into
// plain links (no tracking pixels).
function quiet(text) {
  return text
    .replace(/&(#\d+|#x[0-9a-f]+|[a-z]+);/gi, "&amp;$1;")
    .replace(/[@\uFF20](?=[A-Za-z0-9])/g, "@\u200b")
    .replace(/!\[/g, "[");
}

function issueBody(kind, r, fromCli) {
  const parts = [`**What happened**\n\n${quiet(r.details)}`];
  if (r.steps) parts.push(`**Steps to reproduce**\n\n${quiet(r.steps)}`);
  if (r.version) parts.push(`**Percival version:** \`${r.version}\``);
  parts.push(fromCli ? "---\n_Crash report sent from the percivalhq CLI after the user agreed._"
    : `---\n_Sent from the ${KINDS[kind].toLowerCase()} form on percivalhq.dev._`);
  return parts.join("\n\n");
}
