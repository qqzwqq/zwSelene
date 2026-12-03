#!/usr/bin/env python3
"""Fetch, validate, merge and Base58-encode public LunaTV source configs."""
import json
import os
import re
import sys
import time
import urllib.request
import urllib.error
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

ROOT = Path(__file__).resolve().parents[1]
CONFIG = json.loads((ROOT / "sources/upstreams.json").read_text(encoding="utf-8"))
OUT = ROOT / "dist"
RAW = ROOT / "sources" / "raw"
ALPHABET = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
TIMEOUT = 25
UA = "zwSelene-LunaSourceAggregator/1.0"

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as response:
        data = response.read(5 * 1024 * 1024 + 1)
    if len(data) > 5 * 1024 * 1024:
        raise ValueError("source file exceeds 5 MiB")
    return data.decode("utf-8-sig")

def b58encode(data):
    zeros = len(data) - len(data.lstrip(b"\0"))
    number = int.from_bytes(data, "big")
    encoded = ""
    while number:
        number, rem = divmod(number, 58)
        encoded = ALPHABET[rem] + encoded
    return "1" * zeros + (encoded or ("" if zeros else "1"))

def canonical_api(api):
    api = str(api or "").strip()
    # Community feeds sometimes wrap the real API in a public CORS proxy (?url=...).
    # Unwrap for identity/deduplication so the same provider is not counted twice.
    for _ in range(3):
        p = urlsplit(api)
        if p.scheme not in ("http", "https") or not p.netloc:
            return None
        wrapped = next((v for k, v in parse_qsl(p.query, keep_blank_values=True) if k.lower() == "url" and v), None)
        if not wrapped:
            break
        api = wrapped.strip()
    p = urlsplit(api)
    if p.scheme not in ("http", "https") or not p.netloc:
        return None
    # Keep only recognizable VOD/API endpoints; exclude ordinary product pages
    # and generic platform APIs accidentally present in community lists.
    path_lower = p.path.lower()
    if not any(token in path_lower for token in ("/provide/vod", "api.php", "apijson.php", "api.json", "/api/")):
        return None
    # Ignore pagination-only parameters added by health probes.
    query = [(k, v) for k, v in parse_qsl(p.query, keep_blank_values=True) if k.lower() not in ("ac", "pg")]
    return urlunsplit((p.scheme.lower(), p.netloc.lower(), p.path.rstrip("/"), urlencode(query), ""))

def load_feed(feed):
    text = fetch(feed["url"])
    raw_path = RAW / (re.sub(r"[^A-Za-z0-9_.-]+", "_", feed["name"]) + ".json")
    raw_path.parent.mkdir(parents=True, exist_ok=True)
    raw_path.write_text(text.rstrip() + "\n", encoding="utf-8")
    obj = json.loads(text)
    if not isinstance(obj, dict) or not isinstance(obj.get("api_site"), dict):
        raise ValueError("JSON does not contain an api_site object")
    return obj["api_site"]

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    RAW.mkdir(parents=True, exist_ok=True)
    merged = {}
    origins = {}
    errors = []
    fetched = 0

    for feed in CONFIG["feeds"]:
        try:
            sites = load_feed(feed)
            fetched += 1
            for key, site in sites.items():
                if not isinstance(site, dict):
                    continue
                api = canonical_api(site.get("api"))
                if not api:
                    continue
                # Use normalized API URL as the de-duplication key.
                if api in origins:
                    origins[api].append(feed["name"])
                    continue
                # Emit only the three fields used by the known-good hafrey1
                # LunaTV config format. Drop community annotations such as
                # _comment / is_adult that some clients may not understand.
                name = str(site.get("name") or key).strip()
                detail = str(site.get("detail") or "").strip()
                if not detail:
                    parsed_api = urlsplit(api)
                    detail = urlunsplit((parsed_api.scheme, parsed_api.netloc, "", "", ""))
                item = {
                    "name": name,
                    "api": api,
                    "detail": detail,
                }
                output_key = str(key)
                if output_key in merged:
                    output_key = f"{key} ({urlsplit(api).netloc})"
                suffix = 2
                base_key = output_key
                while output_key in merged:
                    output_key = f"{base_key} #{suffix}"
                    suffix += 1
                merged[output_key] = item
                origins[api] = [feed["name"]]
        except Exception as exc:
            errors.append({"source": feed.get("name"), "url": feed.get("url"), "error": str(exc)})

    if fetched == 0 or not merged:
        raise RuntimeError("No valid upstream configuration was fetched; refusing to overwrite published output")

    payload = {"cache_time": 7200, "api_site": merged}
    (OUT / "merged.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    encoded = b58encode(json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8"))
    (OUT / "merged.txt").write_text(encoded + "\n", encoding="ascii")

    adult_count = sum(1 for site in merged.values() if re.search(r"🔞|成人|18\+", str(site.get("name", "")) + " " + str(site.get("category", "")), re.I))
    report = {
        "generated_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "upstreams_total": len(CONFIG["feeds"]),
        "upstreams_fetched": fetched,
        "upstream_errors": errors,
        "unique_sources": len(merged),
        "adult_labeled_sources": adult_count,
        "other_sources": len(merged) - adult_count,
        "duplicate_api_urls_removed": sum(max(0, len(v)-1) for v in origins.values()),
        "sources": [
            {"api": api, "name": merged[next(k for k,v in merged.items() if canonical_api(v.get("api")) == api)].get("name"),
             "category": ("18+" if re.search(r"🔞|成人|18\+", str(merged[next(k for k,v in merged.items() if canonical_api(v.get("api")) == api)].get("name", "")), re.I) else "general"),
             "from": feeds}
            for api, feeds in origins.items()
        ]
    }
    (OUT / "health-report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("upstreams_total","upstreams_fetched","unique_sources","adult_labeled_sources","other_sources","duplicate_api_urls_removed","upstream_errors")}, ensure_ascii=False))
    if fetched == 0:
        sys.exit(1)

if __name__ == "__main__":
    main()
