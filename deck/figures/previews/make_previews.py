from html import escape
from pathlib import Path

ROOT = Path(__file__).parent

STYLE = """
.title { font: 700 22px 'Segoe UI', Arial, sans-serif; letter-spacing: 2.5px; fill: #1d1c19; }
.subtitle { font: 14px 'Segoe UI', Arial, sans-serif; fill: #56534c; }
.letter { font: 700 13px 'Segoe UI', Arial, sans-serif; fill: #fbfaf7; text-anchor: middle; dominant-baseline: central; }
.label { font: 600 11.5px 'Segoe UI', Arial, sans-serif; fill: #1d1c19; text-anchor: middle; }
.role { font: 700 9.5px 'Segoe UI', Arial, sans-serif; letter-spacing: 1px; fill: #3e6472; text-anchor: middle; }
.ref { font: 10px 'Segoe UI', Arial, sans-serif; fill: #8c877d; text-anchor: middle; }
.footer { font: 11px 'Segoe UI', Arial, sans-serif; fill: #8c877d; }
.samuel { fill: none; stroke: #8a5a2b; stroke-width: 4; stroke-linecap: round; }
.kings { fill: none; stroke: #556b5d; stroke-width: 4; stroke-linecap: round; }
.exodus { fill: none; stroke: #3e6472; stroke-width: 4; stroke-linecap: round; }
.genesis { fill: none; stroke: #7b6b93; stroke-width: 4; stroke-linecap: round; }
.luke { fill: none; stroke: #7b6b93; stroke-width: 4; stroke-linecap: round; }
.book { font: 700 12px 'Segoe UI', Arial, sans-serif; letter-spacing: 1.5px; fill: #56534c; }
.samuel-point { fill: #8a5a2b; stroke: #fbfaf7; stroke-width: 2; }
.arc-samuel { fill: none; stroke: #8a5a2b; stroke-width: 4; stroke-linecap: round; }
.arc-saul { fill: none; stroke: #556b5d; stroke-width: 4; stroke-linecap: round; }
.arc-david { fill: none; stroke: #3e6472; stroke-width: 4; stroke-linecap: round; }
.arc-eli { fill: none; stroke: #8a5a2b; stroke-width: 4; stroke-linecap: round; }
.arc-samson { fill: none; stroke: #7b6b93; stroke-width: 4; stroke-linecap: round; }
.arc-samuel-tl { fill: none; stroke: #3e6472; stroke-width: 4; stroke-linecap: round; }
.arc-samuel-point { fill: #8a5a2b; stroke: #fbfaf7; stroke-width: 2; }
.arc-saul-point { fill: #556b5d; stroke: #fbfaf7; stroke-width: 2; }
.arc-david-point { fill: #3e6472; stroke: #fbfaf7; stroke-width: 2; }
.arc-eli-point { fill: #8a5a2b; stroke: #fbfaf7; stroke-width: 2; }
.arc-samson-point { fill: #7b6b93; stroke: #fbfaf7; stroke-width: 2; }
.arc-samuel-tl-point { fill: #3e6472; stroke: #fbfaf7; stroke-width: 2; }
.event-point { fill: #1d1c19; stroke: #fbfaf7; stroke-width: 2; }
.axis { stroke: #cfc9bd; stroke-width: 1.5; }
.tick { stroke: #cfc9bd; stroke-width: 1; }
.tick-label { font: 9.5px 'Segoe UI', Arial, sans-serif; fill: #8c877d; text-anchor: middle; }
.event-ref { font: 9.5px 'Segoe UI', Arial, sans-serif; fill: #8c877d; }
.fill-samuel { fill: #8a5a2b; }
.fill-saul { fill: #556b5d; }
.fill-david { fill: #3e6472; }
.fill-eli { fill: #8a5a2b; }
.fill-samson { fill: #7b6b93; }
.fill-samuel-tl { fill: #3e6472; }
.kings-point { fill: #556b5d; stroke: #fbfaf7; stroke-width: 2; }
.exodus-point { fill: #3e6472; stroke: #fbfaf7; stroke-width: 1.5; }
.genesis-point { fill: #7b6b93; stroke: #fbfaf7; stroke-width: 1.5; }
.luke-point { fill: #7b6b93; stroke: #fbfaf7; stroke-width: 1.5; }
.text-start { text-anchor: start; }
.text-mid { text-anchor: middle; }
.text-end { text-anchor: end; }
"""

SAMUEL = [
    ("A", ["Samuel’s", "birth"], "1 Sam 1–2"),
    ("B", ["Eli’s house", "corrupt"], "1 Sam 2–3"),
    ("C", ["Ark lost", "and returned"], "1 Sam 4–7"),
    ("D", ["Saul’s", "rise"], "1 Sam 8–12"),
    ("E", ["Saul’s", "fall"], "1 Sam 13–15"),
    ("F", ["David in", "Saul’s house"], "1 Sam 16–20"),
    ("G", ["Saul vs", "David"], "1 Sam 21–27"),
    ("H", ["Saul’s", "death", "house falls"], "1 Sam 28–2 Sam 1"),
    ("G′", ["Two houses", "conflict"], "2 Sam 2–4"),
    ("F′", ["David", "as king"], "2 Sam 5–9"),
    ("E′", ["David’s", "fall"], "2 Sam 10–12"),
    ("D′", ["Absalom’s", "rise"], "2 Sam 13–15"),
    ("C′", ["David’s exile", "and return"], "2 Sam 15–19"),
    ("B′", ["Sheba’s", "rebellion"], "2 Sam 20"),
    ("A′", ["The true", "king"], "2 Sam 21–24"),
]

