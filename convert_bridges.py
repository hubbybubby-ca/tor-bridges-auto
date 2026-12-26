#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
from datetime import datetime, timezone
from urllib.parse import quote
from urllib.request import Request, urlopen

BASE = "https://raw.githack.com/igareck/vpn-configs-for-russia/main/TOR-BRIDGES/"

# Имя_файла_источника: (Имя_выходного_файла, транспорт_по_умолчанию)
# None — определять транспорт по префиксу строки
FILES = {
    "TOR_BRIDGES_TOP100.txt": ("tor_bridges_top100_uri.txt", None),
    "TOR_BRIDGES_OBFS4.txt": ("tor_bridges_obfs4_uri.txt", "obfs4"),
    "TOR_BRIDGES_VANILLA.txt": ("tor_bridges_vanilla_uri.txt", ""),
    "TOR_BRIDGES_WEBTUNNEL.txt": ("tor_bridges_webtunnel_uri.txt", "webtunnel"),
}

KNOWN_TRANSPORTS = ("obfs4", "webtunnel", "snowflake", "meek", "obfs3", "scramblesuit")

def fetch(url: str) -> str:
    req = Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8", errors="replace")

def encode_value(value: str) -> str:
    return quote(value, safe="-_.")

def bridge_to_uri(line: str, default_transport=None):
    line = line.strip()
    if not line or line.startswith("#"):
        return None

    parts = line.split()
    if len(parts) < 2:
        return None

    first = parts[0].lower()
    if first in KNOWN_TRANSPORTS:
        transport = first
        rest = parts[1:]
    else:
        transport = default_transport if default_transport is not None else ""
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

def convert_file(src_name: str, out_name: str, default_transport=None):
    url = BASE + src_name
    print(f"[*] Скачиваю: {url}", file=sys.stderr)
    try:
        text = fetch(url)
    except Exception as e:
        print(f"[!] Ошибка скачивания {src_name}: {e}", file=sys.stderr)
        return 0

    uris = []
    for line in text.splitlines():
        uri = bridge_to_uri(line, default_transport)
        if uri:
            uris.append(uri)

    if not uris:
        print(f"[!] Нет мостов в {src_name}", file=sys.stderr)
        return 0

    now = datetime.now(timezone.utc).strftime("%Y-%m-%d / %H:%M (UTC)")

    with open(out_name, "w", encoding="utf-8") as f:
        f.write(f"# profile-title: 🧅 {src_name} → tor:// 🧅\n")
        f.write("# profile-update-interval: 6\n")
        f.write(f"# Date/Time: {now}\n")
        f.write(f"# Количество: {len(uris)}\n")
        f.write("#\n\n")
        for u in uris:
            f.write(u + "\n")

    print(f"[*] Сохранено: {out_name} ({len(uris)} мостов)", file=sys.stderr)
    return len(uris)

def main():
    total = 0
    for src, (out, default_transport) in FILES.items():
        total += convert_file(src, out, default_transport)
    print(f"[*] Всего обработано мостов: {total}", file=sys.stderr)

if __name__ == "__main__":
    main()
