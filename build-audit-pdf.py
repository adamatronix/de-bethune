#!/usr/bin/env python3
"""Turn the audit markdown into print HTML."""
import html
import re
from pathlib import Path

ROOT = Path("/Users/adamoffice/Projects/de-bethune")
SRC = ROOT / "wordpress-backend-audit.md"
OUT = ROOT / "wordpress-backend-audit.html"

md = SRC.read_text(encoding="utf-8")
lines = md.splitlines()


def inline(text):
    text = html.escape(text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(
        r"\[([^\]]+)\]\(([^)]+)\)",
        r'<a href="\2">\1</a>',
        text,
    )
    return text


def parse(lines):
    blocks = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.startswith("#"):
            level = len(line) - len(line.lstrip("#"))
            blocks.append(("h", level, line[level:].strip()))
            i += 1
            continue
        if line.lstrip().startswith("|"):
            rows = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                rows.append(cells)
                i += 1
            if len(rows) >= 2 and all(set(c) <= set("-: ") for c in rows[1]):
                rows.pop(1)
            blocks.append(("table", rows))
            continue
        if re.match(r"^\s*[-*] ", line):
            items = []
            while i < len(lines) and (re.match(r"^\s*[-*] ", lines[i]) or (lines[i].startswith("  ") and lines[i].strip() and not lines[i].lstrip().startswith("|"))):
                raw = lines[i]
                m = re.match(r"^(\s*)[-*] (.*)", raw)
                if m:
                    indent = len(m.group(1))
                    items.append([indent, m.group(2)])
                    i += 1
                else:
                    items[-1][1] += " " + raw.strip()
                    i += 1
            blocks.append(("list", items))
            continue
        para = [line.strip()]
        i += 1
        while i < len(lines) and lines[i].strip() and not lines[i].lstrip().startswith(("#", "|", "-")) and not re.match(r"^\s*[-*] ", lines[i]):
            para.append(lines[i].strip())
            i += 1
        blocks.append(("p", " ".join(para)))
    return blocks


def render_list(items):
    html_out = ["<ul>"]
    for indent, text in items:
        cls = ' class="sub"' if indent else ""
        html_out.append(f"<li{cls}>{inline(text)}</li>")
    html_out.append("</ul>")
    return "\n".join(html_out)


def render(blocks):
    parts = []
    for block in blocks:
        kind = block[0]
        if kind == "h":
            level, text = block[1], block[2]
            tag = {1: "h1", 2: "h2", 3: "h3"}.get(level, "h3")
            if level == 1:
                continue
            parts.append(f"<{tag}>{inline(text)}</{tag}>")
        elif kind == "p":
            parts.append(f"<p>{inline(block[1])}</p>")
        elif kind == "list":
            parts.append(render_list(block[1]))
        elif kind == "table":
            rows = block[1]
            head, body = rows[0], rows[1:]
            thead = "".join(f"<th>{inline(c)}</th>" for c in head)
            body_html = []
            for row in body:
                tds = "".join(f"<td>{inline(c)}</td>" for c in row)
                body_html.append(f"<tr>{tds}</tr>")
            parts.append(
                "<table><thead><tr>"
                + thead
                + "</tr></thead><tbody>"
                + "".join(body_html)
                + "</tbody></table>"
            )
    return "\n".join(parts)


body = render(parse(lines))

document = f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<title>De Bethune — WordPress backend audit</title>
<style>
  @page {{
    size: A4;
    margin: 16mm 15mm 18mm;
  }}
  * {{ box-sizing: border-box; }}
  html, body {{
    margin: 0;
    padding: 0;
    color: #1c1917;
    font-family: "Avenir Next", "Helvetica Neue", Helvetica, Arial, sans-serif;
    font-size: 10.5pt;
    line-height: 1.45;
  }}
  .cover {{
    break-after: page;
    min-height: 250mm;
    display: flex;
    flex-direction: column;
    justify-content: flex-end;
    padding: 18mm 4mm 12mm;
  }}
  .cover .kicker {{
    letter-spacing: 0.22em;
    text-transform: uppercase;
    font-size: 9pt;
    margin: 0 0 14mm;
  }}
  .cover h1 {{
    font-family: "Iowan Old Style", Palatino, "Palatino Linotype", Georgia, serif;
    font-weight: 500;
    font-size: 34pt;
    line-height: 1.05;
    margin: 0 0 8mm;
    max-width: 140mm;
  }}
  .cover p {{
    margin: 0;
    max-width: 130mm;
    color: #44403c;
  }}
  .cover .meta {{
    margin-top: 16mm;
    border-top: 0.4pt solid #1c1917;
    padding-top: 4mm;
    font-size: 9.5pt;
  }}
  h2 {{
    font-family: "Iowan Old Style", Palatino, Georgia, serif;
    font-weight: 500;
    font-size: 18pt;
    line-height: 1.15;
    margin: 0 0 4mm;
    break-before: page;
    break-after: avoid;
  }}
  h3 {{
    font-family: "Iowan Old Style", Palatino, Georgia, serif;
    font-weight: 500;
    font-size: 13pt;
    line-height: 1.2;
    margin: 7mm 0 2mm;
    break-after: avoid;
  }}
  p {{ margin: 0 0 3mm; }}
  ul {{
    margin: 0 0 3.5mm;
    padding-left: 4.5mm;
  }}
  li {{ margin: 0 0 1.4mm; }}
  li.sub {{ margin-left: 4mm; }}
  a {{ color: inherit; text-decoration: none; }}
  code {{
    font-family: "SF Mono", ui-monospace, Menlo, Consolas, monospace;
    font-size: 0.86em;
  }}
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 2mm 0 5mm;
    font-size: 9pt;
    line-height: 1.35;
    break-inside: auto;
  }}
  thead {{ display: table-header-group; }}
  th, td {{
    text-align: left;
    vertical-align: top;
    padding: 1.6mm 2mm;
    border-bottom: 0.3pt solid #d6d3d1;
  }}
  th {{
    font-size: 8pt;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    border-bottom: 0.6pt solid #1c1917;
    font-weight: 600;
  }}
  tr {{ break-inside: avoid; }}
</style>
</head>
<body>
<section class="cover">
  <p class="kicker">De Bethune</p>
  <h1>WordPress backend audit</h1>
  <p>What the current site depends on, before a rebuild or a move off the theme. Notes from the live site and the plugin list, 9 December 2026.</p>
  <p class="meta">debethune.ch · WordPress 7.1.5 · PHP 8.4 · theme debethune 1.3.43 · wp-admin in /wp/</p>
</section>
{body}
</body>
</html>
"""

OUT.write_text(document, encoding="utf-8")
print(OUT)