KINGS = [
    ("A", ["Temple built", "Solomon"], "1 Kgs 1–11"),
    ("B", ["Kingdom", "divided"], "1 Kgs 12–16"),
    ("C", ["Prophets vs", "kings"], "1 Kgs 17–2 Kgs 11"),
    ("D", ["Ahab’s death", "house falls"], "1 Kgs 21–22"),
    ("C′", ["Prophets vs", "kings"], "2 Kgs 12–16"),
    ("B′", ["Northern", "kingdom falls"], "2 Kgs 17"),
    ("A′", ["Temple burned", "Judah exiled"], "2 Kgs 18–25"),
]


def arc_point(index, count, base, height, inverted=False):
    assert count >= 2
    assert 0 <= index < count
    t = index / (count - 1)
    x = 65 + 970 * t
    direction = 1 if inverted else -1
    y = base + direction * height * 4 * t * (1 - t)
    return x, y


def arc_path(base, height, inverted=False):
    assert base > 0 and height > 0
    direction = 1 if inverted else -1
    control = base + direction * 2 * height
    return f"M65,{base} Q550,{control} 1035,{base}"


def text(x, y, value, css_class):
    return f'<text class="{css_class}" x="{x:.1f}" y="{y:.1f}">{escape(value)}</text>'


def point(x, y, letter, kind, radius=16):
    assert letter and kind in ("samuel", "kings", "exodus", "genesis", "luke")
    return (
        f'<circle class="{kind}-point" cx="{x:.1f}" cy="{y:.1f}" r="{radius}"/>'
        + text(x, y, letter, "letter")
    )


def labeled_point(x, y, letter, lines, ref, kind, radius=16):
    assert len(lines) >= 2 and ref
    parts = [point(x, y, letter, kind, radius)]
    for i, line in enumerate(lines):
        parts.append(text(x, y + radius + 12 + 16 * i, line, "label"))
    parts.append(text(x, y + radius + 12 + 16 * len(lines), ref, "ref"))
    return "<g>" + "".join(parts) + "</g>"


def callout(x, y, role, lines, ref, offset=24):
    assert x > 0 and y > 0 and lines and ref
    parts = []
    if role:
        parts.append(text(x, y + offset, role, "role"))
        offset += 14
    for line in lines:
        parts.append(text(x, y + offset, line, "label"))
        offset += 15
    parts.append(text(x, y + offset, ref, "ref"))
    return "".join(parts)


def stacked_text(x, y, rows):
    assert len(rows) >= 2
    classes = ["label"] * (len(rows) - 1) + ["ref"]
    return "".join(
        text(x, y + 15 * i, value, classes[i]) for i, value in enumerate(rows)
    )


