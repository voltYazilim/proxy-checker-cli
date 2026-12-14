#!/usr/bin/env python3
"""
Fast async/concurrent HTTP(S) & SOCKS5 bulk proxy checker.
Tests reachability, exit IP, latency (ms), and exports working proxies.

Usage:
    python check_proxies.py proxies.txt --concurrency 20 --timeout 10 --out working.txt
"""
import argparse
import concurrent.futures
import json
import sys
import time
import urllib.request

TEST_URL = "https://hasproxy.com/api/tools/my-ip"


def normalize_proxy(line: str) -> str | None:
    s = line.strip()
    if not s or s.startswith("#"):
        return None
    if "://" in s:
        return s
    parts = s.split(":")
    if len(parts) == 4:
        host, port, user, pwd = parts
        return f"http://{user}:{pwd}@{host}:{port}"
    if len(parts) == 2:
        return f"http://{parts[0]}:{parts[1]}"
    return None


def check_one(proxy_url: str, timeout: float) -> dict:
    start = time.perf_counter()
    try:
        try:
            import requests  # Optional: enables SOCKS5 via requests[socks]
            r = requests.get(
                TEST_URL,
                proxies={"http": proxy_url, "https": proxy_url},
                timeout=timeout,
            )
            ms = round((time.perf_counter() - start) * 1000)
            data = r.json() if r.headers.get("content-type", "").startswith("application/json") else {"raw": r.text[:120]}
            return {"proxy": proxy_url, "ok": r.ok, "status": r.status_code, "ms": ms, "ip": data.get("ip")}
        except ImportError:
            handler = urllib.request.ProxyHandler({"http": proxy_url, "https": proxy_url})
            opener = urllib.request.build_opener(handler)
            with opener.open(TEST_URL, timeout=timeout) as resp:
                ms = round((time.perf_counter() - start) * 1000)
                body = json.loads(resp.read().decode("utf-8", errors="replace"))
                return {"proxy": proxy_url, "ok": resp.status == 200, "status": resp.status, "ms": ms, "ip": body.get("ip")}
    except Exception as exc:
        ms = round((time.perf_counter() - start) * 1000)
        return {"proxy": proxy_url, "ok": False, "status": 0, "ms": ms, "error": str(exc)[:100]}


def main():
    parser = argparse.ArgumentParser(description="Bulk HTTP(S) & SOCKS5 Proxy Checker")
    parser.add_argument("file", help="Path to proxy list file (one proxy per line)")
    parser.add_argument("--concurrency", type=int, default=15, help="Parallel workers (default: 15)")
    parser.add_argument("--timeout", type=float, default=10.0, help="Per-proxy timeout in seconds")
    parser.add_argument("--out", help="Save working proxies to file")
    parser.add_argument("--json", action="store_true", help="Print JSON output")
    args = parser.parse_args()

    with open(args.file, "r", encoding="utf-8") as fh:
        proxies = [p for p in (normalize_proxy(l) for l in fh) if p]

    if not proxies:
        print("No valid proxies found in input file.", file=sys.stderr)
        sys.exit(1)

    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.concurrency) as pool:
        futs = [pool.submit(check_one, p, args.timeout) for p in proxies]
        for fut in concurrent.futures.as_completed(futs):
            res = fut.result()
            results.append(res)
            if not args.json:
                tag = "OK  " if res["ok"] else "FAIL"
                info = f"ip={res.get('ip')} ({res['ms']}ms)" if res["ok"] else res.get("error", "failed")
                print(f"[{tag}] {res['proxy']} -> {info}")

    working = [r for r in results if r["ok"]]
    if args.out:
        with open(args.out, "w", encoding="utf-8") as out_fh:
            for r in working:
                out_fh.write(r["proxy"] + "\n")

    if args.json:
        print(json.dumps({"total": len(results), "working": len(working), "results": results}, indent=2))
    else:
        print(f"\nDone: {len(working)}/{len(results)} proxies live.")


if __name__ == "__main__":
    main()
