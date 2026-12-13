#!/usr/bin/env python3
"""Build the reveal.js deck (slides.html) from 'Samuel.md'.

Source format, per slide:

    ## Slide N: Title
    **Highlights**
    - bullet
    ### Questions: Title          <- vertical child slide, always presented
    - question
    **Speaker Notes**
    **Key Point** one sentence
    **Detail**
    paragraph or - bullet
    **Transition** one sentence
    ### Dive: Title              <- vertical child slide, optional detail

Content after a `### Dive:` belongs to that dive until the next `## ` or
`### ` heading, so a slide's own notes must be written before its dives.
Vertical children are ordered: the slide, then its questions, then its dives.
Both kinds of child heading keep their prefix on screen, so a presenter can
tell optional depth from a question the group is being asked.

`## Appendix: ...` blocks are emitted as hidden (non-navigable) sections.
"""
import html
import pathlib
import re

SRC = pathlib.Path(__file__).with_name("Samuel.md")
OUT = pathlib.Path(__file__).with_name("slides.html")

HEADING = re.compile(r"^## (.+)$")
DIVE = re.compile(r"^### Dive: (.+)$")
QUESTIONS = re.compile(r"^### Questions: (.+)$")
MARKER = re.compile(
    r"^\*\*(Highlights|Speaker Notes|Key Point|Detail|Transition)\*\*\s*(.*)$"
)
SLIDE_NUM = re.compile(r"^Slide \d+:\s*")
FIGURE = re.compile(r"^\*\*Figure\*\*\s*(.+)$")

NOTE_PARTS = {"Key Point": "key", "Detail": "detail", "Transition": "transition"}
NOTE_ORDER = (("Key Point", "key"), ("Detail", "detail"), ("Transition", "transition"))


def blank_section(title, appendix=False):
    return {
        "title": title,
        "appendix": appendix,
        "highlights": [],
        "notes": {"key": [], "detail": [], "transition": [], "flat": []},
        "questions": None,
        "dives": [],
        "figure": None,
    }


def parse(lines):
    slides = []
    slide = None
    target = None
    questions = None
    mode = None
    for raw in lines:
        text = raw.strip()
        heading = HEADING.match(text)
        if heading:
            title = heading.group(1).strip()
            slide = blank_section(title, title.startswith("Appendix"))
            slides.append(slide)
            target = slide
            questions = None
            mode = None
            continue
        if slide is None:
            continue
        dive = DIVE.match(text)
        query = QUESTIONS.match(text)
        marker = MARKER.match(text)
        figure = FIGURE.match(text)
        if dive:
            target = blank_section("Dive: " + dive.group(1).strip())
            slide["dives"].append(target)
            questions = None
            mode = "h"
        elif query:
            questions = {"title": "Questions: " + query.group(1).strip(), "items": []}
            slide["questions"] = questions
            target = slide
            mode = "q"
        elif marker:
            label = marker.group(1)
            inline = marker.group(2).strip()
            if label == "Highlights":
                mode = "h"
            elif label == "Speaker Notes":
                mode = None
            else:
                mode = NOTE_PARTS[label]
            if inline:
                collect(target, questions, mode, inline)
        elif figure and target is not None:
            target["figure"] = parse_figure(figure.group(1))
        elif text and text != "---":
            collect(target, questions, mode, text)
    return slides


def collect(section, questions, mode, text):
    if mode == "q" and questions is not None:
        questions["items"].append(text)
    elif mode == "h":
        section["highlights"].append(text)
    elif mode in ("key", "detail", "transition"):
        section["notes"][mode].append(text)
    elif mode is None:
        section["notes"]["flat"].append(text)


def parse_figure(text):
    src, _, caption = text.partition("|")
    return {"src": src.strip(), "caption": caption.strip()}


def first_figure(lines):
    for line in lines:
        match = FIGURE.match(line.strip())
        if match:
            return parse_figure(match.group(1))
    return None


def group_items(items):
    groups = []
    for item in items:
        kind = "list" if item.startswith("- ") else "para"
        if groups and groups[-1][0] == kind:
            groups[-1][1].append(item)
        else:
            groups.append((kind, [item]))
    return groups


