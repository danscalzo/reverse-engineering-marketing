# Who Gives A Crap · marketing reverse engineering (2026-12-31)

> Public evidence only, one day, Quick depth. Not affiliated with or approved by Who Gives A Crap. Explanations marked INFERRED are hypotheses, not facts.

Brief: worked example · In scope: Meta ads, home page, offer, tags · Not in scope: organic posts, Google ads, reviews
Target: Who Gives A Crap, us.whogivesacrap.org, Meta page 114570545240850
Market: United States (ads currency AUD) · Business type: Ecommerce subscription, household · Mode: outside-in · Depth: quick
Not accessible: Instagram, Google Ads Transparency Center, Trustpilot (E10)

## The one move
- Constraint: Nobody plans a toilet-paper purchase (INFERRED, E03).
- Move: Sell "never run out" and calculate the frequency for the customer.
- Check: Add a 3-question calculator before the subscription for 30 days; compare subscription rate with the plain page.

## In one paragraph
Who Gives A Crap sells toilet paper by subscription and says it donates 50% of profits (E06). Our reading: humour is there to earn attention, the donation to justify the choice, the calculator to lead to a subscription (INFERRED, E03, E04).

## What we found
- 20 newest US ads read: 7 distinct titles plus 3 without one, all started on 2026-12-28 (E04).
- The titles mix planet, comfort, cost and convenience: "TP for people who hate running out of TP" sells the subscription itself (E04).
- Three questions (type, people at home, storage) produce a delivery schedule (E03).
- The home page shows two first-order offers: "20% off" and "$15 off your first box". On the $75 box they are the same amount (E05).
- The donation is a running figure, $14,427,960, not a vague promise (E03).
- Five ad platforms were loaded before any cookie choice, seen from the US (E02).

Context: in the UK it also sells through Tesco, Waitrose and Ocado, and reports retail sales value up 42% (E08). The subscription is not its only channel there.

## Reconstruction
| Key choice | Rival hypotheses | Evidence that separates them | Leading (class, IDs) | Prediction (date) |
|---|---|---|---|---|
| Humour plus a precise donation figure | H1: humour gets the click and the figure closes the doubt / H2: price and convenience do the selling and the rest is decoration | Titles cover all four reasons in one batch, so they seem to be asking the same question | H1, INFERRED, E03 E04 | By 2027-02-28 at least a third of the 20 newest US titles mention planet, trees or donation. If price and convenience take over, H2 gains |

## Blueprint
| Step | What they use | Its job (INFERRED) | Evidence |
|---|---|---|---|
| Hook | Jokes with a reason inside | Makes a dull product shareable | E04 |
| Offer | 20% off the first subscription | Pushes subscription, not a single box | E03 |
| Capture | 3-question calculator | Removes "how much do I need?" | E03 |
| Follow-up | Reminder before each delivery, skip any time | Removes subscription fear | E03 |

Weakest link if you copy it: The joke sits next to a specific donation figure (their number, not audited here). Without one, the same joke may read as a gimmick.

## Findings ledger
| ID | Claim | Class | Evidence | Confidence | Search boundary | Unknowns |
|---|---|---|---|---|---|---|
| E02 | Meta, TikTok, Pinterest, Microsoft and Google Ads loaded before any cookie choice | OBSERVED | tag-scan, us.whogivesacrap.org | High | US IP: UK or EU visitors may see something else | - |
| E03 | Offers, calculator, donation figure, subscription terms | OBSERVED | us.whogivesacrap.org home page | High that they say it | 2026-12-31 | Donation audit |
| E04 | Who Gives A Crap Meta page runs about 258 active ads (library estimate); the 20 read started 2026-12-28 | OBSERVED | Meta Ad Library tool, page 114570545240850, US, ACTIVE, 2026-12-31 | High on titles, low on the total | Newest first, 20 read; one page name; titles only, no video or body text | Older ads, stopped ads, reach, spend |
| E05 | 20% of $75 = $15 | DERIVED | Prices in E03 | High | 48 bamboo rolls; on the $68 box 20% is $13.60 | Which offer applies at checkout |
| E06 | 50% of profits donated | OBSERVED | us.whogivesacrap.org/pages/our-impact | High that they say it | 2026-12-31 | Donation audit |
| E08 | UK revenue £51.7m (+13.5%); retail sales value +42%, in a passage about Waitrose and Ocado | OBSERVED | retailtimes.co.uk | Medium: press based on the company | UK only | US figures |
| E10 | Organic posts, Google ads, reviews on Trustpilot, ad spend and results | UNKNOWN | Instagram, Google Ads Transparency Center and Trustpilot refused the automated browser; not bypassed | - | From this machine, 2026-12-31 | Would need a normal browser session or account access |
