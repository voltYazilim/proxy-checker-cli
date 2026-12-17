# Proxy Checker CLI (HTTP/HTTPS & SOCKS5)

[Türkçe Dokümantasyon (README.tr.md)](./README.tr.md) · [Русская документация (README.ru.md)](./README.ru.md)

A lightweight, concurrent command-line tool (Python & Node.js) to bulk-test **HTTP(S)** and **SOCKS5** proxies for reachability, exit IP address, and response latency (ms).

> **Prefer checking in your browser with zero install?** Use the free web version (up to 200 proxies at once): **[HasProxy Free Online Proxy Checker](https://hasproxy.com/en/tools/proxy-checker)**

## Features

- Accepts `http://user:pass@host:port`, `socks5://user:pass@host:port`, `host:port:user:pass`, and `host:port`
- Concurrent testing with configurable worker pool & timeout
- Reports real exit IP and round-trip latency in milliseconds
- Export clean working proxies to a file or JSON output for CI/automation

## Quick Start

### Python (HTTP, HTTPS & SOCKS5)

```bash
# Optional for SOCKS5 support:
pip install "requests[socks]"

python check_proxies.py proxies.example.txt --concurrency 20 --timeout 10 --out working.txt
```

### Node.js (Zero Dependencies, Node 18+)

```bash
node check-proxies.mjs proxies.example.txt
```

## Free Online Proxy Diagnostic Tools

- **[socks5-udp-checker](https://github.com/voltYazilim/socks5-udp-checker)** — Verify real RFC 1928 SOCKS5 UDP (WebRTC STUN `:19302` & QUIC `:443`) support
- [Protocols & SOCKS5 UDP Reference](https://hasproxy.com/en/protocols)
- [Bulk Proxy Checker](https://hasproxy.com/en/tools/proxy-checker) — check up to 200 proxies online
- [Proxy Speed Test](https://hasproxy.com/en/tools/proxy-speed-test) — measure latency and throughput
- [Proxy Rotation Test](https://hasproxy.com/en/tools/rotation-test) — verify rotating vs sticky IP sessions
- [HTTP Header Leak Checker](https://hasproxy.com/en/tools/header-checker) — inspect `Via` / `X-Forwarded-For` leaks
- [IP Lookup](https://hasproxy.com/en/tools/ip-lookup) — check ASN, ISP, and residential classification

## Need Clean Residential Proxies?

Built by **[HasProxy](https://hasproxy.com)** — Residential Proxies across 195+ countries with never-expiring pay-as-you-go GB starting at **$1/GB**, verified **SOCKS5 UDP**, rotating & sticky sessions, no KYC, and instant card + crypto checkout (**+5% crypto bonus**).
