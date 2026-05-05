# Notes Search App

A small command-line app for searching text and Markdown notes.

## Features

- Searches `.txt` and `.md` files.
- Finds notes by keyword.
- Filters by tags like `#python`.
- Shows matching line numbers.

## Run

```bash
python notes_search.py notes python
python notes_search.py notes python --tag project
```

## Example Note

```text
#python #project
Build a command-line expense tracker.
```

## Test

From the repository root:

```bash
python -m pytest notes_search_app/tests
```
