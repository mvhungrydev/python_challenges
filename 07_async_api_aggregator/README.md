# Problem 7: Async Multi-API Aggregator

**Tier:** 3 — Advanced
**Skills:** `asyncio`, `aiohttp`, `asyncio.gather`, partial failure handling, file I/O

---

## Background

You need to pull data from multiple independent APIs at the same time and merge the results into one report. Sequential fetching is too slow — use `asyncio` to fire all requests concurrently.

**Install required:** `pip install aiohttp`

---

## Requirements

Write `aggregator.py` that:

1. Fetches data from **all 3 APIs concurrently** using `asyncio.gather`:

   | API | URL | What to extract |
   |-----|-----|-----------------|
   | Joke | `https://official-joke-api.appspot.com/jokes/random/5` | List of `{setup, punchline}` |
   | Weather | `https://api.open-meteo.com/v1/forecast?latitude=48.8566&longitude=2.3522&current_weather=true` | `temperature`, `windspeed`, `weathercode` |
   | Quote | `https://api.quotable.io/quotes/random?limit=3` | List of `{content, author}` |

2. Handles **individual API failures gracefully**:
   - If one API fails (timeout, 4xx, 5xx, JSON decode error), log the error and continue
   - The report must still be written with whatever data was successfully fetched
   - Use `return_exceptions=True` in `asyncio.gather`

3. Writes a `report.json` file:
   ```json
   {
     "generated_at": "2026-03-26T10:00:00",
     "sources": {
       "jokes": {
         "status": "ok",
         "data": [{"setup": "...", "punchline": "..."}]
       },
       "weather": {
         "status": "error",
         "error": "Connection timeout"
       },
       "quotes": {
         "status": "ok",
         "data": [{"content": "...", "author": "..."}]
       }
     }
   }
   ```

4. Prints a summary to stdout:
   ```
   Aggregation complete: 2/3 sources succeeded → report.json
   ```

5. Enforces a **5-second timeout** per individual request

---

## Constraints

- Must use `async`/`await` throughout — no synchronous `requests` calls
- A failure in one fetch must NOT cancel the others
- Use `aiohttp.ClientTimeout` for per-request timeouts
- All file I/O can be synchronous (only the HTTP calls need to be async)

---

## Stretch Goals (optional)

- Add a `--retries N` flag that retries failed requests up to N times with exponential backoff
- Add a 4th API of your choice

---

## Hints

<details>
<summary>Hint 1 — Basic async structure</summary>

```python
async def fetch_jokes(session): ...
async def fetch_weather(session): ...
async def fetch_quotes(session): ...

async def main():
    async with aiohttp.ClientSession() as session:
        results = await asyncio.gather(
            fetch_jokes(session),
            fetch_weather(session),
            fetch_quotes(session),
            return_exceptions=True
        )
```
</details>

<details>
<summary>Hint 2 — Timeout</summary>

```python
timeout = aiohttp.ClientTimeout(total=5)
async with aiohttp.ClientSession(timeout=timeout) as session:
```
</details>

<details>
<summary>Hint 3 — Checking for exceptions</summary>
After `gather`, each element of `results` is either the return value of your coroutine OR an `Exception` instance. Use `isinstance(result, Exception)` to tell them apart.
</details>
