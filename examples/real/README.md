# Ten real companies, one day

The skill's method, run on ten known companies on 2026-12-31 from public sources. Every report has the same shape: the one move, what we found, one key choice with two rival explanations, a dated prediction, and a ledger of evidence.

| Company | Market read | The one idea |
|---|---|---|
| [Allbirds](allbirds.md) | US | Half the newest ads name one shoe |
| [Grind](grind.md) | GB ads, US site | Give away the tin that needs refilling |
| [Gymshark](gymshark.md) | GB | 25 ads in one day on one collection |
| [HelloFresh UK](hellofresh-uk.md) | GB | The gift arrives with box 5, not box 1 |
| [Huel](huel.md) | GB ads, US site | One brand, many reasons to buy |
| [Mailchimp](mailchimp.md) | US | A menu page for people leaving a rival |
| [Monzo](monzo.md) | UK | By its own count word of mouth brings most customers; ads seem to push business accounts |
| [Oatly](oatly.md) | UK | Almost no Meta ads; the site is a magazine |
| [PureGym](puregym.md) | UK | Remove the lock-in, then show the price |
| [Who Gives A Crap](who-gives-a-crap.md) | US | Sell "never run out", not toilet paper |

## What these are not
- **Quick depth, not full teardowns.** Read: up to 25 Meta ad titles per company (2 for Oatly, none for PureGym), home page, up to two inner pages (none for Grind), tags, one or two business sources. Videos and ad texts were not read.
- **Not accessible that day**: Instagram, Google Ads Transparency Center and Trustpilot refused an automated browser. The skill does not bypass blocks, so posts, Google ads and reviews are marked UNKNOWN. Canva and Warby Parker refused too and were replaced.
- **Seen from a US connection.** Some sites showed their US version, and cookie banners can differ by country. Nothing here says whether a site complies with privacy law.
- **Totals are rough.** Active-ad counts are the library's estimates.
- **No results data.** Nobody outside can see spend or sales per ad. So no report says that an ad or a page works.

No company here is a client, a partner or a sponsor, and none approved these pages. Names belong to their owners. Screenshots and raw files are not published, because the creatives are not ours. Something wrong? Open an issue with the source and it will be corrected.

## What the test changed in the skill
- `tag-scan.js` missed cookie tools that keep their banner out of the first lines of the page (Huel, Gymshark, Mailchimp). It now names known tools (`consent_tool`) and searches the whole page. Home-made banners still need a look at the screen.
- `tag-scan.js` called a tag "loaded" when only its waiting code was there (Microsoft Ads on Gymshark, Snapchat on Monzo). It now reports `function_found` and `script` separately, and prints clean Meta pixel ids.
- The Meta library tool gave identical totals for different companies (HelloFresh and Gousto 289, Monzo and Allbirds 63). The totals are now described as rough.
- A brand-name search in that tool mostly returns other advertisers. PureGym's page was never found, and its report says so.

## Predictions to check
Each report ends its reconstruction with a dated prediction, from 2027-01-10 (PureGym) to 2027-03-31. Most name the result that would favour the rival explanation, so the reading can be proven wrong.

## Who checked this
A second AI agent compared every report with the saved evidence before publication and found something to correct in all ten; the corrections were made before publishing. It is a check against the evidence, not a human audit.
