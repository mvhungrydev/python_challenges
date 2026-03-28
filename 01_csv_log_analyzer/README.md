# Problem 1: CSV Log Analyzer

**Tier:** 1 — Intermediate
**Skills:** `csv`, `collections.Counter`, `datetime`, file I/O

---

## Background

You have a server log file (`logs.csv`) with thousands of entries. Your job is to parse it and produce a human-readable summary report saved to `report.txt`.

---

## Requirements

Write a script `analyze.py` that:

1. Reads `logs.csv` (columns: `timestamp`, `level`, `service`, `message`)
2. Computes:
   - Total log count per level (`INFO`, `WARN`, `ERROR`, `DEBUG`)
   - Which **service** produced the most errors
   - Which **hour of the day** (0–23) had the most log entries overall
   - The **5 most common error messages** (exact `message` text, `level == ERROR` only)
3. Writes a formatted `report.txt` with all findings
4. Prints a one-line summary to stdout: `"Report written to report.txt (N entries processed)"`

---

## Constraints

- Use only the standard library (`csv`, `collections`, `datetime`) — no pandas
- Handle malformed rows gracefully (skip and count them separately)
- The report file must be overwritten each run, not appended

---

## Expected `report.txt` format

```
=== Log Analysis Report ===
Generated: 2026-03-26 10:00:00
Total entries: 4998
Malformed rows skipped: 2

--- Counts by Level ---
INFO    : 2416
WARN    :  637
ERROR   :  774
DEBUG   : 1171

--- Busiest Hour ---
Hour 1 had 263 entries

--- Top Error-Producing Service ---
auth-service: 275 errors

--- Top 5 Error Messages ---
1. (113x) Unhandled exception in request handler
2. (112x) Max retries exceeded
3. (106x) SSL certificate validation failed
4.  (96x) Connection timeout to database
5.  (91x) Out of memory error
```

---

## Hints (read only if stuck)

<details>
<summary>Hint 1</summary>
Use `csv.DictReader` so you access columns by name, not index.
</details>

<details>
<summary>Hint 2</summary>

```python
from datetime import datetime
datetime.strptime(row['timestamp'], '%Y-%m-%d %H:%M:%S').hour
```

Or if you used `import datetime`:
```python
datetime.datetime.strptime(row['timestamp'], '%Y-%m-%d %H:%M:%S').hour
```
</details>

<details>
<summary>Hint 3</summary>
`collections.Counter` has a `.most_common(n)` method.
</details>

---

## Sample Data

See `logs.csv` — 5 000 rows of simulated server logs.
