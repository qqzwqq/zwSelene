#!/usr/bin/env python3
"""Daily detailed API health report with rolling 30-day counters and 7-day trends."""
import concurrent.futures, json, time, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timezone, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT=Path(__file__).resolve().parents[1]
INPUT=ROOT/"dist"/"merged.json"
OUT_JSON=ROOT/"dist"/"api-health-report.json"
OUT_MD=ROOT/"dist"/"api-health-report.md"
HISTORY=ROOT/"dist"/"api-health-history.json"
TIMEOUT=12
MAX_BYTES=65536
WORKERS=10
UA="zwSelene-APIHealthCheck/2.0"
SEARCH_WORD="周星驰"
CST=ZoneInfo("Asia/Shanghai")

def request_json(api, extra=None):
    p=urllib.parse.urlsplit(api)
    q=urllib.parse.parse_qsl(p.query, keep_blank_values=True)
    for k,v in (extra or {}).items():
        q=[(a,b) for a,b in q if a!=k]
        q.append((k,v))
    url=urllib.parse.urlunsplit((p.scheme,p.netloc,p.path,urllib.parse.urlencode(q),""))
    req=urllib.request.Request(url,headers={"User-Agent":UA,"Accept":"application/json,text/plain,*/*"})
    start=time.monotonic()
    with urllib.request.urlopen(req,timeout=TIMEOUT) as resp:
        body=resp.read(MAX_BYTES+1); code=resp.status
    elapsed=round((time.monotonic()-start)*1000)
    if len(body)>MAX_BYTES: raise ValueError("响应超过 64 KiB 检测上限")
    data=json.loads(body.decode("utf-8-sig"))
    if not isinstance(data,(dict,list)): raise ValueError("响应不是 JSON 对象/数组")
    return data,code,elapsed

def get_list(data):
    if isinstance(data,list): return data
    for k in ("list","data","result"):
        v=data.get(k)
        if isinstance(v,list): return v
        if isinstance(v,dict):
            for n in ("list","data"):
                if isinstance(v.get(n),list): return v[n]
    return None

def probe(item):
    name=str(item.get("name") or item.get("_key") or "未命名")
    api=str(item.get("api") or "").strip()
    row={"key":str(item.get("_key") or api),"name":name,"detail":str(item.get("detail") or ""),
         "api":api,"status":"invalid_url","http_status":None,"response_ms":None,
         "search_status":"未验证","search_count":None,"message":""}
    p=urllib.parse.urlsplit(api)
    if p.scheme not in ("http","https") or not p.netloc:
        row["message"]="API 地址格式无效"; return row
    try:
        data,code,ms=request_json(api,{"ac":"list","pg":"1"})
        row["http_status"],row["response_ms"]=code,ms
        if get_list(data) is None:
            row["status"]="invalid_response"; row["message"]="未识别到采集列表结构"; return row
        row["status"]="reachable_json"; row["message"]="列表接口返回有效 JSON"
        try:
            search_data,_,_=request_json(api,{"ac":"list","wd":SEARCH_WORD,"pg":"1"})
            found=get_list(search_data)
            if found is None: row["search_status"]="格式不匹配"
            else:
                row["search_count"]=len(found)
                row["search_status"]="支持搜索" if found else "无搜索结果"
        except Exception as exc:
            row["search_status"]="搜索异常"
            row["search_message"]=type(exc).__name__+": "+str(exc)[:120]
    except urllib.error.HTTPError as exc:
        row["http_status"]=exc.code; row["status"]="http_error"; row["message"]="HTTP 请求失败"
    except Exception as exc:
        row["status"]="request_error"; row["message"]=type(exc).__name__+": "+str(exc)[:180]
    return row

