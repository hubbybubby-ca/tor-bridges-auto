#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
from datetime import datetime, timezone
from urllib.parse import quote
from urllib.request import Request, urlopen

URL = "https://raw.githack.com/igareck/vpn-configs-for-russia/main/TOR-BRIDGES/TOR_BRIDGES_TOP100.txt"
OUT_FILE = "tor_bridges_uri.txt"

def fetch(url: str) -> str:
    req = Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8", errors="replace")

def encode_value(value: str) -> str:
    return quote(value, safe="-_.")

def bridge_to_uri(line: str):
    line = line.strip()
    if not line or line.startswith("#"):
        return None

    parts = line.split()
    if len(parts) < 2:
        return None

    first = parts[0].lower()
    if first in ("obfs4", "webtunnel", "snowflake", "meek", "obfs3", "scramblesuit"):
        transport = first
        rest = parts[1:]
    else:
        transport = ""
        rest = parts

    if len(rest) < 2:
        return None

    addr = rest[0]
    fingerprint = rest[1]
    params = rest[2:]

    if ":" not in addr:
        return None

    query_pairs = []
    for p in params:
        if "=" in p:
            k, v = p.split("=", 1)
            query_pairs.append(f"{k}={encode_value(v)}")

    query = "&".join(query_pairs)

    if transport:
        base = f"tor://{transport}@{addr}/{fingerprint}"
    else:
        base = f"tor://@{addr}/{fingerprint}"

    if query:
        base += "?" + query

    return base

def main():
    print(f"[*] Скачиваю: {URL}", file=sys.stderr)
    text = fetch(URL)

    uris = []
    for line in text.splitlines():
        uri = bridge_to_uri(line)
        if uri:
            uris.append(uri)

    print(f"[*] Найдено мостов: {len(uris)}", file=sys.stderr)

    now = datetime.now(timezone.utc).strftime("%Y-%m-%d / %H:%M (UTC)")

    with open(OUT_FILE, "w", encoding="utf-8") as f:
        # Метаданные подписки
        f.write("# profile-title: 🧅 TOR BRIDGES URI 🧅\n")
        f.write("# profile-update-interval: 6\n")
        f.write(f"# Date/Time: {now}\n")
        f.write(f"# Количество: {len(uris)}\n")
        f.write("#\n\n")

        for u in uris:
            f.write(u + "\n")

    print(f"[*] Сохранено в: {OUT_FILE}", file=sys.stderr)

if __name__ == "__main__":
    main()
