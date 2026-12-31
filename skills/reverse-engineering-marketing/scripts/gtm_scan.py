"""List the ad and analytics tags configured inside public Google Tag Manager containers.

Downloads only https://www.googletagmanager.com/gtm.js?id=GTM-XXXX, the file every visitor's browser loads.
The code is searched as text and never executed.

Usage: python3 gtm_scan.py GTM-XXXX [GTM-YYYY ...]
Take the container IDs from tag-scan.js (fields gtm and gtm_runtime). Prints one JSON object.
"""

import datetime as dt
import json
import re
import sys
import urllib.request

SIGNATURES = {
    "meta_pixel": (r"connect\.facebook\.net|fbq\(\s*['\"]init", r"fbq\(\s*['\"]init['\"]\s*,\s*['\"](\d{8,20})"),
    "google_ads": (r"\bAW-\d{6,12}\b|googleadservices\.com/pagead/conversion", r"\b(AW-\d{6,12})\b"),
    "ga4": (r"\bG-(?=[A-Z0-9]*\d)[A-Z0-9]{8,12}\b", r"\b(G-(?=[A-Z0-9]*\d)[A-Z0-9]{8,12})\b"),
    "tiktok": (r"analytics\.tiktok\.com|ttq\.load\(", r"ttq\.load\(\s*['\"]([A-Z0-9]{10,30})"),
    "linkedin": (r"snap\.licdn\.com|_linkedin_partner_id", r"_linkedin_partner_id\s*=\s*['\"]?(\d{4,12})"),
    "reddit": (r"redditstatic\.com/ads|rdt\(\s*['\"]init", r"rdt\(\s*['\"]init['\"]\s*,\s*['\"]([at]2_\w+)"),
    "x": (r"static\.ads-twitter\.com|twq\(\s*['\"](?:config|init)", r"twq\(\s*['\"](?:config|init)['\"]\s*,\s*['\"](\w{4,10})"),
    "pinterest": (r"s\.pinimg\.com/ct|pintrk\(\s*['\"]load", r"pintrk\(\s*['\"]load['\"]\s*,\s*['\"](\d{8,16})"),
    "snapchat": (r"sc-static\.net/scevent|snaptr\(\s*['\"]init", r"snaptr\(\s*['\"]init['\"]\s*,\s*['\"]([\w-]{20,40})"),
    "microsoft_ads": (r"bat\.bing\.com", None),
}


def scan(js):
    """Return {tag: [ids]} for every signature found in the container text."""
    text = re.sub(r"\\x([0-9a-fA-F]{2})|\\u([0-9a-fA-F]{4})", lambda m: chr(int(m.group(1) or m.group(2), 16)), js)
    text = text.replace("\\", "")
    out = {}
    for name, (pattern, id_pattern) in SIGNATURES.items():
        if re.search(pattern, text):
            out[name] = sorted(set(re.findall(id_pattern, text))) if id_pattern else []
    return out


def main(ids):
    if not ids or not all(re.fullmatch(r"GTM-[A-Z0-9]{4,9}", i) for i in ids):
        print(__doc__, file=sys.stderr)
        return 2
    result, failed = {}, False
    for i in ids:
        try:
            with urllib.request.urlopen(f"https://www.googletagmanager.com/gtm.js?id={i}", timeout=20) as r:
                result[i] = {"tags": scan(r.read().decode("utf-8", "replace"))}
        except OSError as e:  # report the blocker, keep going with the other containers
            result[i], failed = {"not_available": str(e)[:200]}, True
    print(json.dumps({
        "checked_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "containers": result,
        "note": "Configured in the container is not the same as firing: triggers and consent decide. "
                "No match is bounded to these signatures. Server-side tags are invisible.",
    }, indent=2))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
