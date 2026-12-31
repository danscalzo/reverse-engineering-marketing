# Grind · marketing reverse engineering (2026-12-31)

> Public evidence only, one day, Quick depth. Not affiliated with or approved by Grind. Explanations marked INFERRED are hypotheses, not facts.

Brief: worked example · In scope: Meta ads, home page, offer, tags · Not in scope: organic posts, Google ads, reviews
Target: Grind, grind.co.uk, Meta page 262353817289956
Market: Ads: GB. Site: US version (/pages/en-us, prices in dollars) · Business type: Ecommerce subscription plus cafés · Mode: outside-in · Depth: quick
Not accessible: Instagram, Google Ads Transparency Center, Trustpilot (E10)

## The one move
- Constraint: The first order must create a reason for the second (INFERRED, E03).
- Move: Give away the object that needs refilling, not just a discount.
- Check: Test "free container + refill" against a plain discount; compare second-order rate at 60 days.

## In one paragraph
Grind sells home-compostable coffee pods, with its London cafés as proof of quality. The first order comes with a free branded tin. Our reading: the tin stays on the counter and asks to be refilled (INFERRED, E01, E03).

## What we found
- First-order offer: 25% off plus a free tin, after signing up with a code. 30 pods at $20.25 (E01, E03).
- All 25 newest GB ads were created on the same day, 24 December; 17 of 25 are sale messages, 6 name a product or drink, 2 are other hooks. None of these titles mentions the tin, so the main idea here comes from the US site only (E04).
- The proof sits above the fold: 13,731 Trustpilot reviews, rated "Great" (E01). Lower down the site says "10,000+ five-star reviews" and "400,000+ customers", which are their claims (E03).
- No cookie banner was seen on the US page, and Meta, TikTok, LinkedIn, Microsoft and Google Ads tags were loaded (E02).

Context: last sales figure found is £30m for the year to April 2024 (E08): it is old.

## Reconstruction
| Key choice | Rival hypotheses | Evidence that separates them | Leading (class, IDs) | Prediction (date) |
|---|---|---|---|---|
| Free tin with the first order | H1: the tin creates the refill habit / H2: the tin is only a gift that raises first-order conversion | The same page sells refills by subscription, in a separate section; repeat rate is not public | H1, INFERRED, E03 | By 2027-03-31 the tin is still in the first-order offer even if the discount shrinks. If the tin goes and the discount stays, H2 gains |

## Blueprint
| Step | What they use | Its job (INFERRED) | Evidence |
|---|---|---|---|
| Hook | Seasonal sale and new flavours | Reason to act today | E04 |
| Offer | 25% off + free tin | Lowers risk and leaves a brand object at home | E01 |
| Handoff | Cafés as proof | Makes pods credible as real coffee | E03 |
| Money event | Refill subscription | Repeat revenue | E03 |

Weakest link if you copy it: The tin costs money up front: without repeat orders it is just a more expensive discount.

## Findings ledger
| ID | Claim | Class | Evidence | Confidence | Search boundary | Unknowns |
|---|---|---|---|---|---|---|
| E01 | Hero, price, tin, Trustpilot count | OBSERVED | Home page screenshot | High | US version, desktop | UK offer |
| E02 | Meta, TikTok, LinkedIn, Microsoft, Google Ads tags; Klaviyo, Clarity, Impact | OBSERVED | tag-scan, no banner seen | High | US IP; UK or EU visitors may see a banner | UK behaviour |
| E03 | Refill offer, café story, customer claims | OBSERVED | Home page text | High that they say it, not that it is true | US version | Independent customer count |
| E04 | Grind Meta page runs about 80 active ads (library estimate); the 25 read started 2026-12-24 | OBSERVED | Meta Ad Library tool, page 262353817289956, GB, ACTIVE, 2026-12-31 | High on titles, low on the total | Newest first, 25 read; one page name; titles only, no video or body text | Older ads, stopped ads, reach, spend |
| E08 | Sales up 38% to a record £30m, year to 30 April 2024 | OBSERVED | caterlyst.com; the 38% also on worldcoffeeportal.com | Medium: press | Accounts not opened | Later years, split between pods and cafés |
| E10 | Organic posts, Google ads, reviews on Trustpilot, ad spend and results | UNKNOWN | Instagram, Google Ads Transparency Center and Trustpilot refused the automated browser; not bypassed | - | From this machine, 2026-12-31 | Would need a normal browser session or account access |
