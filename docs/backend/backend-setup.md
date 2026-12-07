---
tags:
  - guide
  - backend
  - fastapi
---

# Backend Setup

FastAPI, Express.js.

## FastAPI

```bash
mkdir fastapi-project && cd fastapi-project
python3 -m venv .venv && source .venv/bin/activate
pip install "fastapi[standard]"       # fastapi + uvicorn + CLI + httpx
```

`main.py`:

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello World"}
```

```bash
fastapi dev main.py                   # dev, auto-reload
uvicorn main:app --reload             # or uvicorn directly
```

| URL | Page |
|---|---|
| <http://127.0.0.1:8000> | App |
| <http://127.0.0.1:8000/docs> | Swagger UI |
| <http://127.0.0.1:8000/redoc> | ReDoc |

Common dependencies:

```bash
pip install sqlalchemy alembic psycopg2-binary pydantic-settings python-dotenv requests
pip install pytest pytest-asyncio ruff mypy     # dev
```

## Express.js

```bash
mkdir express-app && cd express-app
npm init -y
npm install express
```

`index.js`:

```javascript
const express = require("express");
const app = express();
app.get("/", (req, res) => res.json({ message: "Hello World" }));
app.listen(3000);
```

```bash
node index.js                         # http://localhost:3000
```