def document(title, description, body):
    assert title and description and body
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 500" role="img" aria-labelledby="title desc">
<title id="title">{escape(title)}</title>
<desc id="desc">{escape(description)}</desc>
<rect width="1100" height="500" fill="#fbfaf7"/>
<style>{STYLE}</style>
{body}
</svg>
'''


def samuel_alone():
    parts = [
        text(48, 40, "1 & 2 SAMUEL", "title"),
        text(48, 65, "One complete chiasm: Hannah’s song to the true king", "subtitle"),
        f'<path class="samuel" d="{arc_path(360, 240)}"/>',
    ]
    for i, (letter, lines, ref) in enumerate(SAMUEL):
        x, y = arc_point(i, len(SAMUEL), 360, 240)
        parts.append(labeled_point(x, y, letter, lines, ref, "samuel"))
    parts.append(text(48, 482, "Structure: Peter J. Leithart, A Son to Me, p. 31", "footer"))
    return document(
        "1 and 2 Samuel: one complete chiasm",
        "A horizontal arch joins 1 and 2 Samuel, with Saul's death at the central peak.",
        "\n".join(parts),
    )


SAMUEL_LABELS = {
    0: ["Samuel’s birth", "1 Sam 1–2"],
    2: ["Ark lost", "and returned", "1 Sam 4–7"],
    3: ["Kingdom", "established", "1 Sam 8–12"],
    4: ["Prophets vs", "kings", "1 Sam 13–15"],
    5: ["David in", "Saul’s house", "1 Sam 16–20"],
    6: ["Saul vs", "David", "1 Sam 21–27"],
    7: ["Saul’s death", "house falls", "1 Sam 28–2 Sam 1"],
    10: ["Prophets vs", "kings", "2 Sam 11–12"],
    12: ["Kingdom", "restored", "2 Sam 15–19"],
    14: ["Temple site", "True king", "2 Sam 21–24"],
}


def samuel_with_kings():
    parts = [
        text(48, 31, "1 & 2 SAMUEL", "title"),
        f'<path class="samuel" d="{arc_path(185, 120)}"/>',
    ]
    for i, (letter, lines, ref) in enumerate(SAMUEL):
        x, y = arc_point(i, len(SAMUEL), 185, 120)
        parts.append(f"<g>{point(x, y, letter, 'samuel', 13)}</g>")
        if i in SAMUEL_LABELS:
            # C shifts left to clear D’s ref; E’ shifts right to clear the PROMISE callout.
            shifts = {2: -14, 10: 15}
            parts.append(stacked_text(x + shifts.get(i, 0), y + 28, SAMUEL_LABELS[i]))
        if i == 1:
            x, y = arc_point(i, len(SAMUEL), 185, 120)
            parts.append(callout(x, y, "TABERNACLE", ["at Shiloh"], "1 Sam 1:3, 24; 3:3", offset=-50))
        if i == 9:
            x, y = arc_point(i, len(SAMUEL), 185, 120)
            parts.append(callout(x, y, "PROMISE", ["House promised"], "2 Sam 7", offset=30))
    parts.extend([
        '<line x1="48" y1="238" x2="1052" y2="238" stroke="#e2ded4"/>',
        text(48, 264, "1 & 2 KINGS", "title"),
        f'<path class="kings" d="{arc_path(285, 120, inverted=True)}"/>',
    ])
    for i, (letter, lines, ref) in enumerate(KINGS):
        x, y = arc_point(i, len(KINGS), 285, 120, inverted=True)
        parts.append(labeled_point(x, y, letter, lines, ref, "kings", radius=14))
    parts.append(text(48, 492, "Samuel: Leithart, p. 31 · Kings: working synthesis after Hamilton, pp. 123–124", "footer"))
    return document(
        "1 and 2 Samuel with inverted 1 and 2 Kings",
        "Samuel forms a full horizontal arch above Kings, which forms a full inverted arch.",
        "\n".join(parts),
    )


def continuous_samuel_kings():
    base, height = 330, 140
    peak = base - height
    left_callouts = {
        0: ("PROPHET + PRIEST", ["Samuel"], "1 Sam 1–3", 24),
        3: ("KING", ["Saul rises"], "1 Sam 8–12", 24),
        7: ("", ["Saul’s death"], "1 Sam 28–2 Sam 1", 25),
        9: ("KING", ["David made king"], "2 Sam 5–9", 65),
    }
    right_callouts = {
        1: ("HOUSE", ["Kingdom divided"], "1 Kgs 12–16", 24),
        3: ("PROPHET", ["Elijah + Elisha"], "1 Kgs 17–2 Kgs 7", 24),
        5: ("", ["Israel exiled"], "2 Kgs 17", 24),
        6: ("HOUSE", ["Judah exiled", "Temple destroyed"], "2 Kgs 18–25", 24),
    }
    parts = [
        text(48, 38, "1 & 2 SAMUEL + 1 & 2 KINGS", "title"),
        text(48, 63, "One continuous chiasm: the house established, then the house exiled", "subtitle"),
        text(65, 94, "1 & 2 SAMUEL", "label"),
        text(1035, 94, "1 & 2 KINGS", "label"),
        f'<path class="samuel" d="{arc_path(base, height)}"/>',
    ]
    for i, (letter, lines, ref) in enumerate(SAMUEL[:-1]):
        t = 0.5 * i / (len(SAMUEL) - 1)
        x = 65 + 970 * t
        y = base - height * 4 * t * (1 - t)
        parts.append(f"<g>{point(x, y, letter, 'samuel', 10)}</g>")
        if i in left_callouts:
            parts.append(callout(x, y, *left_callouts[i]))
    for i, (letter, lines, ref) in enumerate(KINGS[1:], start=1):
        t = 0.5 + 0.5 * i / (len(KINGS) - 1)
        x = 65 + 970 * t
        y = base - height * 4 * t * (1 - t)
        parts.append(f"<g>{point(x, y, letter, 'kings', 11)}</g>")
        if i in right_callouts:
            label_x = min(x, 1010)
            parts.append(callout(label_x, y, *right_callouts[i]))
    parts.extend([
        f'<circle class="samuel-point" cx="550" cy="{peak}" r="25"/>',
        text(550, peak, "A′ + A", "letter"),
        text(550, 108, "KING + HOUSE", "role"),
        text(550, 123, "David’s house", "label"),
        text(550, 138, "Solomon’s temple", "label"),
        text(550, 153, "2 Sam 7 + 1 Kgs 5–8", "ref"),
        text(48, 482, "The whole moves from oppression to establishment, then from the temple to exile", "footer"),
    ])
    return document(
        "Samuel and Kings as one continuous chiasm",
        "Samuel rises from oppression to David's house and Solomon's temple, then Kings descends to exile.",
        "\n".join(parts),
    )


EXODUS_JUDGES = [
    ("PROPHET", ["Moses", "born"], "Exod 1–2"),
    ("", ["Exodus", "from Egypt"], "Exod 3–14"),
    ("COVENANT", ["Covenant at Sinai", "God binds Israel"], "Exod 19–24"),
    ("", ["Forty years", "in wilderness"], "Num 14; 33"),
    ("PRIEST + HOUSE", ["Tabernacle + priesthood", "God with his people"], "Exod 25–40; Lev 9"),
    ("", ["Conquest", "of the land"], "Josh 1–24"),
    ("LEADER", ["Joshua", "leads Israel"], "Josh 23–24"),
    ("", ["Judges", "and cycles"], "Judg 2–16"),
    ("NO KING", ["No king", "Right in own eyes"], "Judg 17–21"),
]

GENESIS = [
    ("HOUSE", ["Sarah + Isaac", "A promised son"], "Gen 17–21"),
    ("", ["Jacob + Esau", "Two sons contend"], "Gen 25–27"),
    ("ROYAL LINE", ["Jacob chosen", "The younger son"], "Gen 28–31"),
    ("", ["Rachel + Leah", "Family conflict"], "Gen 29–31"),
    ("COVENANT", ["Jacob becomes Israel", "A family becomes a nation"], "Gen 32–35"),
    ("", ["Twelve sons", "One family"], "Gen 35–37"),
    ("FAMILY", ["Joseph + Judah", "Rivalry and preservation"], "Gen 37–45"),
    ("", ["Famine", "A way to Egypt"], "Gen 41–47"),
    ("EXILE", ["Egypt", "Family preserved"], "Gen 46–50"),
]

SAMUEL_KINGS = [
    ("PROPHET + PRIEST", ["Samuel", "born and called"], "1 Sam 1–3"),
    ("", ["Saul", "rises"], "1 Sam 8–12"),
    ("KING", ["David", "chosen"], "1 Sam 16"),
    ("", ["David", "made king"], "2 Sam 5–9"),
    ("KING + HOUSE", ["David’s house", "Solomon’s temple"], "2 Sam 7; 1 Kgs 5–8"),
    ("", ["Kingdom", "divided"], "1 Kgs 12–16"),
    ("PROPHET", ["Elijah + Elisha", "confront kings"], "1 Kgs 17–2 Kgs 7"),
    ("", ["Israel", "exiled"], "2 Kgs 17"),
    ("HOUSE", ["Judah exiled", "Temple destroyed"], "2 Kgs 18–25"),
]


def stacked_layer(title, title_y, base, height, kind, beats, birth_labels=False):
    assert len(beats) == 9 and title_y < base - height
    parts = [
        text(48, title_y, title, "book"),
        f'<path class="{kind}" d="{arc_path(base, height)}"/>',
    ]
    for i, (role, lines, ref) in enumerate(beats):
        x, y = arc_point(i, len(beats), base, height)
        labeled = i % 2 == 0 or (birth_labels and i == 1)
        parts.append(f'<circle class="{kind}-point" cx="{x:.1f}" cy="{y:.1f}" r="10"/>')
        parts.append(text(x, y, ["A", "B", "C", "D", "E", "D′", "C′", "B′", "A′"][i], "letter"))
        if labeled:
            parts.append(callout(min(x, 1010), y, role, lines, ref, 16))
    return parts


def exodus_judges_stacked():
    parts = [
        text(48, 32, "EXODUS–JUDGES + SAMUEL–KINGS", "title"),
        text(48, 53, "The national pattern: preservation, God with his people, then exile", "subtitle"),
    ]
    parts.extend(stacked_layer("EXODUS – JUDGES", 76, 180, 90, "exodus", EXODUS_JUDGES))
    parts.extend(stacked_layer("1&2 SAMUEL + 1&2 KINGS", 300, 405, 90, "samuel", SAMUEL_KINGS))
    return document(
        "Exodus through Judges stacked above Samuel and Kings",
        "Two matching horizontal arches align preservation, God's presence, leadership, and exile.",
        "\n".join(parts),
    )


def genesis_stacked():
    parts = [
        text(48, 30, "GENESIS + EXODUS–JUDGES + SAMUEL–KINGS", "title"),
        text(48, 51, "The family story becomes the national story", "subtitle"),
    ]
    parts.extend(stacked_layer("GENESIS 12–50", 67, 135, 60, "genesis", GENESIS))
    parts.extend(stacked_layer("EXODUS – JUDGES", 207, 280, 60, "exodus", EXODUS_JUDGES))
    parts.extend(stacked_layer("1&2 SAMUEL + 1&2 KINGS", 352, 425, 60, "samuel", SAMUEL_KINGS))
    return document(
        "Genesis stacked above Exodus through Judges and Samuel through Kings",
        "Three matching arches move from the promised family to God's presence and then to exile.",
        "\n".join(parts),
    )


SAMUEL_FOR_LUKE = [
    ("OPPRESSION", ["Feels like exile", "Longing for God"], "Judg 21:25; 1 Sam 1"),
    ("", ["Hannah", "bears Samuel"], "1 Sam 1:19–28"),
    ("PROPHET + PRIEST", ["Samuel", "called to serve"], "1 Sam 3–7"),
    ("", ["Saul and David", "crossing fates"], "1 Sam 8–27"),
    ("DEATH → HOUSE", ["Saul dies", "David’s house promised"], "1 Sam 31; 2 Sam 7"),
    ("", ["David exiled", "and restored"], "2 Sam 15–19"),
    ("KING", ["David’s songs", "The anointed reigns"], "2 Sam 22–23"),
    ("", ["Temple site", "purchased"], "2 Sam 24"),
    ("TRUE KING", ["God’s king", "God’s house"], "2 Sam 21–24"),
]

LUKE_ACTS = [
    ("OPPRESSION", ["Feels like exile", "Longing for God"], "Luke 1–2"),
    ("", ["Elizabeth + Mary", "bear John + Jesus"], "Luke 1"),
    ("PROPHET", ["John", "prepares the way"], "Luke 1:76–79; 3:1–20"),
    ("", ["Jesus sets out", "for Jerusalem"], "Luke 9:31, 51"),
    ("CROSS = CROWN + THRONE", ["The cross", "Jesus enthroned"], "Luke 23; Acts 2:32–36"),
    ("", ["Resurrection", "and ascension"], "Luke 24; Acts 1"),
    ("SPIRIT", ["The Church", "receives the Spirit"], "Acts 2"),
    ("", ["Nations", "join the kingdom"], "Acts 10–28"),
    ("TRUE KING", ["Right in God’s eyes", "Creation restored"], "Acts 3:19–21"),
]


def samuel_luke_acts():
    parts = [
        text(48, 30, "1 & 2 SAMUEL → LUKE + ACTS", "title"),
        text(48, 51, "The promised king is crowned on a cross; exile becomes restoration", "subtitle"),
    ]
    parts.extend(stacked_layer("1 & 2 SAMUEL", 75, 180, 90, "samuel", SAMUEL_FOR_LUKE, birth_labels=True))
    parts.extend(stacked_layer("LUKE + ACTS", 270, 405, 90, "luke", LUKE_ACTS, birth_labels=True))
    return document(
        "First and Second Samuel compared with Luke and Acts",
        "Two matching arches align Hannah and Mary, Saul's death and Jesus' cross, and David's house with restored creation.",
        "\n".join(parts),
    )


def samuel_kings_luke_acts():
    parts = [
        text(48, 30, "1 & 2 SAMUEL → 1 & 2 KINGS → LUKE + ACTS", "title"),
        text(48, 51, "The exile in Kings becomes the path the gospel takes out from Jerusalem", "subtitle"),
    ]
    parts.extend(stacked_layer("1 & 2 SAMUEL", 67, 135, 60, "samuel", SAMUEL_FOR_LUKE, birth_labels=True))
    parts.extend(stacked_layer("1 & 2 KINGS", 207, 280, 60, "samuel", SAMUEL_KINGS))
    parts.extend(stacked_layer("LUKE + ACTS", 352, 425, 60, "luke", LUKE_ACTS, birth_labels=True))
    return document(
        "First and Second Samuel, Kings, and Luke with Acts",
        "Three matching arches: Samuel, then Kings with its exile, then Luke-Acts, where the gospel goes out from exile.",
        "\n".join(parts),
    )


SAMUEL_KINGS_LUKE_NOTES = """- **Two layers:** Luke-Acts reflects both 1 and 2 Samuel (Hannah and Mary; Saul’s death and Jesus’ cross). The Kings layer sits between them (1 Kgs 8; 2 Kgs 25).
- **Exile:** Kings ends in exile from the land and the temple (2 Kgs 25). Luke shows Jesus set on the way to Jerusalem (Luke 9:51).
- **Spread:** The message goes out from Jerusalem in Acts. The exile becomes the means by which the kingdom spreads (Acts 1:8; 2:32–36).
"""


LUKE_ACTS_NOTES = """- **Oppression and longing:** Both stories open with oppression that feels like exile. God’s people long for him to be with them (Judg 21:25; 1 Sam 1; Luke 1–2).
- **Births and songs:** Hannah bears Samuel; Elizabeth bears John; Mary bears Jesus. Samuel and John prepare the way, while Hannah’s and Mary’s songs announce reversal (1 Sam 1–2; Luke 1–2).
- **The upside-down center:** Saul dies and David’s house rises. Jesus is crowned and enthroned on the cross, not on a royal throne (1 Sam 31; 2 Sam 7; Luke 23; Acts 2:32–36).
- **Exile becomes restoration:** David’s exile and return foreshadow Jesus’ death and resurrection. Apparent exile becomes the path to restoration (2 Sam 15–19; Luke 24).
- **The true King:** Judges ends with no king and everyone doing what is right in their own eyes. Jesus and his Church show what is right in God’s eyes (Judg 21:25; Acts 2:42–47).
- **The kingdom reaches creation:** The Spirit forms a people from the nations. Jesus’ reign aims at the restoration of all things (Acts 2; 3:19–21; 10–28).
"""


STACKED_04_NOTES = """- **Preserved deliverers:** Moses and Samuel are preserved and called before Israel’s public deliverance begins (Exod 1–3; 1 Sam 1–3).
- **God with his people:** The tabernacle and priesthood correspond to the Davidic house and Solomon’s temple at the center (Exod 25–40; 2 Sam 7; 1 Kgs 5–8).
- **Leaders and prophets:** Joshua leads into the land; David receives the kingdom; Elijah and Elisha later confront rebellious kings (Josh 23–24; 1 Kgs 17–2 Kgs 7).
- **Exile:** Judges ends with no king and self-rule; Kings ends with Israel and Judah exiled and the temple destroyed (Judg 21:25; 2 Kgs 17; 25).
"""

STACKED_05_NOTES = """- **A promised family:** Sarah and Isaac begin the line; Jacob is chosen over Esau; Jacob becomes Israel and fathers the twelve tribes (Gen 17–35).
- **Family conflict:** Joseph and Judah preserve the family through rivalry, famine, and the move into Egypt (Gen 37–50).
- **A nation:** Exodus repeats the family pattern on a national scale: deliverance, covenant, tabernacle, land, then the chaos of Judges (Exod 1–Judg 21).
- **A kingdom:** Samuel and Kings repeat it again: Samuel, David, David’s house and the temple, division, prophetic conflict, and exile (1 Sam 1–2 Kgs 25).
- **Typology:** The arcs align recurring themes and turning points. They do not claim that every story beat has the same meaning.
"""


CONTINUOUS_NOTES = """- **Prophet + Priest:** Samuel is born, called, and serves before God. Eli’s corrupt house loses the ark, then Samuel leads its return (1 Sam 1–7).
- **King:** Saul rises and falls. David is chosen, hunted, and made king. God establishes David’s house (1 Sam 8–2 Sam 9).
- **House + Temple:** David’s royal house and Solomon’s temple form the peak. God dwells with his people in the land (2 Sam 7; 21–24; 1 Kgs 1–11).
- **Prophet:** Elijah and Elisha confront rebellious kings and preserve God’s word as the kingdom divides (1 Kgs 12–2 Kgs 7).
- **House exiled:** Israel falls, then Judah falls. The temple is destroyed and the royal line goes into exile (2 Kgs 8–25).
"""


def opening_cycles():
    assert 1 < 31
    axis_y = 400
    x0, x1 = 70.0, 1040.0
    span = 30.0

    def cx(chapter):
        assert 1 <= chapter <= 31
        return x0 + (chapter - 1) * (x1 - x0) / span

    def sweep(xa, ya, xb, yb, peak):
        assert xb > xa and peak <= yb <= ya
        ca = xa + (xb - xa) * 0.26
        cb = xb - (xb - xa) * 0.26
        c1y = peak if yb == ya else ya
        return f"M{xa:.1f},{ya:.1f} C{ca:.1f},{c1y:.1f} {cb:.1f},{peak:.1f} {xb:.1f},{yb:.1f}"

    parts = [
        text(48, 40, "THREE CYCLES", "title"),
        text(48, 65, "God moves the story through three leaders", "subtitle"),
        f'<line class="axis" x1="{x0:.1f}" y1="{axis_y}" x2="{x1:.1f}" y2="{axis_y}"/>',
    ]
    for chapter in (1, 5, 10, 15, 20, 25, 31):
        x = cx(chapter)
        parts.append(f'<line class="tick" x1="{x:.1f}" y1="{axis_y}" x2="{x:.1f}" y2="{axis_y + 7}"/>')
        parts.append(text(x, axis_y + 23, str(chapter), "tick-label"))

    arcs = [
        ("samuel", 1, 25, 90, axis_y, axis_y),
        ("saul", 8, 31, 160, axis_y, axis_y),
        ("david", 16, 31, 176, axis_y, 176),
    ]
    for name, start, end, peak, start_y, end_y in arcs:
        assert start < end
        xa, xb = cx(start), cx(end)
        parts.append(
            f'<path class="arc-{name}" data-leader="{name}" data-start="{start}"'
            f' data-end="{end}" data-start-y="{start_y}" data-peak-y="{peak}"'
            f' data-end-y="{end_y}" d="{sweep(xa, start_y, xb, end_y, peak)}"/>'
        )

    parts += [
        text(462, 100, "PROPHET + PRIEST", "role"),
        text(462, 116, "Samuel · chapters 1–25", "label"),
        text(672, 158, "KING LIKE THE NATIONS", "role"),
        text(672, 174, "Saul · chapters 8–31", "label"),
        text(1035, 132, "GOD’S CHOSEN KING", "role text-end"),
        text(1035, 148, "David on the rise", "label text-end"),
        text(1035, 164, "chapters 16–31", "ref text-end"),
        text(1035, 384, "Saul dies · ch. 31", "label text-end"),
        text(70, 440, "One shared chapter axis · 1 Samuel 1–31", "footer"),
    ]
    return document(
        "The three cycles of 1 Samuel",
        "Three overlapping arcs on one chapter axis show Samuel, Saul, and David across 1 Samuel 1 to 31.",
        "\n".join(parts),
    )


OPENING_02_NOTES = """- **One axis:** Samuel, Saul, and David share one chapter axis, 1 Samuel 1–31.
- **Samuel, chapters 1–25:** The prophet and priest serves across the whole first half of the book.
- **Saul, chapters 8–31:** Saul rises at the people’s demand, then falls and dies at chapter 31.
- **David, chapters 16–31:** David appears late and keeps rising while Saul declines.
"""


def opening_samson_samuel():
    assert -20 < 0 < 20 < 40
    axis_y = 340
    x0, x1 = 70.0, 1040.0

    def cx(year):
        assert -20 <= year <= 40
        return x0 + (year + 20) * (x1 - x0) / 60.0

    def sweep(xa, ya, xb, yb, peak):
        assert xb > xa and peak <= yb <= ya
        ca = xa + (xb - xa) * 0.26
        cb = xb - (xb - xa) * 0.26
        c1y = peak if yb == ya else ya
        return f"M{xa:.1f},{ya:.1f} C{ca:.1f},{c1y:.1f} {cb:.1f},{peak:.1f} {xb:.1f},{yb:.1f}"

    parts = [
        text(48, 40, "SAMSON + SAMUEL", "title"),
        text(48, 65, "Approximate chronology: two births during Eli’s later years", "subtitle"),
        f'<line class="axis" x1="{x0:.1f}" y1="{axis_y}" x2="{x1:.1f}" y2="{axis_y}"/>',
    ]
    for year in (-20, -10, 0, 10, 20, 30, 40):
        x = cx(year)
        parts.append(f'<line class="tick" x1="{x:.1f}" y1="{axis_y}" x2="{x:.1f}" y2="{axis_y - 7}"/>')
        parts.append(text(x, axis_y - 14, str(year), "tick-label"))

    arcs = [
        ("eli", -20, 20, 185, axis_y, axis_y),
        ("samson", 1, 39, 105, axis_y, axis_y),
        ("samuel", 1, 40, 172, axis_y, 172),
    ]
    for name, start, end, peak, start_y, end_y in arcs:
        assert start < end
        xa, xb = cx(start), cx(end)
        parts.append(
            f'<path class="arc-{name if name != "samuel" else "samuel-tl"}" data-leader="{name}"'
            f' data-start-year="{start}" data-end-year="{end}" data-start-y="{start_y}"'
            f' data-peak-y="{peak}" data-end-y="{end_y}"'
            f' d="{sweep(xa, start_y, xb, end_y, peak)}"/>'
        )

    def event(key, year, rows):
        assert key and rows
        x = cx(year)
        body = [f'<circle class="event-point" cx="{x:.1f}" cy="{axis_y}" r="5"/>']
        body.append(f'<line class="tick" x1="{x:.1f}" y1="{axis_y + 6}" x2="{x:.1f}" y2="{rows[0][0] - 9}"/>')
        for y, x, value, css in rows:
            body.append(text(x, y, value, css))
        return f'<g data-event="{key}" data-year="{year}">' + "".join(body) + "</g>"

    parts += [
        text(48, 96, "ELI: 40 YEARS", "book text-start"),
        text(48, 112, "PHILISTINE OPPRESSION: 40 YEARS", "book text-start"),
        text(640, 92, "NAZIRITE JUDGE", "role text-start"),
        text(640, 108, "Samson · birth to death", "label text-start"),
        text(1035, 130, "PROPHET", "role text-end"),
        text(1035, 146, "Samuel · birth to Ebenezer", "label text-end"),
        text(80, 168, "PRIEST + JUDGE", "role text-start"),
        text(80, 184, "Eli · 40 years as judge", "label text-start"),
        event("births", 1, [
            (366, 396, "Births near the same year", "label text-end"),
            (382, 396, "Samson + Samuel", "label text-end"),
            (398, 396, "Barren mothers", "label text-end"),
            (414, 396, "Nazirite parallels", "role text-end"),
        ]),
        event("aphek", 20, [
            (366, 700, "Aphek", "label text-end"),
            (382, 700, "Ark captured", "label text-end"),
            (398, 700, "Eli dies", "label text-end"),
        ]),
        event("dagon-temple", 39, [
            (366, 1008, "Dagon’s temple destroyed", "label text-end"),
            (382, 1008, "year 39", "ref text-end"),
        ]),
        event("ebenezer", 40, [
            (420, 1040, "Ebenezer", "label text-end"),
            (436, 1040, "Mizpah renewal", "label text-end"),
            (452, 1040, "Samuel begins judging", "label text-end"),
            (468, 1040, "Oppression ends", "label text-end"),
        ]),
        text(70, 452, "0 = oppression begins", "label text-start"),
        text(70, 468, "Years relative to Philistine oppression", "ref text-start"),
        text(48, 486, "Chronology: Peter J. Leithart, A Son to Me, pp. 32–35", "footer"),
    ]
    return document(
        "Samson and Samuel within one chronology",
        "Eli's forty years begin about twenty years before the births of Samson and Samuel; the dates are approximate.",
        "\n".join(parts),
    )


OPENING_03_NOTES = """- **Eli:** In this approximate timeline, Eli judges for 40 years, starting about 20 years before the births (1 Sam 4:18).
- **Births:** Samson and Samuel are born near the same year to barren mothers (Judg 13:2–5; 1 Sam 1:2–11).
- **Nazirite parallels:** Samson is called a Nazirite; Hannah vows no razor will touch Samuel’s head (Judg 13:5; 1 Sam 1:11).
- **Battles:** At Aphek, Eli dies and the ark is captured. Near Ebenezer, Samson destroys Dagon’s temple; Samuel leads Israel (1 Sam 4; 7; Judg 16).
"""


OPENING_06_NOTES = """- **Height:** Saul stands head and shoulders taller than the people (1 Sam 9:2; 10:23). He is still shorter than Goliath (1 Sam 17:4). The figures are plain shadows, not to scale.
- **Benjamin:** Saul is a Benjamite from Gibeah. Judges 19–21 move to the Eli, Samson, Saul timeline as a discussion point (Judg 20:47; 1 Sam 10:26).
- **Pharaoh and Moses:** Pharaoh is seen as a god or a son of a god, like the Nephilim and giants (Gen 6:4; Exod 5–14). Moses vs Saul and David: God sends a rescuer, but people choose a king.
- **Choice:** The people choose by height and looks. God chooses by the heart (1 Sam 9:2; 16:7).
"""


def human(x, height, base, css):
    assert height > 0 and base > height
    radius = height / 16
    top = base - height
    body_top = top + 2 * radius + 4
    body_w = height * 0.22
    return (
        f'<circle class="{css}" cx="{x:.1f}" cy="{top + radius:.1f}" r="{radius:.1f}"/>'
        f'<rect class="{css}" x="{x - body_w / 2:.1f}" y="{body_top:.1f}" '
        f'width="{body_w:.1f}" height="{base - body_top:.1f}" rx="6"/>'
    )


def opening_height():
    base = 430
    david_h = 180
    saul_h = david_h * 5 / 4
    goliath_h = 315
    assert david_h < saul_h < goliath_h
    david_top = base - david_h
    saul_top = base - saul_h
    gap_mid = (david_top + saul_top) / 2 + 4
    parts = [
        text(48, 40, "SAUL’S HEIGHT", "title text-start"),
        text(48, 65, "Plain shadow profiles, measured against an Israelite", "subtitle text-start"),
        f'<line class="axis" x1="120" y1="{base}" x2="980" y2="{base}"/>',
        text(48, 120, "PHARAOH AND MOSES", "role text-start"),
        text(48, 142, "Pharaoh: seen as a god", "label text-start"),
        text(48, 158, "or a son of a god, like", "label text-start"),
        text(48, 174, "the Nephilim and giants", "label text-start"),
        text(48, 204, "MOSES vs SAUL and DAVID", "role text-start"),
        text(48, 226, "God sends a rescuer.", "label text-start"),
        text(48, 242, "People choose a king.", "label text-start"),
        f'<line x1="300" y1="{david_top}" x2="515" y2="{david_top}" stroke="#8c877d" stroke-dasharray="4 4"/>',
        f'<line x1="540" y1="{saul_top:.1f}" x2="780" y2="{saul_top:.1f}" stroke="#8c877d" stroke-dasharray="4 4"/>',
        text(400, gap_mid, "HEAD AND SHOULDERS TALLER", "role"),
        text(700, saul_top - 10, "Still smaller than Goliath", "label"),
        text(540, saul_top - 16, "Benjamin", "role"),
        human(260, david_h, base, "fill-david"),
        human(540, saul_h, base, "fill-saul"),
        human(820, goliath_h, base, "fill-samson"),
        text(260, 455, "David", "label"),
        text(260, 472, "an Israelite", "ref"),
        text(540, 455, "Saul", "label"),
        text(540, 472, "Saul: a Benjamite", "ref"),
        text(820, 455, "Goliath", "label"),
        text(820, 472, "about 6 cubits and a span", "ref"),
        text(48, 488, "People’s choice: height and looks. God’s choice: the heart.", "footer text-start"),
        text(1040, 488, "Not to scale", "footer text-end"),
    ]
    return document(
        "Saul's height compared with David and Goliath",
        "Plain shadow profiles: Saul head and shoulders taller than an Israelite, shorter than Goliath. Not to scale.",
        "\n".join(parts),
    )


def main():
    assert ROOT.is_dir()
    outputs = {
        "01-opening-02-cycles.svg": opening_cycles(),
        "01-opening-02-cycles-notes.md": OPENING_02_NOTES,
        "02-opening-03-samson-samuel.svg": opening_samson_samuel(),
        "02-opening-03-samson-samuel-notes.md": OPENING_03_NOTES,
        "03-opening-06-height.svg": opening_height(),
        "03-opening-06-height-notes.md": OPENING_06_NOTES,
        "04-1-samuel.svg": samuel_alone(),
        "05-samuel-inverted.svg": samuel_with_kings(),
        "06-samuel-kings-continuous.svg": continuous_samuel_kings(),
        "06-samuel-kings-continuous-notes.md": CONTINUOUS_NOTES,
        "07-exodus-judges-stacked.svg": exodus_judges_stacked(),
        "07-stacked-notes.md": STACKED_04_NOTES,
        "08-genesis-stacked.svg": genesis_stacked(),
        "08-stacked-notes.md": STACKED_05_NOTES,
        "09-samuel-luke-acts.svg": samuel_luke_acts(),
        "09-samuel-luke-acts-notes.md": LUKE_ACTS_NOTES,
        "10-samuel-kings-luke-acts.svg": samuel_kings_luke_acts(),
        "10-samuel-kings-luke-acts-notes.md": SAMUEL_KINGS_LUKE_NOTES,
    }
    for name, content in outputs.items():
        (ROOT / name).write_text(content, encoding="utf-8")


if __name__ == "__main__":
    main()
