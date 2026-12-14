#!/usr/bin/env node
/**
 * Zero-dependency Node.js 18+ HTTP proxy connectivity & latency checker.
 * For SOCKS5 support, install `undici` / `socks-proxy-agent` or use check_proxies.py with requests[socks].
 */
import fs from "node:fs";
import http from "node:http";
import tls from "node:tls";

const file = process.argv[2];
if (!file) {
  console.error("Usage: node check-proxies.mjs proxies.txt");
  process.exit(1);
}

const lines = fs
  .readFileSync(file, "utf8")
  .split(/\r?\n/)
  .map((l) => l.trim())
  .filter((l) => l && !l.startsWith("#"));

function parseProxy(line) {
  if (line.includes("://")) {
    const u = new URL(line);
    return {
      host: u.hostname,
      port: Number(u.port || 8080),
      auth: u.username ? `${decodeURIComponent(u.username)}:${decodeURIComponent(u.password)}` : null,
      raw: line,
    };
  }
  const parts = line.split(":");
  if (parts.length === 4) {
    return { host: parts[0], port: Number(parts[1]), auth: `${parts[2]}:${parts[3]}`, raw: line };
  }
  return { host: parts[0], port: Number(parts[1] || 8080), auth: null, raw: line };
}

function checkHttpConnect(p, timeoutMs = 10000) {
  return new Promise((resolve) => {
    const start = Date.now();
    const headers = { Host: "hasproxy.com:443" };
    if (p.auth) headers["Proxy-Authorization"] = "Basic " + Buffer.from(p.auth).toString("base64");

    const req = http.request({
      host: p.host,
      port: p.port,
      method: "CONNECT",
      path: "hasproxy.com:443",
      headers,
      timeout: timeoutMs,
    });

    req.on("connect", (res, socket) => {
      if (res.statusCode !== 200) {
        socket.destroy();
        return resolve({ ok: false, raw: p.raw, ms: Date.now() - start, error: `HTTP ${res.statusCode}` });
      }
      const tlsSock = tls.connect({ socket, servername: "hasproxy.com" }, () => {
        tlsSock.write("GET /api/tools/my-ip HTTP/1.1\r\nHost: hasproxy.com\r\nConnection: close\r\n\r\n");
      });
      let chunks = "";
      tlsSock.setTimeout(timeoutMs, () => {
        tlsSock.destroy();
        resolve({ ok: false, raw: p.raw, ms: Date.now() - start, error: "TLS timeout" });
      });
      tlsSock.on("data", (d) => (chunks += d.toString()));
      tlsSock.on("end", () => {
        const body = chunks.split("\r\n\r\n")[1] || "";
        let ip = null;
        try {
          ip = JSON.parse(body).ip;
        } catch {}
        resolve({ ok: Boolean(ip), raw: p.raw, ms: Date.now() - start, ip });
      });
      tlsSock.on("error", (err) => resolve({ ok: false, raw: p.raw, ms: Date.now() - start, error: err.message }));
    });
    req.on("timeout", () => {
      req.destroy();
      resolve({ ok: false, raw: p.raw, ms: Date.now() - start, error: "Timeout" });
    });
    req.on("error", (err) => resolve({ ok: false, raw: p.raw, ms: Date.now() - start, error: err.message }));
    req.end();
  });
}

(async () => {
  const results = await Promise.all(lines.map((l) => checkHttpConnect(parseProxy(l))));
  let live = 0;
  for (const r of results) {
    if (r.ok) live++;
    console.log(`[${r.ok ? "OK  " : "FAIL"}] ${r.raw} -> ${r.ok ? `ip=${r.ip} (${r.ms}ms)` : r.error}`);
  }
  console.log(`\nDone: ${live}/${results.length} proxies live.`);
})();
