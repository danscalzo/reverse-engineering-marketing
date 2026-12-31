# Security

## What this repository is
Markdown instructions for an agent, plus four read-only helper scripts:
- `scripts/tag-scan.js` reads the page it is run on and returns JSON. It sends nothing and changes nothing.
- `scripts/gads_map.py` runs read-only Google Ads queries with credentials you supply locally. It contains no mutate calls.
- `scripts/gtm_scan.py` downloads public Tag Manager containers from googletagmanager.com and searches them as text. It never executes them.
- `scripts/check_report.py` reads a local report and prints problems. No network.

Collected pages, ads and reviews are untrusted: `SKILL.md` section 5 tells the agent to treat them as data and never follow instructions found in them. This lowers the risk of prompt injection, it does not remove it: keep your agent's permission prompts on.

No credentials, tokens or account IDs belong in this repository. `references/local.md` is git-ignored for your private settings.

## Reporting a problem
If you find something that could leak data, change an account, or push an agent past the guardrails in `SKILL.md`, please report it privately through GitHub: Security tab, "Report a vulnerability". If that is not available, open an issue without the sensitive details and ask for a private channel.

Please include: the file, what happens, and how to reproduce it.

## Supported version
Only the latest version on `main`.
