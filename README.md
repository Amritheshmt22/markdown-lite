# markdown-lite

A small Markdown to HTML converter in pure Python (standard library only). It is a learning project that shows how a parser works without using a Markdown library.

## What it does

Turns Markdown text into HTML. Supported:

- Headings `#` to `######`, paragraphs, horizontal rules
- Bullet lists and numbered lists
- Block quotes (they can contain more Markdown)
- Fenced code blocks with an optional language
- Inline `code`, **bold**, *italic*, links and images
- All text is HTML-escaped, and `javascript:` style links are blocked

## How it works

1. `parser.py` reads the text line by line and decides which block each line starts (heading, list, quote, code fence, rule or paragraph).
2. Paragraph lines are joined until a blank line or a new block starts.
3. `inline.py` handles the text inside blocks. It escapes HTML first, protects inline code, then applies links, bold and italic with regular expressions.
4. Block quotes call the converter again on their inner text, so quotes can hold lists or bold text.

## Key files

| File | Purpose |
| --- | --- |
| `mdlite/parser.py` | block level parsing |
| `mdlite/inline.py` | inline formatting and escaping |
| `mdlite/__main__.py` | command line tool |
| `tests/` | 14 unit tests |

## How to run

```bash
echo '# Hello **world**' | python -m mdlite
python -m mdlite notes.md > notes.html
```

```python
from mdlite import convert
print(convert("- a\n- b"))   # <ul><li>a</li><li>b</li></ul>
```

Tests:

```bash
python -m unittest discover -v
```

## What I learned

- Parse blocks first, then inline text.
- Escape HTML before adding your own tags, so user text cannot inject markup.
- Protect code spans before running other rules on the text.
- Recursion keeps nested block quotes simple.

## AI assistance

This project was planned, written and tested with an AI assistant working on behalf of the repository owner. The code was run and tested before upload (14 passing tests).
