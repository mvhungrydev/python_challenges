# Problem 9: File Watcher with Event Log

**Tier:** 3 — Advanced
**Skills:** `pathlib`, `signal`, `logging.handlers`, polling, state diffing, graceful shutdown

---

## Background

Build a directory watcher that detects file system changes by polling (comparing snapshots). No third-party libraries like `watchdog` — implement it from scratch using standard-library tools.

---

## Requirements

Write `watcher.py` that:

1. Accepts a directory path and poll interval:
   ```
   python watcher.py watch_dir --interval 2 --log watcher.log
   ```

2. Every `interval` seconds, takes a **snapshot** of the directory:
   - For each file: `{path: (mtime, size)}` — relative paths
   - Compare with the previous snapshot to detect:
     - `CREATED` — new file appeared
     - `MODIFIED` — mtime or size changed
     - `DELETED` — file no longer exists

3. Logs every event to a **rotating log file** (max 1 MB, keep 3 backups):
   ```
   2026-03-26 10:05:02 [CREATED ] notes.txt (512 bytes)
   2026-03-26 10:05:04 [MODIFIED] config.json (1024 → 1088 bytes)
   2026-03-26 10:05:06 [DELETED ] temp.log
   ```

4. Also prints events to stdout in real time

5. Handles `CTRL+C` (SIGINT) gracefully:
   - Stops polling
   - Prints `"Watcher stopped. N events logged to watcher.log"`
   - Does NOT print a Python traceback

6. Handles directories being created/deleted inside the watched dir (don't crash)

---

## Constraints

- Use `logging.handlers.RotatingFileHandler` for the log file
- No `watchdog` or any third-party library
- The initial snapshot on startup should NOT generate `CREATED` events (it's the baseline)
- Watcher must work even if the watched directory is empty at startup

---

## Test Scenario

1. Start the watcher on `watch_dir/`
2. In another terminal (or via script), create a file, modify it, then delete it
3. Verify all 3 events appear in the log

---

## Stretch Goals

- Add `--recursive` flag to watch subdirectories
- Add `--filter "*.py"` to only watch matching file patterns

---

## Hints

<details>
<summary>Hint 1 — Snapshot function</summary>

```python
def snapshot(directory: Path) -> dict:
    return {
        str(p.relative_to(directory)): (p.stat().st_mtime, p.stat().st_size)
        for p in directory.rglob('*') if p.is_file()
    }
```
</details>

<details>
<summary>Hint 2 — Graceful shutdown</summary>

```python
import signal

running = True

def handle_sigint(sig, frame):
    global running
    running = False

signal.signal(signal.SIGINT, handle_sigint)

while running:
    time.sleep(interval)
    ...
```
</details>

<details>
<summary>Hint 3 — Diffing snapshots</summary>
`old.keys() - new.keys()` → deleted files
`new.keys() - old.keys()` → created files
`old.keys() & new.keys()` → check if values differ → modified
</details>

---

## Sample Data

`watch_dir/` contains a few starter files to form the initial baseline snapshot.
