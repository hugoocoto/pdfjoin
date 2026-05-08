# pdfjoin

A simple command-line tool to merge multiple PDF files into one.

## Requirements

- Python 3
- `pypdf` library

## Installation

```bash
pip install pypdf
```

## Why this tool?

- **Preserves existing outlines** — unlike many merge tools that flatten or drop bookmarks, pdfjoin keeps the original PDF indexes intact.
- **Auto-generated subsections** — each input PDF is automatically added as a top-level bookmark, giving you a navigable outline out of the box.
- **Graceful error handling** — missing files and non-PDF inputs are skipped with a warning instead of aborting the entire merge.
- **Zero configuration** — no flags, no config files. One command, done.
- **Lightweight** — a single script with one dependency (`pypdf`).

## Usage

```bash
python pdfjoin.py <output.pdf> <input1.pdf> <input2.pdf> ...
```

### Example

```bash
python pdfjoin.py merged.pdf chapter1.pdf chapter2.pdf chapter3.pdf
```

Non-PDF files and missing files are skipped with a warning. Existing PDF outlines/indexes are preserved, and each input PDF is added as a top-level subsection bookmark using its filename.
