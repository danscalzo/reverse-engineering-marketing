# Mailchimp · marketing reverse engineering (2026-12-31)

> Public evidence only, one day, Quick depth. Not affiliated with or approved by Mailchimp. Explanations marked INFERRED are hypotheses, not facts.

Brief: worked example · In scope: Meta ads, home page, offer, tags · Not in scope: organic posts, Google ads, reviews
Target: Intuit Mailchimp, mailchimp.com, Meta page 43929265776
Market: United States · Business type: Software, subscription · Mode: outside-in · Depth: quick
Not accessible: Instagram, Google Ads Transparency Center, Trustpilot (E10)

## The one move
- Constraint: In a mature market the customer already uses a rival (INFERRED, E06).
- Move: Build one page for people who want to leave a named competitor.
- Check: One "switch from X" page with a real saving example; target 5 booked calls or trials in 30 days.

## In one paragraph
Mailchimp sells email and SMS marketing to small businesses. It talks to two groups: new users (free trial, free plan) and people on another tool, with a "Switch to Mailchimp" page in the main menu that compares it with rivals, Klaviyo first (E03, E06).

## What we found
- The 25 newest US ads use 15 distinct titles, 10 of them twice, created on 9 and 10 December (E04).
- Themes: understanding results (insights, "what's working"), ready-made setup, SMS (E04).
- A quiz opens on arrival: industry and top goals (E01). It personalises the visit and collects intent.
- "Save up to 42% by switching from Klaviyo" and "up to 30x ROI" carry an asterisk. These are their claims, not verified here. The switch page gives conditions for the ROI figure; we did not see a footnote for the 42% (E03, E06).
- Meta, TikTok, Reddit, X, Pinterest, LinkedIn and Microsoft were loaded, with a notice that offered settings only (E02).

## Reconstruction
| Key choice | Rival hypotheses | Evidence that separates them | Leading (class, IDs) | Prediction (date) |
|---|---|---|---|---|
| A switch page in the main menu | H1: growth must now come from rivals' customers and add-ons such as SMS / H2: it is a standard page every software firm has | It is in the main menu and on the home page, and the parent guides Mailchimp to between -1% and zero growth | H1, INFERRED, E06 E08 | By 2027-03-31 at least 3 of the 25 newest US ads name SMS or switching. If none does, H2 gains |

## Blueprint
| Step | What they use | Its job (INFERRED) | Evidence |
|---|---|---|---|
| Hook | "What’s actually driving your revenue?" | Names a doubt owners have | E04 |
| Offer | 14-day trial, free plan under 250 contacts | Low entry | E06 |
| Capture | Industry and goals quiz | Sorts visitors | E01 |
| Money event | Price grows with contacts, SMS add-on | Revenue grows with the customer | E06 |

Weakest link if you copy it: Comparison pages need proof. If you copy this, publish the basis of every saving claim next to it.

## Findings ledger
| ID | Claim | Class | Evidence | Confidence | Search boundary | Unknowns |
|---|---|---|---|---|---|---|
| E01 | Quiz pop-up on the first visit | OBSERVED | Home page screenshot | High | US, first visit | What happens after answers |
| E02 | At least seven ad platforms loaded, cookie notice with settings only | OBSERVED | tag-scan, mailchimp.com | High | US IP: UK or EU visitors may see something else | - |
| E03 | Switching and ROI claims, 11 million businesses | OBSERVED | Home page text | High that they say it | Footnote for the 42% not captured | Method behind the claims |
| E04 | Mailchimp Meta page runs about 143 active ads (library estimate); the 25 read started 2026-12-09 to 12-14 | OBSERVED | Meta Ad Library tool, page 43929265776, US, ACTIVE, 2026-12-31 | High on titles, low on the total | Newest first, 25 read; one page name; titles only, no video or body text | Older ads, stopped ads, reach, spend |
| E06 | Plans, trial, switch page | OBSERVED | mailchimp.com/pricing/marketing and /switch-to-mailchimp | High | Prices change by contacts and country | - |
| E08 | Intuit moved Mailchimp to its own segment and guides it to between -1% and zero growth | OBSERVED | thenextweb.com, 25 August 2026 | Medium: press | SEC filing refused the script (403) | Customer losses |
| E10 | Organic posts, Google ads, reviews on Trustpilot, ad spend and results | UNKNOWN | Instagram, Google Ads Transparency Center and Trustpilot refused the automated browser; not bypassed | - | From this machine, 2026-12-31 | Would need a normal browser session or account access |