def render_blocks(items):
    out = []
    for kind, group in group_items(items):
        if kind == "list":
            out.append(
                "<ul>"
                + "".join(f"<li>{html.escape(item[2:])}</li>" for item in group)
                + "</ul>"
            )
        else:
            out.extend(f"<p>{html.escape(item)}</p>" for item in group)
    return "\n".join(out)


def render_notes(note):
    parts = []
    for label, key in NOTE_ORDER:
        if note[key]:
            parts.append(f'<p class="note-label"><strong>{label}</strong></p>')
            parts.append(render_blocks(note[key]))
    if not parts and note["flat"]:
        parts.append(render_blocks(note["flat"]))
    if not parts:
        return ""
    return '<aside class="notes">\n' + "\n".join(parts) + "\n</aside>"


def render_figure(figure):
    if not figure:
        return ""
    caption = html.escape(figure["caption"])
    label = f"<figcaption>{caption}</figcaption>" if caption else ""
    return (
        f'<figure><img src="{html.escape(figure["src"])}" alt="{caption}">'
        f"{label}</figure>"
    )


def section(title, tag, highlights, note, figure=None, extra=""):
    return (
        f"<section{extra}>\n<{tag}>{html.escape(title)}</{tag}>\n"
        f"{render_blocks(highlights)}\n{render_figure(figure)}\n"
        f"{render_notes(note)}\n</section>"
    )


def question_section(questions):
    return (
        '<section class="questions">\n'
        f'<h3>{html.escape(questions["title"])}</h3>\n'
        f'{render_blocks(questions["items"])}\n</section>'
    )


def render_slide(slide):
    title = SLIDE_NUM.sub("", slide["title"])
    children = [
        section(title, "h2", slide["highlights"], slide["notes"], slide["figure"])
    ]
    if slide["questions"] and slide["questions"]["items"]:
        children.append(question_section(slide["questions"]))
    children.extend(
        section(dive["title"], "h3", dive["highlights"], dive["notes"], dive["figure"])
        for dive in slide["dives"]
    )
    if len(children) == 1:
        return children[0]
    return "<section>\n" + "\n".join(children) + "\n</section>"


def main():
    lines = SRC.read_text(encoding="utf-8").splitlines()
    first = next(i for i, line in enumerate(lines) if HEADING.match(line.strip()))
    head = [line.strip() for line in lines[:first]]
    head = [
        line
        for line in head
        if line
        and set(line) - set("-# ")
        and not line.startswith("Slides carry highlights only")
        and not FIGURE.match(line)
    ]
    title_figure = first_figure(lines[:first])
    parsed = parse(lines)
    slides = [s for s in parsed if not s["appendix"]]
    appendix = [s for s in parsed if s["appendix"]]

    title = head[0].lstrip("# ").strip() if head else "Samuel"
    chunks = [
        '<section class="title-art"><h1>'
        + html.escape(title)
        + "</h1>\n"
        + render_figure(title_figure)
        + "</section>"
    ]
    chunks.extend(render_slide(slide) for slide in slides)
    chunks.extend(
        section(
            ap["title"],
            "h2",
            ap["highlights"],
            ap["notes"],
            ap["figure"],
            extra=' data-visibility="hidden"',
        )
        for ap in appendix
    )

    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Samuel</title>
<link rel="stylesheet" href="vendor/reveal/reveal.css">
<link rel="stylesheet" href="vendor/reveal/theme/white.css" id="theme">
<link rel="stylesheet" href="deck.css">
</head>
<body>
<div class="reveal">
  <div class="slides">
{chr(10).join(chunks)}
  </div>
</div>
<script src="vendor/reveal/reveal.js"></script>
<script src="vendor/reveal/plugin/notes/notes.js"></script>
<script>
  Reveal.initialize({{
    hash: true,
    slideNumber: true,
    controls: true,
    progress: true,
    center: false,
    width: 1100,
    height: 700,
    margin: 0.06,
    plugins: [RevealNotes]
  }});
</script>
</body>
</html>
"""
    OUT.write_text(doc, encoding="utf-8")
    queries = sum(1 for s in slides if s["questions"] and s["questions"]["items"])
    print(
        f"wrote {OUT.name}: {len(slides)} slides, {queries} question slides, "
        f"{sum(len(s['dives']) for s in slides)} dives, "
        f"{len(appendix)} hidden appendix sections"
    )


if __name__ == "__main__":
    main()
