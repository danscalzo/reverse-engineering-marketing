# Gymshark · marketing reverse engineering (2026-12-31)

> Public evidence only, one day, Quick depth. Not affiliated with or approved by Gymshark. Explanations marked INFERRED are hypotheses, not facts.

Brief: worked example · In scope: Meta ads, home page, offer, tags · Not in scope: organic posts, Google ads, reviews
Target: Gymshark Limited, gymshark.com and uk.gymshark.com, Meta page 129669023798560
Market: GB for ads and offer; US home page also read · Business type: Ecommerce, sportswear · Mode: outside-in · Depth: quick
Not accessible: Instagram, Google Ads Transparency Center, Trustpilot (E10)

## The one move
- Constraint: One collection needs many creatives before one wins (INFERRED, E04).
- Move: Pick one product and put all the week's creatives behind it.
- Check: 8+ creatives on one product in one day; after 7 days stop those above target cost per purchase.

## In one paragraph
Gymshark sells gym clothing to people who identify with training. Its 25 newest ads are all for one collection (the other roughly 790 were not read), while the site runs a sale and a set of small permanent discounts for specific groups (E03, E04, E06).

## What we found
- The 25 newest GB ads all carry the same title, "Lift Seamless 2.0 🩷", and were all created on 2026-12-29 (E04).
- The ads read push one collection; the site hero pushes a winter sale "up to 50% off" (E03, E04).
- Five discount doors on the UK site: refer a friend £10, students 12%, email sign-up 10%, NHS and emergency services, youth (E06).
- Before any cookie choice, seen from the US, the Meta script and Google Ads ids were present. The Microsoft Ads script, TikTok, Reddit and Pinterest appeared after accepting (E02).

Context: sales grew while pre-tax profit fell in the last reported year. The company attributes this to investment and reports higher EBITDA, £53.3m (E08). Nothing here shows whether ads or discounts are the reason.

## Reconstruction
| Key choice | Rival hypotheses | Evidence that separates them | Leading (class, IDs) | Prediction (date) |
|---|---|---|---|---|
| One collection, 25 ads in a day | H1: they upload many creatives for one drop and let delivery choose / H2: the ads are one creative repeated for different audiences or creators | The library tool gives titles, not videos: this evidence cannot separate them yet | H1, INFERRED, E04 | By 2027-01-15, opening these 25 ads in the library shows at least 8 different videos or images. If fewer, H2 wins |

## Blueprint
| Step | What they use | Its job (INFERRED) | Evidence |
|---|---|---|---|
| Traffic | A batch of ads on one collection | Concentrates learning | E04 |
| Offer | Sale on the site plus discounts by group | Gives each group an extra reason on top of the public sale | E06 |
| Capture | Email sign-up for 10% | Buys the contact | E06 |

Weakest link if you copy it: The batch works only if there are really different creatives. Repeating one video 25 times is not a test.

## Findings ledger
| ID | Claim | Class | Evidence | Confidence | Search boundary | Unknowns |
|---|---|---|---|---|---|---|
| E02 | Meta script and Google Ads ids before a choice; Microsoft Ads script, TikTok, Reddit, Pinterest after accepting | OBSERVED | tag-scan before and after, gymshark.com | High | US IP: rules and banner may differ in the UK or EU | UK behaviour |
| E03 | Winter sale up to 50%, Conditioning Club launch | OBSERVED | gymshark.com and uk.gymshark.com home pages | High | 2026-12-31 | - |
| E04 | Gymshark Meta page runs about 817 active ads (library estimate); the 25 read started 2026-12-29 | OBSERVED | Meta Ad Library tool, page 129669023798560, GB, ACTIVE, 2026-12-31 | High on titles, low on the total | Newest first, 25 read; one page name; titles only, no video or body text | Older ads, stopped ads, reach, spend |
| E06 | Discount doors and delivery terms | OBSERVED | uk.gymshark.com header and footer | High | 2026-12-31 | Stacking rules |
| E08 | Sales £646m (up from £607.3m), pre-tax profit £7m (from £11.9m), year to 31 July 2025 | OBSERVED | theindustry.fashion article | Medium: press | Accounts not opened | FY26 |
| E10 | Organic posts, Google ads, reviews on Trustpilot, ad spend and results | UNKNOWN | Instagram, Google Ads Transparency Center and Trustpilot refused the automated browser; not bypassed | - | From this machine, 2026-12-31 | Would need a normal browser session or account access |
