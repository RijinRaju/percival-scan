# Issue reporter

A small Cloudflare Worker behind the "Report an issue" form on percivalhq.dev and the
percivalhq CLI's ask-first crash reports. It opens a GitHub issue in this repo, so visitors
never leave the site and the GitHub token never reaches the browser.

Live URL: https://percival-issues.percivalhq.workers.dev/report
(set as `data-endpoint` on `#report-form` in `site/index.html`, and as `ENDPOINT` in
percivalhq's `src/percivalhq/crash.py`).

`.github/workflows/worker.yml` deploys it on every push to `main` that touches `worker/`,
using the repo secrets `GH_ISSUES_TOKEN` (fine-grained, Issues read/write on this repo only),
`CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID`.

Guards: only percivalhq.dev origins (or the CLI, which sends no Origin), 3 reports per IP
per minute, a honeypot field, length limits, and @mentions are neutralised.