def main():
    if not INPUT.exists(): raise SystemExit("dist/merged.json 不存在；请先运行订阅聚合任务")
    sites=json.loads(INPUT.read_text(encoding="utf-8")).get("api_site",{})
    items=[]
    for key,value in sites.items():
        if isinstance(value,dict):
            item=dict(value); item["_key"]=key; items.append(item)
    with concurrent.futures.ThreadPoolExecutor(max_workers=WORKERS) as pool:
        results=list(pool.map(probe,items))
    now=datetime.now(timezone.utc)
    local_date=now.astimezone(CST).date()
    today=local_date.isoformat()
    history=json.loads(HISTORY.read_text(encoding="utf-8")) if HISTORY.exists() else {"days":{}}
    days=history.setdefault("days",{})
    daily={r["key"]:{"ok":r["status"]=="reachable_json","status":r["status"],
                     "search_status":r["search_status"]} for r in results}
    days.setdefault(today,[]).append({"checked_at_utc":now.isoformat(),"results":daily})
    cutoff=(local_date-timedelta(days=29)).isoformat()
    history["days"]={d:v for d,v in days.items() if d>=cutoff}
    HISTORY.write_text(json.dumps(history,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    summaries={}
    for r in results:
        events=[]
        for day,runs in sorted(history["days"].items()):
            for run in runs:
                e=run.get("results",{}).get(r["key"])
                if e: events.append((day,e))
        good=sum(1 for _,e in events if e["ok"]); bad=len(events)-good
        latest={}
        for day,runs in sorted(history["days"].items()):
            for run in runs:
                e=run.get("results",{}).get(r["key"])
                if e: latest[day]=e
        trend=[]
        for offset in range(6,-1,-1):
            day=(local_date-timedelta(days=offset)).isoformat()
            e=latest.get(day)
            trend.append("✅" if e and e["ok"] else ("❌" if e else "➖"))
        count=good+bad
        summaries[r["key"]]={"successes":good,"failures":bad,
          "rate":round(good/count*100,1) if count else 0,"trend":trend,"checks":count}
    results.sort(key=lambda r:(r["status"]!="reachable_json",-summaries[r["key"]]["rate"],r["name"].casefold()))
    total=len(results); ok=sum(r["status"]=="reachable_json" for r in results)
    rated=[summaries[r["key"]]["rate"] for r in results if summaries[r["key"]]["checks"]]
    avg=round(sum(rated)/len(rated),1) if rated else 0
    buckets={"100%":sum(x==100 for x in rated),"80%-99%":sum(80<=x<100 for x in rated),
             "50%-79%":sum(50<=x<80 for x in rated),"<50%":sum(x<50 for x in rated)}
    report={"generated_at_utc":now.isoformat(),
      "generated_at_cst":now.astimezone(CST).strftime("%Y-%m-%d %H:%M:%S CST"),
      "total":total,"reachable_json":ok,"failed_or_unverified":total-ok,
      "average_success_rate_30d":avg,"rate_buckets":buckets,"history_days":30,
      "results":results,"rolling_stats":summaries,
      "note":"成功率统计最近30天检测记录；搜索通过独立 wd 参数请求验证。接口连通及搜索均不代表详情、播放地址或实际播放可用。"}
    OUT_JSON.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    lines=["# API 健康报告（每日自动检测 API 状态）","",
      "## API 状态（最新更新："+report["generated_at_cst"]+"）","",
      f"- 总 API 数量：{total}",f"- 成功 API 数量：{ok}",
      f"- 失败 / 待验证 API 数量：{total-ok}",
      f"- 平均可用率（最近 30 天）：{avg}%",
      f"- 完美可用率（100%）：{buckets['100%']} 个",
      f"- 高可用率（80%-99%）：{buckets['80%-99%']} 个",
      f"- 多数可用率（50%-79%）：{buckets['50%-79%']} 个",
      f"- 低可用率（<50%）：{buckets['<50%']} 个","",
      f"> 成功/失败次数统计最近 30 天检测记录；➖ 表示当天无检测。搜索使用关键词「{SEARCH_WORD}」独立测试。接口正常不代表实际播放可用。","",
      "| 状态 | 资源名称 | 官网 | API | 搜索功能 | 成功次数 | 失败次数 | 成功率 | 最近 7 天趋势 |",
      "|---|---|---|---|---|---:|---:|---:|---|"]
    icons={"reachable_json":"✅","http_error":"🚨","request_error":"🚨","invalid_response":"⚠️","invalid_url":"🚨"}
    for r in results:
        s=summaries[r["key"]]
        search={"支持搜索":"✅","无搜索结果":"无结果"}.get(r["search_status"],"❌ "+r["search_status"])
        lines.append("| {} | {} | [关联]({}) | [接口]({}) | {} | {} | {} | {:.1f}% | {} |".format(
          icons.get(r["status"],"⚠️"),r["name"].replace("|","\\|"),r["detail"] or "-",r["api"],
          search,s["successes"],s["failures"],s["rate"],"".join(s["trend"])))
    lines += ["","### 检测说明","",
      "- 接口状态：请求采集列表接口，检查 HTTP、JSON 和列表结构。",
      f"- 搜索功能：使用关键词「{SEARCH_WORD}」通过 wd 参数单独请求；有结果、无结果和请求异常分开标记。",
      "- 成功率：按最近 30 天保留的检测记录累计；新加入 API 从首次检测开始统计。",
      "- 趋势：最近 7 天每日最后一次检测；➖ 表示当天没有记录。",
      "- 本报告不测试详情、播放地址、解码或实际播放。",""]
    OUT_MD.write_text("\n".join(lines),encoding="utf-8")
    print(json.dumps({"total":total,"reachable_json":ok,"failed_or_unverified":total-ok,
      "average_success_rate_30d":avg,"rate_buckets":buckets},ensure_ascii=False))

if __name__=="__main__": main()
