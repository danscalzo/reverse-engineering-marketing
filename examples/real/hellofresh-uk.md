# HelloFresh UK · marketing reverse engineering (2026-12-31)

> Public evidence only, one day, Quick depth. Not affiliated with or approved by HelloFresh UK. Explanations marked INFERRED are hypotheses, not facts.

Brief: worked example · In scope: Meta ads, home page, offer, tags · Not in scope: organic posts, Google ads, reviews
Target: HelloFresh, hellofresh.co.uk, Meta page 216555478423486
Market: United Kingdom · Business type: Subscription, food · Mode: outside-in · Depth: quick
Not accessible: Instagram, Google Ads Transparency Center, Trustpilot (E10)

## The one move
- Constraint: The first discount wins the trial, not the habit (INFERRED, E06).
- Move: Move part of the welcome gift to a later order.
- Check: Same total cost, two offers: all now vs part on order 3. Compare how many reach order 4.

## In one paragraph
HelloFresh sells recipe boxes by subscription. The headline is 50% off, the same number a rival advertises; the difference is a free Tefal air fryer that arrives only with the fifth box (E04, E06, E09).

## What we found
- All 25 newest GB ads carry one title: "50% Off plus a FREE Tefal Air Fryer!" (E04).
- The site says when the gift arrives: "on your 5th box" (E06). The ad title does not (E04).
- Gousto, the rival read, has 22 of 25 newest ads on "Get 50% off your first box" (E09). The discount alone does not separate them.
- Students, graduates, key workers and Avios collectors get separate doors in the footer (E06).
- No marketing pixel had loaded on arrival; no cookie choice was made, so this is not a finding about what they use (E02).

Context: the group deliberately cut marketing, orders fell and adjusted EBITDA rose 26.3% in the same quarter (E08). That fits a business where keeping customers matters more than winning trials, but it does not prove it.

## Reconstruction
| Key choice | Rival hypotheses | Evidence that separates them | Leading (class, IDs) | Prediction (date) |
|---|---|---|---|---|
| Air fryer on box 5 | H1: the gift is there to carry people past the end of the discount (its length was not seen) / H2: it is there only to beat rivals' 50% in the ad | The gift is tied to box 5, not box 1, which would fit a retention aim better than a first-order aim | H1, INFERRED, E06 | By 2027-03-31 the headline gift, this one or a new one, is still tied to box 3 or later. If it comes with box 1, H2 wins |

## Blueprint
| Step | What they use | Its job (INFERRED) | Evidence |
|---|---|---|---|
| Hook | 50% + a named physical gift | Stands out among equal discounts | E04 |
| Offer | Gift on box 5 | Delays the reward | E06 |
| Capture | Plan builder: adults, children, promo code | Small steps before price | E06 |
| Follow-up | Newsletter with the same offer | Second chance | E03 |

Weakest link if you copy it: A delayed gift that is unclear in the ad can create complaints. Say the condition early.

## Findings ledger
| ID | Claim | Class | Evidence | Confidence | Search boundary | Unknowns |
|---|---|---|---|---|---|---|
| E02 | Three Google Tag Manager containers, no marketing pixel loaded | OBSERVED | tag-scan, hellofresh.co.uk, no cookie choice made | Medium: a region pop-up covered the page | US IP | After consent |
| E03 | Claims, awards, newsletter offer | OBSERVED | Home page text | High | 2026-12-31 | - |
| E04 | HelloFresh Meta page runs about 289 active ads (library estimate); the 25 read started 2026-12-28 to 12-29 | OBSERVED | Meta Ad Library tool, page 216555478423486, GB, ACTIVE, 2026-12-31 | High on titles, low on the total | Newest first, 25 read; one page name; titles only, no video or body text | Older ads, stopped ads, reach, spend |
| E06 | Gift on the 5th box; plan builder; group discounts | OBSERVED | hellofresh.co.uk/about/how-it-works and /plans | High | Checkout not completed | Later box prices |
| E08 | Q3 2026: marketing down 24.1%, orders down 17.9% to 19.6m, average order €70.50 (+7.5% in constant currency), adjusted EBITDA +26.3% | OBSERVED | lebensmittelpraxis.de and esmmagazine.com | Medium: press, group level | Not UK only | UK figures |
| E09 | Gousto: about 289 active ads (library estimate), 22 of 25 titles on 50% off the first box | OBSERVED | Meta Ad Library tool, page 221609751278598, GB, ACTIVE, 2026-12-31 | High on titles | 25 newest; the estimate equals HelloFresh's, so treat both totals as rough | Gousto's site is closed to visitors outside the UK and Ireland, so it was not read |
| E10 | Organic posts, Google ads, reviews on Trustpilot, ad spend and results | UNKNOWN | Instagram, Google Ads Transparency Center and Trustpilot refused the automated browser; not bypassed | - | From this machine, 2026-12-31 | Would need a normal browser session or account access |
