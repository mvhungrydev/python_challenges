# Problem 3: Config File Manager

**Tier:** 1 — Intermediate
**Skills:** `configparser`, `json`, OOP, `__getattr__`, type coercion

---

## Background

Applications often need to read config from different formats. Build a `ConfigManager` class that unifies access to both `.json` and `.ini` config files behind a single interface.

---

## Requirements

Build `config_manager.py` containing a `ConfigManager` class that:

### Loading
- `ConfigManager.from_file(path)` — class method, auto-detects format by extension
- Raises `ValueError` for unsupported formats
- Raises `FileNotFoundError` if the file doesn't exist

### Reading
- `config.get(key, default=None)` — supports dot-notation for nested access
  - `config.get("database.host")` → `"localhost"`
  - `config.get("database.port")` → `5432` (int, not string)
  - `config.get("missing.key", default="fallback")` → `"fallback"`
- Type coercion: strings that look like ints, floats, or booleans should be returned as the native Python type

### Writing
- `config.set(key, value)` — supports dot-notation for nested keys
- `config.save(path=None)` — saves back to the original file (or a new path)
  - JSON files save as pretty-printed JSON
  - INI files save in proper INI format

### Merging
- `config.merge(other: ConfigManager)` — merges another config in, with `other` values taking precedence on conflict

---

## Constraints

- No third-party libraries
- The class must work identically regardless of whether the source was JSON or INI
- INI files have no nesting deeper than `[section] → key`; treat `section.key` as the dot-notation path

---

## Type Coercion Rules

| String value | Python type |
|---|---|
| `"42"` | `int(42)` |
| `"3.14"` | `float(3.14)` |
| `"true"` / `"false"` | `bool` |
| `"null"` / `"none"` | `None` |
| anything else | `str` |

---

## Hints

<details>
<summary>Hint 1</summary>
Store everything internally as a plain nested dict. Both JSON and INI parsers can populate it on load.
</details>

<details>
<summary>Hint 2</summary>
For dot-notation: `key.split('.')` gives you the path. Walk the dict with a loop, returning `default` if any step is missing.
</details>

<details>
<summary>Hint 3</summary>
For `configparser`, every value is a string — apply your coerce function to each value at load time.
</details>

---

## Sample Files

- `app_config.json` — nested JSON config
- `app_config.ini` — equivalent INI config

Both files represent the same logical configuration so you can test that both produce identical results from `config.get(...)`.
