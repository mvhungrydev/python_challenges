# Problem 10: Mini HTTP Client with Connection Reuse

**Tier:** 4 — Expert
**Skills:** raw `socket`, HTTP/1.1 protocol, connection state machine, chunked encoding

---

## Background

Build a minimal HTTP/1.1 client from scratch using Python's `socket` module. You may NOT use `requests`, `urllib`, `http.client`, or any HTTP library. Understanding the raw protocol deepens your knowledge of how every HTTP client works under the hood.

---

## Requirements

Create `http_client.py` with an `HTTPClient` class:

### Interface

```python
client = HTTPClient()

response = client.get("http://httpbin.org/get")
response = client.post("http://httpbin.org/post", body={"key": "value"})
response = client.get("http://httpbin.org/headers", headers={"X-Custom": "hello"})
```

### `Response` object must have:
- `response.status` — int (e.g. `200`)
- `response.headers` — dict of response headers (lowercase keys)
- `response.body` — str (decoded response body)
- `response.json()` — parses body as JSON, raises `ValueError` if invalid

### Methods to implement:
- `get(url, headers=None)`
- `post(url, body=None, headers=None)` — body is a dict, sent as JSON
- `close()` — closes any open sockets

---

## Protocol Requirements

Your client must correctly handle:

1. **Request formatting** — proper HTTP/1.1 request with `Host`, `Content-Length`, and `Connection` headers
2. **Response parsing** — parse status line, headers, and body from raw bytes
3. **`Content-Length` bodies** — read exactly that many bytes for the body
4. **Chunked Transfer Encoding** — handle `Transfer-Encoding: chunked` responses
5. **Connection reuse** — if the server returns `Connection: keep-alive`, reuse the socket for the next request to the same host (basic connection pooling)

---

## Test Against

Use `http://httpbin.org` — it's a public HTTP testing service:
- `GET /get` — returns JSON with your request info
- `POST /post` — echoes your POST body back
- `GET /status/404` — returns a 404
- `GET /drip?duration=1&numbytes=50` — slow chunked response

Write a `demo.py` that runs all 4 and prints the results.

---

## Constraints

- Only `socket`, `json`, `urllib.parse` (for URL parsing only) allowed
- Must handle both `Content-Length` and `Transfer-Encoding: chunked`
- Must not crash on non-200 status codes

---

## HTTP/1.1 Primer

A raw request looks like:
```
GET /get HTTP/1.1\r\n
Host: httpbin.org\r\n
Connection: keep-alive\r\n
\r\n
```

A raw response looks like:
```
HTTP/1.1 200 OK\r\n
Content-Type: application/json\r\n
Content-Length: 312\r\n
\r\n
{...body...}
```

Headers end at the first `\r\n\r\n`. Everything after is the body.

---

## Hints

<details>
<summary>Hint 1 — Parsing the response</summary>
Read until you find `\r\n\r\n` to get headers. Split on `\r\n` to get individual header lines. First line is the status line.
</details>

<details>
<summary>Hint 2 — Chunked encoding</summary>
Each chunk is: a hex size on its own line, then that many bytes, then `\r\n`. A chunk of size `0` signals the end.
</details>

<details>
<summary>Hint 3 — Connection pooling</summary>
Keep a dict `{(host, port): socket}`. Before creating a new socket, check if one already exists for that host. After a request, only reuse if the response had `connection: keep-alive`.
</details>
