"""Inline Markdown: code, bold, italic, links, images. Text is HTML-escaped first."""
import html
import re

CODE = re.compile(r"`([^`]+)`")
IMAGE = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)\)")
LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
BOLD = re.compile(r"\*\*(.+?)\*\*|__(.+?)__")
ITALIC = re.compile(r"\*(.+?)\*|(?<!\w)_(.+?)_(?!\w)")


def safe_url(url: str) -> str:
    """Block javascript: style links."""
    if re.match(r"^\s*(javascript|data|vbscript):", url, re.I):
        return "#"
    return url


def render(text: str) -> str:
    text = html.escape(text, quote=False)
    stash = []

    def keep(m):
        stash.append("<code>" + m.group(1) + "</code>")
        return f"\x00{len(stash) - 1}\x00"

    text = CODE.sub(keep, text)
    text = IMAGE.sub(lambda m: f'<img src="{safe_url(m.group(2))}" alt="{m.group(1)}">', text)
    text = LINK.sub(lambda m: f'<a href="{safe_url(m.group(2))}">{m.group(1)}</a>', text)
    text = BOLD.sub(lambda m: f"<strong>{m.group(1) or m.group(2)}</strong>", text)
    text = ITALIC.sub(lambda m: f"<em>{m.group(1) or m.group(2)}</em>", text)
    return re.sub(r"\x00(\d+)\x00", lambda m: stash[int(m.group(1))], text)
