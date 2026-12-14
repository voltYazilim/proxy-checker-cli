# Proxy Checker CLI (HTTP/HTTPS & SOCKS5 Toplu Proxy Kontrol Aracı)

[English Documentation (README.md)](./README.md)

**HTTP(S)** ve **SOCKS5** proxy listelerinizi toplu olarak test eden, çıkış IP adresini ve gecikme süresini (ms) ölçen hafif Python & Node.js komut satırı aracı.

> **Kurulum yapmadan tarayıcıdan kontrol etmek ister misiniz?** Ücretsiz web sürümünü deneyin (tek seferde 200 proxy): **[HasProxy Ücretsiz Online Proxy Kontrol Aracı](https://hasproxy.com/tr/tools/proxy-checker)**

## Özellikler

- `http://user:pass@host:port`, `socks5://user:pass@host:port`, `host:port:user:pass` ve `host:port` formatlarını destekler
- Paralel (eşzamanlı) hızlı test ve ayarlanabilir zaman aşımı
- Gerçek çıkış IP adresi ve milisaniye (ms) hız raporu
- Çalışan proxy'leri ayrı dosyaya (`--out working.txt`) veya JSON formatında dışa aktarma

## Hızlı Başlangıç

### Python (HTTP, HTTPS & SOCKS5)

```bash
# SOCKS5 desteği için:
pip install "requests[socks]"

python check_proxies.py proxies.example.txt --concurrency 20 --timeout 10 --out working.txt
```

### Node.js (Sıfır Bağımlılık, Node 18+)

```bash
node check-proxies.mjs proxies.example.txt
```

## Ücretsiz Online Proxy Araçları

- [Toplu Proxy Kontrol](https://hasproxy.com/tr/tools/proxy-checker)
- [Proxy Hız Testi](https://hasproxy.com/tr/tools/proxy-speed-test)
- [IP Rotasyon Testi](https://hasproxy.com/tr/tools/rotation-test)
- [HTTP Header Sızıntı Kontrolü](https://hasproxy.com/tr/tools/header-checker)
- [IP Sorgulama](https://hasproxy.com/tr/tools/ip-lookup)

## Temiz Residential Proxy mi Arıyorsunuz?

**[HasProxy](https://hasproxy.com/tr)** — 195+ ülkede süresi dolmayan GB paketleri (**$1/GB**'dan başlayan fiyatlarla), HTTP(S) & SOCKS5, dönen & sabit oturumlar, kart ve kripto (USDT) ile anında teslimat.
