# v0.1

A tiny, self-contained lab for learning how SQL injection works, and how to prevent it. It uses Python and SQLite, so there is nothing to install.
> ⚠️ **For educational use only.** The vulnerable code is intentionally insecure. Never use it in production, and only practice on systems you own or have permission to test.
## How it works
`database.py` creates a local SQLite database (`database.db`) with a `users` table, seeds it with a few demo users, and offers two login functions:

| Option | Function | Behavior |
|--------|----------|----------|
| `1` | `safe_login()` | Uses parameterized queries (`?` placeholders). Input is treated as data, not SQL. |
| `2` | `vulnerable_login()` | Builds the query by string concatenation. User input becomes part of the SQL. |

The vulnerable mode prints the final query so you can see exactly what the database receives.

## Exploit

Pick option `2` (vulnerable) and try these inputs:

**Authentication bypass**
```
username: ' OR 1=1 --
password: anything
```

## Why it works

The vulnerable query is built like this:

```python
"SELECT * FROM users WHERE username = '" + uname + "' AND password = '" + paswd + "'"
```

Injecting `' OR 1=1 --` turns it into:

```sql
SELECT * FROM users WHERE username = '' OR '1'='1' --' AND password = '...'
```

The condition is always true and `--` comments out the rest, so the password check is skipped.

## The fix

Use parameterized queries so the database driver keeps code and data separate:

```python
c.execute("SELECT * FROM users WHERE username = ? AND password = ?", (uname, paswd))
```
