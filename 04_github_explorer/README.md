# Problem 4: GitHub Repo Explorer

**Tier:** 2 — Intermediate-Advanced
**Skills:** `requests`, pagination, `csv.DictWriter`, CLI flags, error handling

---

## Background

The GitHub public REST API lets you query repos, users, and issues without authentication (subject to rate limiting). Build a CLI tool that fetches all public repositories for a given user and exports them to a CSV.

**API base:** `https://api.github.com`
**No API key required** for public data (60 req/hour unauthenticated).

---

## Requirements

Write a script `explore.py` that:

1. Accepts a GitHub username as a positional argument:
   ```
   python explore.py torvalds
   ```
2. Fetches **all** public repos (handle pagination — GitHub returns max 100 per page):
   - Endpoint: `GET /users/{username}/repos?per_page=100&page={n}`
3. Writes results to `{username}_repos.csv` with columns:
   `name`, `description`, `language`, `stars`, `forks`, `open_issues`, `created_at`, `updated_at`, `url`
4. Supports optional filters (can be combined):
   ```
   --language python        # only repos where language == "Python" (case-insensitive)
   --min-stars 100          # only repos with >= 100 stars
   ```
5. Prints a summary after completion:
   ```
   Fetched 342 repos for torvalds, 12 matched filters → saved to torvalds_repos.csv
   ```

---

## Constraints

- Must handle HTTP errors (4xx, 5xx) and print a meaningful message
- Must handle rate limit response (HTTP 403 with `X-RateLimit-Remaining: 0`) specifically
- Timeout every request at 10 seconds
- `description` can be `null` from the API — store as empty string in the CSV
- If the user has 0 repos (or 0 match filters), write the CSV with just the header row

---

## API Response Shape (relevant fields)

```json
[
  {
    "name": "linux",
    "description": "Linux kernel source tree",
    "language": "C",
    "stargazers_count": 185000,
    "forks_count": 54000,
    "open_issues_count": 0,
    "created_at": "2011-09-04T22:48:12Z",
    "updated_at": "2026-03-25T18:00:00Z",
    "html_url": "https://github.com/torvalds/linux"
  }
]
```

---

## Hints

<details>
<summary>Hint 1 — Pagination</summary>
Loop with `page = 1`, increment, and break when the response returns an empty list `[]`.
</details>

<details>
<summary>Hint 2 — Rate limit</summary>
Check `response.headers.get('X-RateLimit-Remaining')` after every request.
</details>

<details>
<summary>Hint 3 — CSV</summary>
Use `csv.DictWriter` with `extrasaction='ignore'` so you don't have to manually pick fields from the API response dict.
</details>
