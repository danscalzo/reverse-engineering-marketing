# PureGym · marketing reverse engineering (2026-12-31)

> Public evidence only, one day, Quick depth. Not affiliated with or approved by PureGym. Explanations marked INFERRED are hypotheses, not facts.

Brief: worked example · In scope: Meta ads, home page, offer, tags · Not in scope: organic posts, Google ads, reviews
Target: Pure Gym Limited, puregym.com
Market: United Kingdom · Business type: Local, membership · Mode: outside-in · Depth: quick
Not accessible: Instagram, Google Ads Transparency Center, Trustpilot (E10)

## The one move
- Constraint: People fear being locked in (INFERRED, E03).
- Move: Remove the lock-in first, then show the price.
- Check: Put "cancel any time" next to the price on one page for 30 days; compare sign-up rate with the 30 days before.

## In one paragraph
PureGym sells cheap gym access without a contract. The page covers price, then location, then commitment ("No contract"). We read these as three buyer worries (INFERRED, E03).

## What we found
- Hero: "From £19.99" a month plus a joining fee from £10. "Typical" prices: Off-Peak £18.99, Core £24.99, Plus £31.99 (E03).
- The typical Off-Peak price is lower than the hero price: prices vary by gym, so read all of them as examples. The membership page shows lower "from" prices: £17.99, £22.99 and £28.99 (E03, E06).
- Plus is labelled "Best value" and adds multi-gym access, guests and freezing (E03).
- A free 3-day pass, selected gyms only, ends on 31 December (E03). The group says January to March are its biggest months for joiners and that marketing is generally focused on peaks, above all January and February (E08).
- Its official Meta page was not found in four keyword searches, so nothing is claimed about its ads (E04). The site does load pixels for six ad platforms after consent (E02).

## Reconstruction
| Key choice | Rival hypotheses | Evidence that separates them | Leading (class, IDs) | Prediction (date) |
|---|---|---|---|---|
| Free pass that ends on 31 December | H1: it fills the quiet weeks and stops before the peak, when people pay anyway / H2: it is a rolling deadline that will simply be renewed | The seasonality is in their own report; one snapshot cannot show a renewal | H1, INFERRED, E08 | By 2027-01-10 the home page no longer offers the free 3-day pass. If it does with a new date, H2 wins |

## Blueprint
| Step | What they use | Its job (INFERRED) | Evidence |
|---|---|---|---|
| Hook | Low monthly price | Gets the visit | E03 |
| Offer | No contract, three tiers | Removes fear, then lifts the ticket | E03 |
| Handoff | Gym finder and city pages | Turns a national brand into a local answer | E06 |
| Money event | Joining fee + monthly fee | Cash on day one | E03 |

Weakest link if you copy it: Low price without contract needs many members per gym. A small gym that copies the price without the scale loses money.

## Findings ledger
| ID | Claim | Class | Evidence | Confidence | Search boundary | Unknowns |
|---|---|---|---|---|---|---|
| E02 | Google ids before consent; Meta, TikTok, Reddit, Pinterest, Snapchat, Microsoft after "Accept all" | OBSERVED | tag-scan before and after, puregym.com | High | Home page, US IP | - |
| E03 | Prices, tiers, free pass, student offer up to 30% | OBSERVED | puregym.com home page | High | 2026-12-31 | Price per gym |
| E04 | Meta ads | UNKNOWN | Keyword searches returned other advertisers only | - | 4 keyword searches, GB, ACTIVE, 2026-12-31 | The page ID: open the library in a normal browser |
| E06 | From prices by tier; city pages, class pages, exercise guides in the menu | OBSERVED | puregym.com/membership-options | High | Rankings not checked | Search traffic |
| E08 | 476 UK gyms at 30 Sept 2026; January, February and March are the main joining months; marketing focused on peak periods | OBSERVED | PureGym Q3 2026 report (PDF) | High | Group report | UK marketing spend |
| E10 | Organic posts, Google ads, reviews on Trustpilot, ad spend and results | UNKNOWN | Instagram, Google Ads Transparency Center and Trustpilot refused the automated browser; not bypassed | - | From this machine, 2026-12-31 | Would need a normal browser session or account access |
