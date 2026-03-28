# Problem 5: Weather Dashboard CLI

**Tier:** 2 — Intermediate-Advanced
**Skills:** `requests`, file-based TTL cache, `argparse`, formatted terminal output

---

## Background

Build a weather CLI that fetches a 7-day forecast and displays it as a formatted table. To avoid hammering the API on repeated runs, implement a file-based cache that expires after 10 minutes.

**API:** Open-Meteo — `https://api.open-meteo.com/v1/forecast`
**No API key required.**

---

## Requirements

Write a script `weather.py` that:

1. Accepts a location by latitude/longitude:
   ```
   python weather.py --lat 40.7128 --lon -74.0060 --city "New York"
   ```
2. Fetches a 7-day daily forecast with:
   - Max and min temperature (°C)
   - Precipitation sum (mm)
   - Wind speed max (km/h)
   - Weather condition code
3. **Caches** the API response to `weather_cache.json`:
   - On hit (cache exists and is < 10 min old): use cached data, print `"[cache hit]"`
   - On miss/expired: fetch fresh data, update the cache file
4. Displays output as a formatted table:
   ```
   Weather for New York (40.7128, -74.0060)
   [cache hit] Last fetched: 2026-03-26 10:02:31

   Date         Max°C  Min°C  Rain(mm)  Wind(km/h)  Condition
   -----------  -----  -----  --------  ----------  ---------
   2026-03-26    14.2    7.8       0.0        22.5  Partly cloudy
   2026-03-27    11.5    5.2       3.4        31.0  Rainy
   ...
   ```
5. Supports `--units imperial` to display °F and mph instead

---

## API Request

```
GET https://api.open-meteo.com/v1/forecast
  ?latitude=40.7128
  &longitude=-74.0060
  &daily=temperature_2m_max,temperature_2m_min,precipitation_sum,windspeed_10m_max,weathercode
  &timezone=auto
```

---

## WMO Weather Codes (subset)

| Code | Description |
|------|-------------|
| 0 | Clear sky |
| 1–3 | Mainly clear / Partly cloudy / Overcast |
| 45, 48 | Fog |
| 51–57 | Drizzle |
| 61–67 | Rain |
| 71–77 | Snow |
| 80–82 | Rain showers |
| 95 | Thunderstorm |

Map codes to human-readable strings. Unmapped codes → `"Unknown (code N)"`.

---

## Cache File Format

```json
{
  "fetched_at": "2026-03-26T10:02:31",
  "params": {"lat": 40.7128, "lon": -74.0060},
  "data": { ...raw API response... }
}
```

---

## Hints

<details>
<summary>Hint 1 — Cache expiry</summary>
`datetime.fromisoformat(cache['fetched_at'])` gives you the stored time. Compare with `datetime.now()`.
</details>

<details>
<summary>Hint 2 — Table formatting</summary>
`str.ljust()` / `str.rjust()` for manual alignment, or use `f"{value:<10}"` format specifiers. No third-party libs needed.
</details>

<details>
<summary>Hint 3 — Conversion</summary>
°C to °F: `(c * 9/5) + 32`. km/h to mph: `km * 0.621371`.
</details>
