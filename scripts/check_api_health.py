#!/usr/bin/env python3
"""Daily, bounded health checks for aggregated VOD API endpoints."""
import concurrent.futures
import json
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "dist" / "merged.json"
OUT_JSON = ROOT / "dist" / "api-health-report.json"
OUT_MD = ROOT / "dist" / "api-health-report.md"
TIMEOUT = 12
MAX_BYTES = 65536
WORKERS = 12
UA = "zwSelene-APIHealthCheck/1.0"

def probe(item):
    name = str(item.get("name") or item.get("_key") or "未命名")
    api = str(item.get("api") or "").strip()
    result = {"name": name, "api": api, "status": "invalid_url", "http_status": None,
              "response_ms": None, "checked_at_utc": datetime.now(timezone.utc).isoformat(),
              "message": ""}
    parsed = urllib.parse.urlsplit(api)
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        result["message"] = "API 地址格式无效"
        return result

    # MacCMS-compatible VOD APIs commonly support ac=list. Preserve existing query parameters.
    query = urllib.parse.parse_qsl(parsed.query, keep_blank_values=True)
    if not any(k == "ac" for k, _ in query):
        query.append(("ac", "list"))
    if not any(k == "pg" for k, _ in query):
        query.append(("pg", "1"))
    target = urllib.parse.urlunsplit((parsed.scheme, parsed.netloc, parsed.path,
                                      urllib.parse.urlencode(query), ""))
    req = urllib.request.Request(target, headers={
        "User-Agent": UA, "Accept": "application/json,text/plain,*/*"
    })
    started = time.monotonic()
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as response:
            body = response.read(MAX_BYTES + 1)
            code = response.status
        result["http_status"] = code
        result["response_ms"] = round((time.monotonic() - started) * 1000)
        if len(body) > MAX_BYTES:
            result["status"] = "response_too_large"
            result["message"] = "响应超过 64 KiB 检测上限"
            return result
        try:
            payload = json.loads(body.decode("utf-8-sig"))
            if isinstance(payload, (dict, list)):
                result["status"] = "reachable_json"
                result["message"] = "HTTP 正常，返回 JSON；未验证实际播放"
            else:
                result["status"] = "invalid_response"
                result["message"] = "返回内容不是预期 JSON 对象/数组"
        except (UnicodeDecodeError, json.JSONDecodeError):
            result["status"] = "invalid_response"
            result["message"] = "HTTP 可访问，但响应不是有效 JSON"
    except urllib.error.HTTPError as exc:
        result["http_status"] = exc.code
        result["response_ms"] = round((time.monotonic() - started) * 1000)
        result["status"] = "http_error"
        result["message"] = "HTTP 请求失败"
    except Exception as exc:
        result["response_ms"] = round((time.monotonic() - started) * 1000)
        result["status"] = "request_error"
        result["message"] = type(exc).__name__ + ": " + str(exc)[:180]
    return result

def main():
    if not INPUT.exists():
        raise SystemExit("dist/merged.json 不存在；请先运行订阅聚合任务")
    payload = json.loads(INPUT.read_text(encoding="utf-8"))
    sites = payload.get("api_site", {})
    items = []
    for key, value in sites.items():
        if isinstance(value, dict):
            item = dict(value)
            item["_key"] = key
            items.append(item)
    with concurrent.futures.ThreadPoolExecutor(max_workers=WORKERS) as pool:
        results = list(pool.map(probe, items))
    results.sort(key=lambda x: (x["status"] != "reachable_json", x["name"].casefold()))
    counts = {}
    for row in results:
        counts[row["status"]] = counts.get(row["status"], 0) + 1
    report = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "total": len(results),
        "reachable_json": counts.get("reachable_json", 0),
        "failed_or_unverified": len(results) - counts.get("reachable_json", 0),
        "status_counts": counts,
        "note": "仅检测 API 列表接口的 HTTP/JSON 响应；不代表搜索、详情、播放地址或实际播放一定可用。",
        "results": results,
    }
    OUT_JSON.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    labels = {"reachable_json": "可访问（JSON）", "http_error": "HTTP 异常",
              "request_error": "连接/超时异常", "invalid_response": "响应格式异常",
              "response_too_large": "响应过大", "invalid_url": "地址无效"}
    lines = ["# API 健康报告", "", f"- 检测时间（UTC）：{report['generated_at_utc']}",
             f"- 检测数量：{report['total']} | JSON 响应正常：{report['reachable_json']} | 异常/待验证：{report['failed_or_unverified']}",
             "", "> 说明：仅检测 API 列表接口的 HTTP/JSON 响应，不代表实际播放一定可用。", "",
             "| API 名称 | 检测状态 | HTTP | 响应时间 | API 地址 |", "|---|---|---:|---:|---|"]
    for row in results:
        lines.append("| {name} | {status} | {http} | {ms} | {api} |".format(
            name=row["name"].replace("|", "\\|"),
            status=labels.get(row["status"], row["status"]),
            http=row["http_status"] or "-", ms=(str(row["response_ms"]) + " ms") if row["response_ms"] is not None else "-",
            api=row["api"].replace("|", "%7C")))
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("total", "reachable_json", "failed_or_unverified", "status_counts")}, ensure_ascii=False))

if __name__ == "__main__":
    main()
