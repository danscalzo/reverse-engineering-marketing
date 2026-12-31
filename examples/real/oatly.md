# Oatly · marketing reverse engineering (2026-12-31)

> Public evidence only, one day, Quick depth. Not affiliated with or approved by Oatly. Explanations marked INFERRED are hypotheses, not facts.

Brief: worked example · In scope: Meta ads, home page, offer, tags · Not in scope: organic posts, Google ads, reviews
Target: Oatly Group, oatly.com, Meta page 179616462125382
Market: United Kingdom (ads GB, site /en-gb); global home page also read · Business type: Consumer brand sold through retail and cafés · Mode: outside-in · Depth: quick
Not accessible: Instagram, Google Ads Transparency Center, Trustpilot (E10)

## The one move
- Constraint: A brand sold in shops cannot measure itself by website sales (INFERRED, E06).
- Move: If shops or partners sell for you, use the site to be remembered, not to push a cart.
- Check: Ask 20 buyers where they first saw you. If fewer than 3 say the website, stop optimising it for sales.

## In one paragraph
Oatly makes oat drink that people mostly buy in shops and cafés (background knowledge, not measured here). Its website behaves like a magazine and hardly sells: opinions, recipes, trend reports and jokes, starting with the cookie notice (E01, E03).

## What we found
- Only 2 active ads on the main page in GB, one without a title (E04). The other pages read that day, GB or US, range from about 63 to 817.
- The first tiles include a merch store, a "Look Book", a "Future of Taste" report and "Pee for the Planet" (E03).
- The voice reaches the legal text: "We know you didn't come here for cookies" (E01).
- The product page leads with Barista versions, the ones made for coffee (E06).
- The company says branding and advertising costs rose in Q3 2026 (E08), so few Meta ads does not mean little advertising.
- Meta loads only after accepting cookies (E02).

## Reconstruction
| Key choice | Rival hypotheses | Evidence that separates them | Leading (class, IDs) | Prediction (date) |
|---|---|---|---|---|
| Almost no Meta ads | H1: the money goes to brand work, cafés and shops, not to direct Meta ads / H2: ads run from other pages or partners we did not find | Spending rose while this page shows 2 ads, which fits both | Not decided: H1 or H2, UNKNOWN, E04 E08 | By 2027-03-31 a check of partner and retailer pages finds fewer than 20 active GB ads for Oatly. If it finds more, H2 wins |

## Blueprint
| Step | What they use | Its job (INFERRED) | Evidence |
|---|---|---|---|
| Hook | Odd, funny, opinionated content | Gets remembered and shared | E03 |
| Offer | Barista range | Enters through coffee | E06 |
| Money event | Shop or café purchase | Happens off the site | E08 |

Weakest link if you copy it: Voice alone does not put a carton on a shelf. Without distribution this approach has nothing to convert.

## Findings ledger
| ID | Claim | Class | Evidence | Confidence | Search boundary | Unknowns |
|---|---|---|---|---|---|---|
| E01 | Cookie notice and home layout | OBSERVED | Home page screenshot | High | Global home page | - |
| E02 | Plausible before consent; Meta and Google tags after "Accept all" | OBSERVED | tag-scan before and after, oatly.com | High | US IP | - |
| E03 | Home tiles and mission line | OBSERVED | oatly.com and oatly.com/en-gb | High | 2026-12-31 | - |
| E04 | 2 active ads on the main page | OBSERVED | Meta Ad Library tool, page 179616462125382, GB, ACTIVE, 2026-12-31 | High for this page | One page; other page names not searched | Partner and retailer ads |
| E06 | Barista products listed first | OBSERVED | oatly.com/en-gb/products | High | 2026-12-31 | Sales by product |
| E08 | Q3 2026 revenue $243.1m (+9.1%), Europe & International $147.2m (+19.5%); overhead rose, "mainly" on branding and advertising plus distribution | OBSERVED | Company release on finviz.com | High | SEC copy refused the script (403) | Amount spent on advertising |
| E10 | Organic posts, Google ads, reviews on Trustpilot, ad spend and results | UNKNOWN | Instagram, Google Ads Transparency Center and Trustpilot refused the automated browser; not bypassed | - | From this machine, 2026-12-31 | Would need a normal browser session or account access |
