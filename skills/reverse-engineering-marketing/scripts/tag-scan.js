// Read-only tag and funnel scan. Paste into the page console or run with a browser tool's
// JavaScript executor. Changes nothing, sends nothing. Returns one JSON object to save as evidence.
(() => {
  const html = document.documentElement.outerHTML;
  const uniq = (re) => [...new Set((html.match(re) || []))];
  const scripts = [...document.scripts].map((s) => s.src).filter(Boolean);
  const host = (u) => { try { return new URL(u, location.href).hostname; } catch (e) { return null; } };
  return {
    url: location.href.split('#')[0],
    checked_at: new Date().toISOString(),
    consent_tool: [...new Set([...scripts.map(host), ...(window.OneTrust ? ['OneTrust'] : []), ...(window.Cookiebot ? ['Cookiebot'] : [])]
      .filter((h) => /onetrust|cookielaw|cookiebot|cookieinformation|usercentrics|didomi|trustarc|quantcast|iubenda|consentmanager|osano/i.test(h || '')))],
    consent_hint: /cookie|consent/i.test(document.body.innerText)
      ? 'cookie text present on the page: record whether a banner is open and which choice was made before this scan'
      : 'no cookie text found: if consent_tool is not empty, consent may still be holding tags back',
    // function_found alone can be an empty queue waiting for consent: say "loaded" only when script is true
    meta_pixel: { function_found: typeof window.fbq === 'function', script: scripts.some((s) => /connect\.facebook\.net/.test(s)), ids: uniq(/fbq\(\s*['"]init['"]\s*,\s*['"]\d{8,20}/g).map((s) => s.match(/\d{8,20}$/)[0]) },
    gtm: uniq(/GTM-[A-Z0-9]{4,9}/g),
    gtm_runtime: Object.keys(window.google_tag_manager || {}).filter((k) => /^(GTM|G|AW)-/.test(k)),
    ga4: uniq(/\bG-[A-Z0-9]{6,12}\b/g),
    google_ads: uniq(/\bAW-\d{6,12}\b/g),
    tiktok: { function_found: typeof window.ttq === 'object', script: scripts.some((s) => /analytics\.tiktok\.com/.test(s)) },
    linkedin_insight: scripts.some((s) => /snap\.licdn\.com/.test(s)),
    reddit: { function_found: typeof window.rdt === 'function', script: scripts.some((s) => /redditstatic\.com\/ads/.test(s)) },
    x: { function_found: typeof window.twq === 'function', script: scripts.some((s) => /static\.ads-twitter\.com/.test(s)) },
    pinterest: { function_found: typeof window.pintrk === 'function', script: scripts.some((s) => /s\.pinimg\.com\/ct/.test(s)) },
    snapchat: { function_found: typeof window.snaptr === 'function', script: scripts.some((s) => /sc-static\.net\/scevent/.test(s)) },
    microsoft_ads: { function_found: typeof window.uetq === 'object', script: scripts.some((s) => /bat\.bing\.com/.test(s)) },
    first_party_gtm: scripts.filter((s) => /gtm\.js/.test(s) && !/googletagmanager\.com/.test(s)).map(host),
    third_party_hosts: [...new Set(scripts.map(host).filter((h) => h && h !== location.hostname))].sort(),
    iframe_hosts: [...new Set([...document.querySelectorAll('iframe')].map((f) => host(f.src)).filter(Boolean))],
    forms: [...document.forms].map((f) => ({ action_host: host(f.action), fields: [...f.elements].map((e) => e.name || e.type).filter(Boolean).slice(0, 25) })),
    url_param_keys: [...new URLSearchParams(location.search).keys()],
    utm: Object.fromEntries([...new URLSearchParams(location.search)].filter(([k]) => k.startsWith('utm_'))),
    note: 'Absence here is bounded to this page, this load and this consent state. Server-side events are invisible.'
  };
})();
