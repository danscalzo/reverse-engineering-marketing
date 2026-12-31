# Report template

File: `<output folder>/<subject>-<topic>-<YYYY-MM-DD>.md`. Write in the user's language, but keep the evidence IDs (E01), the four class words (OBSERVED, DERIVED, INFERRED, UNKNOWN), H1 / H2 and the ledger's `ID` header in English: `scripts/check_report.py` reads them. Keep it short; the ledger carries the detail.

```markdown
# <Subject> · marketing reverse engineering (<date>)

Brief: <why this subject: own or client / competitor / prospect / inspiration> · In scope: <modules chosen> · Not in scope: <modules left out>
Target: <brand / legal name>, <domains>, <pages>, <country>
Market: <country, language, sector, regulated?> · Business type: <...> · Mode: <outside-in / inside> · Depth: <quick / standard / deep>
Sources used: <list with dates and filters>
Not accessible: <blocked sources and why>

## The one move
- Constraint: <one>
- Move: <one action; more of what works before better, better before new>
- Check: <number, threshold, date>

## In one paragraph
<What they sell, to whom, through which channel, and the one idea that makes it work.>

## The 12 questions
<Only the rows in scope; the others in one line as "not in scope".>
| # | Question | Answer | Class | Status |
|---|---|---|---|---|
| 1 | Structure | ... | OBSERVED | answered |
| ... | | | | |

## How they communicate (last 10 posts)
<Table, one row per post, then the reading: theme and its purpose, product or mood, AI-made or not, voice, aimed at whom vs who buys. See `organic.md`.>

## Site copy
<Headline, what it says and never says, description words, tone, voice consistency. See `landing-site-tracking.md`.>

## Competitors (top level)
<2-4 names: who, what they sell, how they communicate, active ads with filter. What they do that the subject does not.>

## Reconstruction (`reconstruction.md`)
| Key choice | Rival hypotheses | Evidence that separates them | Leading (class, IDs) | Prediction (date) |
|---|---|---|---|---|
| ... | H1 ... / H2 ... | ... | H1, INFERRED, E03 E07 | "..." by <date> |
Why they chose it vs why it works: <kept apart, one line each per key choice>.
Rebuilt test log: <batches, what stopped, what was scaled> or UNKNOWN (only active ads visible).

## Blueprint (the machine)
| Step | What they use | Its job | Evidence | Class | To rebuild it you need |
|---|---|---|---|---|---|
| Traffic / Hook / Offer / Handoff / Capture / Follow-up / Money event | | | | | |
The one idea that makes it run: <one sentence>. Weakest link: <where it breaks if copied>.
Not rebuildable from outside: <spend, test history, unit economics, audiences, CRM: what would resolve each>.

## Best and worst
<3 + 3 with numbers and source, or UNKNOWN.>

## Verdict
- Works on: ... / Not known: ...
- Copy: ... / Improve: ... / Do not copy: ...
- Experiment to run: ...

## Findings ledger
| ID | Claim | Class | Evidence | Confidence | Search boundary | Unknowns |

Evidence artifacts saved in `<subject>-evidence/` named by ID (E01-library.png, E02-tag-scan.json, E03-gads-map.md...).

## Open questions
<What would resolve each.>
```

Landing breakdown file: `<subject>-landing/landing-structure.md`, one section per screenshot: image, what is there, why.
