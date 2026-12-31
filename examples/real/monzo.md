# Monzo · marketing reverse engineering (2026-12-31)

> Public evidence only, one day, Quick depth. Not affiliated with or approved by Monzo. Explanations marked INFERRED are hypotheses, not facts.

Brief: worked example · In scope: Meta ads, home page, offer, tags · Not in scope: organic posts, Google ads, reviews
Target: Monzo Bank, monzo.com, Meta page 113612035651775
Market: United Kingdom, regulated (financial services) · Business type: Finance, app · Mode: outside-in · Depth: quick
Not accessible: Instagram, Google Ads Transparency Center, Trustpilot (E10)

## The one move
- Constraint: Paid ads and word of mouth do different jobs (INFERRED, E08).
- Move: Let customers bring the easy sale; spend ads on the product people do not yet know you for.
- Check: List your last 30 customers by source. If most came from referrals, move the ad budget to your least-known service for 30 days.

## In one paragraph
Monzo gets most new customers from word of mouth, by its own count, and its newest Meta ads seem to push something else: the business account (E04, E05, E08).

## What we found
- 21 of the 25 newest GB ads are titled "Apply in minutes.", "Contact Sales" or "Speak with the team"; 4 say "Start saving with Monzo" (E04).
- "Apply in minutes" and "Contact sales" are also phrases on the business-account page, so these ads are probably for business (E05, E06).
- The annual report says marketing cost £143.1m (+46%), including a UK-wide business banking campaign, and referral costs rose by £21.6m to £29.5m (E08).
- It also says about 79% of new customers came by word of mouth, referrals included (E08): their claim, their method.
- No marketing pixel was seen before consent; Meta, TikTok, LinkedIn and Microsoft after "Accept all". Snapchat code was present too, but its script was not seen loading (E02).

## Reconstruction
| Key choice | Rival hypotheses | Evidence that separates them | Leading (class, IDs) | Prediction (date) |
|---|---|---|---|---|
| What paid ads are for | H1: ads open the business segment while word of mouth brings most new customers / H2: ads support every product equally and this is a one-off business burst | Titles on five of six December upload days lean the same way (9 December is all savings), and the annual report names the business campaign | H1, INFERRED, E05 E08 | By 2027-02-28 at least half of the 25 newest GB ads still say "Apply in minutes", "Contact Sales" or "Speak with the team". If not, H2 gains |

## Blueprint
| Step | What they use | Its job (INFERRED) | Evidence |
|---|---|---|---|
| Traffic | Word of mouth and paid referral | Most new customers (not split between personal and business) | E08 |
| Hook | Ads with "Apply in minutes" and "Contact Sales" | Opens the business segment | E04 |
| Offer | Free account, then plans from £3 to £19+ a month | Free entry, paid upgrade | E06 |
| Capture | App sign-up or sales contact | Two doors for two sizes of business | E06 |

Weakest link if you copy it: A referral engine needs a product people show to friends. Paying for referrals does not create that.

## Findings ledger
| ID | Claim | Class | Evidence | Confidence | Search boundary | Unknowns |
|---|---|---|---|---|---|---|
| E02 | No marketing pixel seen before consent; four ad platforms after | OBSERVED | tag-scan before and after, monzo.com | High | Home page, US IP | Server-side tracking |
| E04 | Monzo Meta page runs about 63 active ads (library estimate); the 25 read started 2026-12-07 to 12-22 | OBSERVED | Meta Ad Library tool, page 113612035651775, GB, ACTIVE, 2026-12-31 | High on titles, low on the total | Newest first, 25 read; one page name; titles only, no video or body text | Older ads, stopped ads, reach, spend |
| E05 | 21 of 25 newest ads are probably about business accounts | INFERRED | Titles in E04 matched with page text in E06 | Medium | Landing pages of the ads not seen | Ad destination |
| E06 | Plans £3, £9, from £19 a month; business page "Apply in minutes", "Contact sales" | OBSERVED | monzo.com/current-account/plans and /business-banking | High | 2026-12-31 | - |
| E08 | Marketing £143.1m, referral costs £29.5m, 79% word of mouth | OBSERVED | Monzo Annual Report 2026 (PDF), year to March 2026 | High that they report it | Their definitions | How word of mouth is measured |
| E10 | Organic posts, Google ads, reviews on Trustpilot, ad spend and results | UNKNOWN | Instagram, Google Ads Transparency Center and Trustpilot refused the automated browser; not bypassed | - | From this machine, 2026-12-31 | Would need a normal browser session or account access |
