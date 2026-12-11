# `app/middleware/`

Code that wraps **every** incoming request and outgoing response across the entire app—just like `app.use(...)` in Express.

## `middleware/` vs `dependencies/`
- Use **`middleware/`** when logic applies globally to *all* requests (timing headers, logging, CORS).
- Use **`dependencies/`** when logic belongs to specific routes or injects a value into a route (auth user, pagination, DB session).

## Files

- **`timing.py`** — `add_process_time_header`: measures how long each request took and adds an `X-Process-Time` header to the response.
