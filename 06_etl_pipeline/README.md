# Problem 6: Multi-format ETL Pipeline

**Tier:** 2 — Intermediate-Advanced
**Skills:** generators, `dataclasses`/`TypedDict`, schema validation, error accumulation

---

## Background

You have records coming in as either CSV or JSON. Build a pipeline that reads, validates, transforms, and writes them to the other format — without crashing on bad data.

---

## Requirements

Write `etl.py` that:

1. **Auto-detects** input format from file extension (`.csv` or `.json`)
2. **Reads** records as a generator (don't load everything into memory at once)
3. **Validates** each record against this schema:

   | Field | Type | Rules |
   |-------|------|-------|
   | `id` | int | required, > 0 |
   | `name` | str | required, non-empty, max 100 chars |
   | `email` | str | required, must contain `@` and `.` |
   | `age` | int | required, 0–120 |
   | `score` | float | required, 0.0–100.0 |
   | `active` | bool | required |
   | `joined_date` | str | required, format `YYYY-MM-DD` |

4. **Transforms** field names and types:
   - `id` → `user_id`
   - `name` → `full_name`
   - `joined_date` → `member_since` (keep same format)
   - `score` → rounded to 1 decimal place
   - `active` (bool) → `status` (`"active"` or `"inactive"` string)

5. **Writes** valid transformed records to the opposite format:
   - Input CSV → output `output.json` (pretty-printed array)
   - Input JSON → output `output.csv`

6. **Reports** all validation errors without stopping:
   ```
   Processing complete:
     Valid records:   892
     Invalid records:  8
     Errors written to: validation_errors.txt
   ```
   `validation_errors.txt` format:
   ```
   Row 4: age=-5 is out of range [0, 120]
   Row 7: email "notanemail" is missing '@'
   Row 15: score=105.3 is out of range [0.0, 100.0]
   ```

---

## Constraints

- Use a generator for the read step — `yield` one record at a time
- Define a `Record` dataclass or `TypedDict` for the validated/transformed shape
- No pandas or third-party libraries
- Boolean values in CSV will be the strings `"true"` or `"false"` — coerce them

---

## Sample Data

- `employees.csv` — 900 records, ~8 intentionally invalid
- `employees.json` — same dataset in JSON format

---

## Hints

<details>
<summary>Hint 1 — Generator pipeline</summary>

```python
def read_records(path): ...       # yields raw dicts
def validate(records): ...        # yields (record, errors) tuples
def transform(record): ...        # returns transformed dict
```
Chain them: `for record, errors in validate(read_records(path))`
</details>

<details>
<summary>Hint 2 — Accumulating errors</summary>
Track `(row_number, list_of_error_strings)` in a list. Write them all to `validation_errors.txt` at the end.
</details>
