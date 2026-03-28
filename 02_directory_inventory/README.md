# Problem 2: Recursive Directory Inventory

**Tier:** 1 — Intermediate
**Skills:** `pathlib`, `hashlib`, `argparse`, `json`, recursion

---

## Background

You need a tool that audits a directory and produces a machine-readable inventory of every file inside it — useful for detecting changes, duplicates, or unauthorized modifications.

---

## Requirements

Write a script `inventory.py` that:

1. Accepts a directory path as a positional argument
2. Recursively walks the directory and for each file records:
   - `path` — relative path from the root dir
   - `size_bytes` — file size
   - `extension` — file extension (e.g. `.py`, `.txt`, or `""` if none)
   - `md5` — MD5 hex digest of the file contents
   - `modified` — last modified timestamp as ISO 8601 string
3. Accepts an optional `--exclude` flag (repeatable) for glob patterns to skip:
   ```
   python inventory.py sample_dir --exclude "*.log" --exclude "__pycache__"
   ```
4. Writes output to `inventory.json` (array of file objects, sorted by path)
5. Prints a summary: `"Inventoried N files, M excluded, total X bytes"`

---

## Constraints

- Use `pathlib.Path` throughout — no `os.path`
- Use `hashlib.md5` for checksums
- Excluded patterns use `fnmatch` matching against the filename (not full path)
- Files that can't be read (permission error) should be logged to stderr and skipped

---

## Expected `inventory.json` structure

```json
[
  {
    "path": "src/auth/login.py",
    "size_bytes": 1024,
    "extension": ".py",
    "md5": "d41d8cd98f00b204e9800998ecf8427e",
    "modified": "2026-03-01T10:30:00"
  },
  ...
]
```

---

## Hints

<details>
<summary>Hint 1</summary>
`Path.rglob('*')` gives you all files recursively. Filter with `.is_file()`.
</details>

<details>
<summary>Hint 2</summary>
`import fnmatch; fnmatch.fnmatch(filename, pattern)` for glob matching.
</details>

<details>
<summary>Hint 3</summary>
Read file in chunks when computing MD5 to avoid loading large files into memory:
`while chunk := f.read(8192):`
</details>

---

## Sample Data

Use the `sample_dir/` directory provided. It contains a realistic nested project structure with various file types.
