# Problem 8: Retry + Rate-Limit Decorator Library

**Tier:** 3 — Advanced
**Skills:** `functools.wraps`, closures, `time.monotonic`, decorator factories, thread safety

---

## Background

Build a reusable decorator toolkit that can be applied to any function. These patterns show up constantly in production Python code.

---

## Requirements

Create `decorators.py` with three decorator factories:

---

### 1. `@retry(times=3, exceptions=(Exception,), backoff=1.0)`

Retries the decorated function up to `times` times if it raises any of the given `exceptions`.

- Waits `backoff * attempt` seconds between retries (linear backoff)
- If all retries fail, re-raises the last exception
- Logs each retry attempt to stderr: `"[retry] attempt 2/3 after ValueError: bad input"`

```python
@retry(times=3, exceptions=(ValueError, ConnectionError), backoff=0.5)
def unstable_fetch(url):
    ...
```

---

### 2. `@rate_limit(calls=5, period=1.0)`

Limits the decorated function to at most `calls` invocations per `period` seconds.

- If the limit is exceeded, **block** (sleep) until the next window opens — don't raise
- Thread-safe: use `threading.Lock`
- Works correctly across multiple calls in a tight loop

```python
@rate_limit(calls=5, period=1.0)
def call_api(endpoint):
    ...
```

---

### 3. `@cache_result(ttl=60)`

Caches the return value keyed by the function's arguments for `ttl` seconds.

- Uses an in-memory dict (not `functools.lru_cache`)
- Cache is per-function (not global)
- After TTL expires, the next call recomputes and refreshes the cache entry
- Must handle unhashable arguments gracefully (skip caching, just call through)

```python
@cache_result(ttl=30)
def fetch_user(user_id: int):
    ...
```

---

## Testing

Also write `test_decorators.py` (no test framework needed — plain assertions) that verifies:

1. `@retry`: a function that fails twice then succeeds returns the correct value; a function that always fails raises after `times` attempts
2. `@rate_limit`: calling a function 10 times rapidly takes at least `period` seconds total when limit is 5/1s
3. `@cache_result`: two calls with the same arg return the same value without calling the underlying function twice; after TTL the function is called again

---

## Constraints

- `functools.wraps` must be applied so `__name__` and `__doc__` are preserved
- No third-party libraries
- Decorators must be composable (stacking two decorators on one function must work)

---

## Hints

<details>
<summary>Hint 1 — Decorator factory pattern</summary>

```python
def retry(times=3, exceptions=(Exception,), backoff=1.0):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            ...
        return wrapper
    return decorator
```
</details>

<details>
<summary>Hint 2 — Rate limit sliding window</summary>
Keep a `deque` of timestamps of recent calls. On each call, pop timestamps older than `period`. If `len(deque) >= calls`, sleep until the oldest entry is old enough to drop.
</details>

<details>
<summary>Hint 3 — Cache key</summary>
`key = (args, tuple(sorted(kwargs.items())))` — but wrap in `try/except TypeError` for unhashable types.
</details>
