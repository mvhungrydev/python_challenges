# Problem 12: Async Task Queue with Persistence

**Tier:** 4 — Expert
**Skills:** `asyncio.Queue`, worker concurrency, JSON serialization, crash recovery, task lifecycle

---

## Background

Build a persistent async task queue. Tasks survive process restarts (stored in a JSON file), and a configurable pool of async workers processes them concurrently.

---

## Requirements

Create `task_queue.py` with:

### Task Model

```python
@dataclass
class Task:
    id: str              # UUID
    func_name: str       # name of the registered function
    args: list
    kwargs: dict
    status: str          # "pending" | "running" | "done" | "failed"
    created_at: str      # ISO 8601
    result: Any          # None until done
    error: str | None    # error message if failed
```

### `TaskQueue` class

```python
queue = TaskQueue(storage_path="tasks.json", workers=3)

await queue.start()       # load pending tasks from file, start workers
await queue.submit("add", args=[1, 2])  # enqueue a task by function name
await queue.submit("slow_task", args=["hello"])
await queue.stop()        # drain queue gracefully, save state, shut down
```

- `submit(func_name, args, kwargs)` — creates a `Task`, persists it, enqueues it
- Workers pick tasks from the queue and execute the registered function
- After each task completes (success or failure), update its status and persist
- On `start()`: load all `"pending"` tasks from the JSON file and re-enqueue them (crash recovery)
- On `stop()`: wait for in-progress tasks to finish, then shut down

### Function Registry

```python
@queue.register
async def add(x, y):
    return x + y

@queue.register
async def slow_task(msg):
    await asyncio.sleep(1)
    return f"processed: {msg}"

@queue.register
async def flaky_task():
    import random
    if random.random() < 0.5:
        raise ValueError("Random failure")
    return "ok"
```

---

## Storage Format (`tasks.json`)

```json
[
  {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "func_name": "add",
    "args": [1, 2],
    "kwargs": {},
    "status": "done",
    "created_at": "2026-03-26T10:00:00",
    "result": 3,
    "error": null
  }
]
```

---

## Demo Script (`demo.py`)

Write a `demo.py` that:
1. Creates a queue with 2 workers
2. Submits 10 tasks (mix of `add`, `slow_task`, `flaky_task`)
3. Starts the queue and waits for all tasks to complete
4. Prints a summary: how many succeeded, failed
5. Stops the queue
6. Re-creates the queue and calls `start()` — confirms 0 pending tasks (all already done)

---

## Constraints

- Workers must run concurrently — 3 workers processing 3 tasks simultaneously
- The JSON file must be written atomically (write to temp file, rename) to avoid corruption
- `asyncio.Queue` must be used for the internal queue (not `threading.Queue`)
- Registered functions must be `async def`

---

## Hints

<details>
<summary>Hint 1 — Worker loop</summary>

```python
async def _worker(self):
    while True:
        task = await self._queue.get()
        if task is None:  # poison pill to stop worker
            break
        await self._execute(task)
        self._queue.task_done()
```
</details>

<details>
<summary>Hint 2 — Atomic write</summary>

```python
import tempfile, os
with tempfile.NamedTemporaryFile('w', dir='.', delete=False, suffix='.tmp') as f:
    json.dump(data, f, indent=2)
    tmp_path = f.name
os.replace(tmp_path, self.storage_path)
```
</details>

<details>
<summary>Hint 3 — Graceful stop</summary>
Send N `None` poison pills (one per worker) to unblock them. Then `await asyncio.gather(*self._worker_tasks)`.
</details>
