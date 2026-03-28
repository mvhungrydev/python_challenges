# Python Challenges — Intermediate to Expert

A self-paced problem set for programmers who already know the basics and want to write more idiomatic, production-quality Python. Problems are organized into four tiers of increasing difficulty, with a focus on real-world patterns: file I/O, API integration, async programming, and Python internals.

---

## Who This Is For

- You already know at least one programming language
- You understand Python syntax but want to go deeper
- You want practical problems, not algorithm puzzles

---

## How to Use This Repo

1. Read the `README.md` inside each problem folder — it has the full problem statement, constraints, and optional hints
2. Write your solution before reading any hints
3. After solving, refactor: make it more Pythonic, improve error handling, reduce coupling
4. Move to the next problem when you're satisfied

There is no provided solution code — the goal is the struggle.

---

## Problem Set

### Tier 1 — Intermediate
*Standard library depth, file I/O, OOP patterns*

| # | Problem | Key Skills |
|---|---------|-----------|
| 01 | [CSV Log Analyzer](01_csv_log_analyzer/) | `csv`, `collections.Counter`, `datetime`, file I/O |
| 02 | [Recursive Directory Inventory](02_directory_inventory/) | `pathlib`, `hashlib`, `argparse`, JSON output |
| 03 | [Config File Manager](03_config_manager/) | `configparser`, `json`, OOP, `__getattr__`, type coercion |

### Tier 2 — Intermediate-Advanced
*REST APIs, pagination, caching, data pipelines*

| # | Problem | Key Skills |
|---|---------|-----------|
| 04 | [GitHub Repo Explorer](04_github_explorer/) | `requests`, API pagination, `csv.DictWriter` |
| 05 | [Weather Dashboard CLI](05_weather_dashboard/) | `requests`, TTL file cache, `argparse`, terminal formatting |
| 06 | [Multi-format ETL Pipeline](06_etl_pipeline/) | generators, dataclasses, schema validation, error accumulation |

### Tier 3 — Advanced
*Async I/O, decorators, concurrency primitives*

| # | Problem | Key Skills |
|---|---------|-----------|
| 07 | [Async Multi-API Aggregator](07_async_api_aggregator/) | `asyncio`, `aiohttp`, `gather`, partial failure handling |
| 08 | [Retry + Rate-Limit Decorator Library](08_decorator_library/) | `functools.wraps`, closures, `threading.Lock`, `time.monotonic` |
| 09 | [File Watcher with Event Log](09_file_watcher/) | `pathlib`, `signal`, `RotatingFileHandler`, state diffing |

### Tier 4 — Expert
*Python internals, metaprogramming, low-level protocols*

| # | Problem | Key Skills |
|---|---------|-----------|
| 10 | [Mini HTTP Client](10_mini_http_client/) | Raw `socket`, HTTP/1.1, chunked encoding, connection pooling |
| 11 | [Plugin System with Dynamic Loading](11_plugin_system/) | `importlib`, `pkgutil`, ABCs, `__init_subclass__` |
| 12 | [Async Task Queue with Persistence](12_async_task_queue/) | `asyncio.Queue`, worker pools, atomic file writes, crash recovery |

---

## APIs Used (no key required)

Problems 04, 05, and 07 hit live APIs. All are free and require no registration:

| API | Base URL | Used in |
|-----|----------|---------|
| GitHub REST API | `https://api.github.com` | Problem 04 |
| Open-Meteo | `https://api.open-meteo.com` | Problems 05, 07 |
| Official Joke API | `https://official-joke-api.appspot.com` | Problem 07 |
| Quotable | `https://api.quotable.io` | Problem 07 |

---

## Prerequisites

- Python 3.10+
- Problem 07 requires `aiohttp`: `pip install aiohttp`
- All other problems use the standard library only

---

## Recommended Order

Work through problems sequentially — later problems build on patterns introduced earlier. That said, tiers are independent of each other if you want to jump ahead.

```
01 → 02 → 03 → 04 → 05 → 06 → 07 → 08 → 09 → 10 → 11 → 12
```

---

## Tips

- **Solve first, then refactor.** A working ugly solution is better than a clean unfinished one.
- **Read the constraints.** They're there to push you toward idiomatic patterns, not to be pedantic.
- **Use hints sparingly.** Each problem has collapsible hints inside the README — treat them as a last resort.
- **For API problems:** always handle non-200 responses, timeouts, and malformed JSON — even if the API is reliable. That's the real skill.

---

## License

Problems and sample data are provided for personal learning use. Do whatever you want with your own solutions.
