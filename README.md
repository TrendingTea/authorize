# AuthorIZE™ — Author Identity · Zero-loss · Database

AuthorIZE is a document-simple, provenance-first writing and publishing platform.

It tracks manuscript revisions, prompt contributions, human edits, software-agent assistance, editorial approvals, editions, and releases while keeping legal ownership questions separate from provenance.

## Features in v1
- persistent SQLite database
- create/open works
- manuscript editing
- saved revision history
- `[AC]` Attributed Contribution events
- prompt contribution capture
- contribution tree
- disclosed local co-author/critic/proofreader assistants
- editorial approval gate
- edition records
- release-readiness workflow
- contributor curriculum-vitae export
- JSON API
- automated tests

API means **Application Programming Interface**. JSON means **JavaScript Object Notation**. CV means **curriculum vitae**.

## Run
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```
Open `http://127.0.0.1:8015`.

## Test
```powershell
python -m pytest -v
```

AuthorIZE™ and AuthorIZED™ are candidate marks undergoing trademark diligence. AuthorIZE is independent and is not a Google product or endorsed by Google or other third-party distribution platforms.
