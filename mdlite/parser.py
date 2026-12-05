"""Block-level Markdown: headings, paragraphs, lists, quotes, fenced code, rules."""
import html
import re

from .inline import render

HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
RULE = re.compile(r"^\s*([-*_])(\s*\1){2,}\s*$")
UL = re.compile(r"^\s*[-*+]\s+(.*)$")
OL = re.compile(r"^\s*\d+[.)]\s+(.*)$")
QUOTE = re.compile(r"^>\s?(.*)$")
FENCE = re.compile(r"^```\s*(\w*)\s*$")


def convert(source: str) -> str:
    lines = source.replace("\r\n", "\n").split("\n")
    out = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        m = FENCE.match(line)
        if m:
            lang, body = m.group(1), []
            i += 1
            while i < len(lines) and not FENCE.match(lines[i]):
                body.append(lines[i])
                i += 1
            i += 1
            cls = f' class="language-{lang}"' if lang else ""
            out.append(f"<pre><code{cls}>{html.escape(chr(10).join(body), quote=False)}</code></pre>")
            continue
        m = HEADING.match(line)
        if m:
            n = len(m.group(1))
            out.append(f"<h{n}>{render(m.group(2))}</h{n}>")
            i += 1
            continue
        if RULE.match(line):
            out.append("<hr>")
            i += 1
            continue
        if QUOTE.match(line):
            body = []
            while i < len(lines) and QUOTE.match(lines[i]):
                body.append(QUOTE.match(lines[i]).group(1))
                i += 1
            out.append("<blockquote>" + convert("\n".join(body)) + "</blockquote>")
            continue
        for pat, tag in ((UL, "ul"), (OL, "ol")):
            if pat.match(line):
                items = []
                while i < len(lines) and pat.match(lines[i]):
                    items.append("<li>" + render(pat.match(lines[i]).group(1)) + "</li>")
                    i += 1
                out.append(f"<{tag}>" + "".join(items) + f"</{tag}>")
                break
        else:
            para = []
            while i < len(lines) and lines[i].strip() and not _starts_block(lines[i]):
                para.append(lines[i].strip())
                i += 1
            out.append("<p>" + render(" ".join(para)) + "</p>")
    return "\n".join(out)


def _starts_block(line: str) -> bool:
    return bool(
        HEADING.match(line) or RULE.match(line) or UL.match(line)
        or OL.match(line) or QUOTE.match(line) or FENCE.match(line)
    )
