# 🧅 Tor Bridges Auto (tor:// URI)

[🇷🇺 Русский](#rus) | [🇬🇧 English](#eng)

---

<a id="rus"></a>

## 🇷🇺 Русский

### О репозитории

**Этот репозиторий — не источник мостов.**  
Он автоматически скачивает публичные списки мостов Tor из репозитория **[igareck/vpn-configs-for-russia](https://github.com/igareck/vpn-configs-for-russia)**, конвертирует каждую строку в формат URI `tor://` и публикует готовые файлы для импорта в клиенты, поддерживающие эту схему (например, **V4War**).

Вся заслуга по сбору, проверке и тестированию исходных мостов принадлежит автору **[igareck](https://github.com/igareck)**. Данный репозиторий не претендует на авторство исходных списков.

---

### Откуда берутся мосты

Исходные файлы находятся в разделе **[TOR-BRIDGES](https://github.com/igareck/vpn-configs-for-russia/tree/main/TOR-BRIDGES)** репозитория **[igareck/vpn-configs-for-russia](https://github.com/igareck/vpn-configs-for-russia)**:

| Исходный файл | Что содержит |
|---|---|
| `TOR_BRIDGES_TOP100.txt` | Лучшие 100 мостов (микс типов) |
| `TOR_BRIDGES_OBFS4.txt` | Только мосты типа `obfs4` |
| `TOR_BRIDGES_VANILLA.txt` | Только vanilla-мосты (обычные) |
| `TOR_BRIDGES_WEBTUNNEL.txt` | Только мосты типа `webtunnel` |

Скрипт использует прокси **raw.githack.com** для доступа к исходным файлам:

```text
https://raw.githack.com/igareck/vpn-configs-for-russia/main/TOR-BRIDGES/
```

💡 В исходном репозитории мосты проходят автоматические проверки каждые 4 часа (задержка, скорость, доступность). Поэтому важно брать именно актуальные файлы оттуда.

---

Что делает этот репозиторий

1. Каждые 6 часов (по UTC) GitHub Actions запускает Python-скрипт convert_bridges.py.
2. Скрипт скачивает четыре исходных .txt-файла от igareck.
3. Каждая строка моста преобразуется в URI-схему tor://.

Правила конвертации

obfs4:

```text
obfs4 185.177.207.149:8443 69E9E63C529D8A48D7AD9F7828C02973C4C80042 cert=Ww+My19m46C3iGCKmc9NYd5cjrsDVmJCEzwr0jnrsdsE4w0kj4dPBSzz4vSu276P0sOJHQ iat-mode=0
```

↓

```text
tor://obfs4@185.177.207.149:8443/69E9E63C529D8A48D7AD9F7828C02973C4C80042?cert=Ww%2BMy19m46C3iGCKmc9NYd5cjrsDVmJCEzwr0jnrsdsE4w0kj4dPBSzz4vSu276P0sOJHQ&iat-mode=0
```

vanilla:

```text
109.105.109.163:29001 4C331FA9B3D1D6D8FB0D8FBBF0C259C360D97E6A
```

↓

```text
tor://@109.105.109.163:29001/4C331FA9B3D1D6D8FB0D8FBBF0C259C360D97E6A
```

webtunnel (включая IPv6):

```text
webtunnel [2001:db8:12ff:2d55:9130:36a7:c49b:d1f4]:443 933C998EC827D1C17CC93D1292BBC41735867CF8 url=https://x7t2qctb.xoomlia.com/qzxrtfmu/ ver=0.0.3
```

↓

```text
tor://webtunnel@[2001:db8:12ff:2d55:9130:36a7:c49b:d1f4]:443/933C998EC827D1C17CC93D1292BBC41735867CF8?url=https%3A%2F%2Fx7t2qctb.xoomlia.com%2Fqzxrtfmu%2F&ver=0.0.3
```

4. Значения параметров URL-кодируются:
   · + → %2B
   · / → %2F
   · : → %3A
   · = → %3D
   · & остаётся разделителем параметров
5. В начало каждого выходного файла добавляется заголовок с метаданными:
   ```text
   # profile-title: 🧅 TOR_BRIDGES_... → tor:// 🧅
   # profile-update-interval: 6
   # Date/Time: YYYY-MM-DD / HH:MM (UTC)
   # Количество: N
   ```
6. Готовые файлы коммитятся обратно в репозиторий.

---

### Готовые файлы (ссылки для подписок)

После успешного запуска в корне репозитория появляются файлы:

| Файл | Описание | Raw-ссылка |
|---|---|---|
| `tor_bridges_top100_uri.txt` | ТОП-100 мостов в `tor://` | [raw](https://raw.githubusercontent.com/hubbybubby-ca/tor-bridges-auto/main/tor_bridges_top100_uri.txt) |
| `tor_bridges_obfs4_uri.txt` | Только obfs4 | [raw](https://raw.githubusercontent.com/hubbybubby-ca/tor-bridges-auto/main/tor_bridges_obfs4_uri.txt) |
| `tor_bridges_vanilla_uri.txt` | Только vanilla | [raw](https://raw.githubusercontent.com/hubbybubby-ca/tor-bridges-auto/main/tor_bridges_vanilla_uri.txt) |
| `tor_bridges_webtunnel_uri.txt` | Только webtunnel | [raw](https://raw.githubusercontent.com/hubbybubby-ca/tor-bridges-auto/main/tor_bridges_webtunnel_uri.txt) |

---

Как пользоваться

1. Откройте нужный файл из таблицы выше (или нажмите Raw).
2. Скопируйте строку tor://....
3. Вставьте её в клиент (например, V4War) в поле URI / параметры плагина.
4. Для автоматического обновления используйте Raw-ссылку как адрес подписки, если клиент это поддерживает.
5. Обновление файлов происходит автоматически каждые 6 часов.

---

Структура репозитория

```text
.
├── .github/
│   └── workflows/
│       └── update-bridges.yml   # Автозапуск каждые 6 часов
├── convert_bridges.py           # Скрипт скачивания и конвертации
├── README.md                    # Этот файл
└── tor_bridges_*_uri.txt        # Генерируемые файлы
```

---

Ограничения и замечания

· Формат tor:// — не официальный стандарт Tor. Это соглашение, используемое некоторыми клиентами (в частности, V4War).
· Скрипт не проверяет работоспособность мостов — за это отвечает исходный репозиторий igareck.
· Если исходный файл временно недоступен (сеть, блокировка), скрипт пропустит его и продолжит работу с остальными.
· GitHub Actions запускается по расписанию 0 */6 * * * (00:00, 06:00, 12:00, 18:00 UTC).
· raw.githack.com может кэшировать файлы. Если данные кажутся устаревшими — попробуйте позже или используйте другой прокси/зеркало.

---

Благодарности

· - **[igareck](https://github.com/igareck)** — за сбор, проверку и публикацию мостов Tor, работающих в РФ. — за сбор, проверку и публикацию мостов Tor, работающих в РФ.
· Сообществу Tor Project — за сами мосты и протокол.
· Всем, кто тестирует и сообщает о проблемах.

---

Отказ от ответственности

Этот репозиторий предоставляется «как есть», без каких-либо гарантий.
Исходные данные принадлежат их автору (**[igareck](https://github.com/igareck)**).
Используйте на свой страх и риск и соблюдайте законодательство вашей страны.

---

<a id="eng"></a>

## 🇬🇧 English

About

This repository is not the source of the bridges.
It automatically downloads public Tor bridge lists from igareck/vpn-configs-for-russia, converts each bridge line into the tor:// URI scheme, and publishes ready-to-use files for clients that support this format (e.g. V4War).

All credit for collecting, testing, and maintaining the original bridge lists belongs to igareck. This repository does not claim ownership of the source data.

---

Source of the bridges

The source files live in the **[TOR-BRIDGES](https://github.com/igareck/vpn-configs-for-russia/tree/main/TOR-BRIDGES)** directory of **[igareck/vpn-configs-for-russia](https://github.com/igareck/vpn-configs-for-russia)**:

Source file Contents
TOR_BRIDGES_TOP100.txt Top 100 bridges (mixed types)
TOR_BRIDGES_OBFS4.txt obfs4 bridges only
TOR_BRIDGES_VANILLA.txt Vanilla (plain) bridges only
TOR_BRIDGES_WEBTUNNEL.txt webtunnel bridges only

The script fetches the files through the raw.githack.com proxy:

```text
https://raw.githack.com/igareck/vpn-configs-for-russia/main/TOR-BRIDGES/
```

💡 The upstream repository re-tests bridges every 6 hours (latency, speed, reachability). Always use fresh data.

---

What this repository does

1. Every 6 hours (UTC), GitHub Actions runs the Python script convert_bridges.py.
2. The script downloads the four source .txt files from igareck.
3. Each bridge line is converted into a tor:// URI.

Conversion rules

obfs4:

```text
obfs4 185.177.207.149:8443 69E9E63C529D8A48D7AD9F7828C02973C4C80042 cert=Ww+My19m46C3iGCKmc9NYd5cjrsDVmJCEzwr0jnrsdsE4w0kj4dPBSzz4vSu276P0sOJHQ iat-mode=0
```

↓

```text
tor://obfs4@185.177.207.149:8443/69E9E63C529D8A48D7AD9F7828C02973C4C80042?cert=Ww%2BMy19m46C3iGCKmc9NYd5cjrsDVmJCEzwr0jnrsdsE4w0kj4dPBSzz4vSu276P0sOJHQ&iat-mode=0
```

vanilla:

```text
109.105.109.163:29001 4C331FA9B3D1D6D8FB0D8FBBF0C259C360D97E6A
```

↓

```text
tor://@109.105.109.163:29001/4C331FA9B3D1D6D8FB0D8FBBF0C259C360D97E6A
```

webtunnel (including IPv6):

```text
webtunnel [2001:db8:12ff:2d55:9130:36a7:c49b:d1f4]:443 933C998EC827D1C17CC93D1292BBC41735867CF8 url=https://x7t2qctb.xoomlia.com/qzxrtfmu/ ver=0.0.3
```

↓

```text
tor://webtunnel@[2001:db8:12ff:2d55:9130:36a7:c49b:d1f4]:443/933C998EC827D1C17CC93D1292BBC41735867CF8?url=https%3A%2F%2Fx7t2qctb.xoomlia.com%2Fqzxrtfmu%2F&ver=0.0.3
```

4. Parameter values are URL-encoded:
   · + → %2B
   · / → %2F
   · : → %3A
   · = → %3D
   · & remains as a parameter separator
5. Each output file starts with a metadata header:
   ```text
   # profile-title: 🧅 TOR_BRIDGES_... → tor:// 🧅
   # profile-update-interval: 6
   # Date/Time: YYYY-MM-DD / HH:MM (UTC)
   # Количество: N
   ```
6. The generated files are committed back to the repository.

---

### Generated files (subscription links)

After a successful run, the following files appear in the repository root:

| File | Description | Raw link |
|---|---|---|
| `tor_bridges_top100_uri.txt` | Top 100 bridges as `tor://` | [raw](https://raw.githubusercontent.com/hubbybubby-ca/tor-bridges-auto/main/tor_bridges_top100_uri.txt) |
| `tor_bridges_obfs4_uri.txt` | obfs4 only | [raw](https://raw.githubusercontent.com/hubbybubby-ca/tor-bridges-auto/main/tor_bridges_obfs4_uri.txt) |
| `tor_bridges_vanilla_uri.txt` | vanilla only | [raw](https://raw.githubusercontent.com/hubbybubby-ca/tor-bridges-auto/main/tor_bridges_vanilla_uri.txt) |
| `tor_bridges_webtunnel_uri.txt` | webtunnel only | [raw](https://raw.githubusercontent.com/hubbybubby-ca/tor-bridges-auto/main/tor_bridges_webtunnel_uri.txt) |

---

Usage

1. Open the desired file from the table above (or click Raw).
2. Copy a tor://... line.
3. Paste it into your client (e.g. V4War) in the URI / plugin parameters field.
4. For automatic updates, use the Raw link as a subscription URL if the client supports it.
5. Files are refreshed automatically every 6 hours.

---

Repository structure

```text
.
├── .github/
│   └── workflows/
│       └── update-bridges.yml   # Scheduled every 6 hours
├── convert_bridges.py           # Download & convert script
├── README.md                    # This file
└── tor_bridges_*_uri.txt        # Generated files
```

---

Limitations & notes

· The tor:// scheme is not an official Tor standard. It is a convention used by some clients (notably V4War).
· The script does not test bridge reachability — that is handled by the upstream igareck repository.
· If a source file is temporarily unavailable, the script skips it and continues with the rest.
· GitHub Actions schedule: 0 */6 * * * (00:00, 06:00, 12:00, 18:00 UTC).
· raw.githack.com may cache files. If the data looks stale, try again later or use another proxy/mirror.

---

Credits

· - **[igareck](https://github.com/igareck)** — за сбор, проверку и публикацию мостов Tor, работающих в РФ. — for collecting, testing, and publishing Tor bridges that work in Russia.
· The Tor Project community — for the bridges and the protocol.
· Everyone who tests and reports issues.

---

Disclaimer

This repository is provided “as is”, without any warranties.
The source data belongs to its author - (**[igareck](https://github.com/igareck)**).
Use at your own risk and comply with the laws of your country.
