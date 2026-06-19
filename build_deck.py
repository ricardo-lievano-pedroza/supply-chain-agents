"""
build_deck.py
--------------
Generates TMC_Supply_Chain_Control_Tower.pptx — a slide deck presenting the
agentic AI solution, mirroring the "Project Overview" tab of app.py.

Run:
    python build_deck.py
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn

from glossary import GLOSSARY

# ---------------------------------------------------------------------------
# Palette
# ---------------------------------------------------------------------------
NAVY = RGBColor(0x0F, 0x2A, 0x44)
TEAL = RGBColor(0x10, 0x9C, 0x8C)
ORANGE = RGBColor(0xE0, 0x6C, 0x2D)
LIGHT_BG = RGBColor(0xF4, 0xF6, 0xF8)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
DARK_TEXT = RGBColor(0x22, 0x28, 0x30)
GRAY_TEXT = RGBColor(0x5A, 0x63, 0x6E)
RED = RGBColor(0xC0, 0x39, 0x2B)

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)

prs = Presentation()
prs.slide_width = SLIDE_W
prs.slide_height = SLIDE_H
BLANK = prs.slide_layouts[6]


def add_slide():
    slide = prs.slides.add_slide(BLANK)
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SLIDE_W, SLIDE_H)
    bg.fill.solid()
    bg.fill.fore_color.rgb = WHITE
    bg.line.fill.background()
    bg.shadow.inherit = False
    bg_el = bg._element
    bg_el.getparent().remove(bg_el)
    slide.shapes._spTree.insert(2, bg_el)
    return slide


def add_header(slide, kicker, title):
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SLIDE_W, Inches(1.15))
    bar.fill.solid()
    bar.fill.fore_color.rgb = NAVY
    bar.line.fill.background()
    bar.shadow.inherit = False

    accent = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, Inches(1.15), Inches(0.12), Inches(0.0))
    accent_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, Inches(1.15), SLIDE_W, Pt(4))
    accent_bar.fill.solid()
    accent_bar.fill.fore_color.rgb = TEAL
    accent_bar.line.fill.background()
    accent_bar.shadow.inherit = False

    tb = slide.shapes.add_textbox(Inches(0.55), Inches(0.12), Inches(11.5), Inches(0.95))
    tf = tb.text_frame
    tf.word_wrap = True
    p0 = tf.paragraphs[0]
    p0.text = kicker.upper()
    p0.font.size = Pt(13)
    p0.font.bold = True
    p0.font.color.rgb = TEAL
    p0.font.name = "Calibri"

    p1 = tf.add_paragraph()
    p1.text = title
    p1.font.size = Pt(28)
    p1.font.bold = True
    p1.font.color.rgb = WHITE
    p1.font.name = "Calibri"
    return slide


def textbox(slide, left, top, width, height, lines, align=PP_ALIGN.LEFT, anchor=None):
    """lines: list of (text, size, bold, color, bullet, space_after)"""
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    if anchor:
        tf.vertical_anchor = anchor
    first = True
    for item in lines:
        text, size, bold, color, bullet, space_after = item
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.alignment = align
        p.space_after = Pt(space_after)
        run_prefix = "•  " if bullet else ""
        p.text = run_prefix + text
        p.font.size = Pt(size)
        p.font.bold = bold
        p.font.color.rgb = color
        p.font.name = "Calibri"
    return tb


def card(slide, left, top, width, height, fill=LIGHT_BG, line_color=None, radius=True):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(shape_type, left, top, width, height)
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill
    if line_color:
        shp.line.color.rgb = line_color
        shp.line.width = Pt(1)
    else:
        shp.line.fill.background()
    shp.shadow.inherit = False
    try:
        shp.adjustments[0] = 0.06
    except Exception:
        pass
    return shp


def footer(slide, n):
    tb = slide.shapes.add_textbox(Inches(0.55), Inches(7.15), Inches(8), Inches(0.3))
    p = tb.text_frame.paragraphs[0]
    p.text = "TMC Supply Chain Control Tower — Agentic AI Demo (CrewAI × Gemini)"
    p.font.size = Pt(9)
    p.font.color.rgb = GRAY_TEXT
    tb2 = slide.shapes.add_textbox(Inches(12.3), Inches(7.15), Inches(0.6), Inches(0.3))
    p2 = tb2.text_frame.paragraphs[0]
    p2.text = str(n)
    p2.font.size = Pt(9)
    p2.font.color.rgb = GRAY_TEXT
    p2.alignment = PP_ALIGN.RIGHT


# ===========================================================================
# Slide 1 — Title
# ===========================================================================
s = add_slide()
band = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SLIDE_W, SLIDE_H)
band.fill.solid()
band.fill.fore_color.rgb = NAVY
band.line.fill.background()
band.shadow.inherit = False

accent = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, Inches(4.55), SLIDE_W, Pt(4))
accent.fill.solid()
accent.fill.fore_color.rgb = TEAL
accent.line.fill.background()
accent.shadow.inherit = False

textbox(
    s, Inches(0.9), Inches(2.6), Inches(11.5), Inches(0.6),
    [("SUPPLY CHAIN VOLATILITY & RISK — AGENTIC AI SOLUTION", 16, True, TEAL, False, 0)],
)
textbox(
    s, Inches(0.9), Inches(3.05), Inches(11.5), Inches(1.4),
    [("TMC Supply Chain Control Tower", 44, True, WHITE, False, 6),
     ("A multi-agent system that turns fragmented logistics data into predictive,\ndollar-justified action — built with CrewAI and Google Gemini", 18, False, RGBColor(0xCF, 0xD8, 0xE2), False, 0)],
)
textbox(
    s, Inches(0.9), Inches(6.6), Inches(8), Inches(0.5),
    [("Titan Manufacturing Corporation — Case Study, Section 2", 13, False, RGBColor(0x9F, 0xB3, 0xC4), False, 0)],
)

# ===========================================================================
# Slide 2 — The Problem
# ===========================================================================
s = add_slide()
add_header(s, "01 · The Problem", "TMC's supply chain is reactive, by design")
textbox(
    s, Inches(0.55), Inches(1.45), Inches(11.5), Inches(0.5),
    [("Visibility stops at Tier-1 suppliers, and the data needed to see trouble coming is scattered across systems nobody reads together.", 15, False, DARK_TEXT, False, 0)],
)

rows = [
    ("Supplier delays +28%, $14M/quarter in line stoppages", "No real-time ETA prediction"),
    ("Tier-2 issues found only after production stalls", "No visibility beyond Tier-1"),
    ("Expedited logistics spend +52%", "Reactive, not predictive, decisions"),
    ("Data lives in email, EDI, and spreadsheets", "Fragmented, siloed operational data"),
]
top = Inches(2.15)
row_h = Inches(1.05)
col1_w = Inches(6.6)
col2_w = Inches(5.15)
left1 = Inches(0.55)
left2 = Inches(7.25)

hdr1 = card(s, left1, top, col1_w, Inches(0.55), fill=NAVY, radius=False)
textbox(s, left1 + Inches(0.2), top + Inches(0.08), col1_w - Inches(0.4), Inches(0.4),
        [("SYMPTOM", 13, True, WHITE, False, 0)])
hdr2 = card(s, left2, top, col2_w, Inches(0.55), fill=NAVY, radius=False)
textbox(s, left2 + Inches(0.2), top + Inches(0.08), col2_w - Inches(0.4), Inches(0.4),
        [("ROOT CAUSE", 13, True, WHITE, False, 0)])

y = top + Inches(0.55)
for i, (symptom, cause) in enumerate(rows):
    fill = LIGHT_BG if i % 2 == 0 else WHITE
    card(s, left1, y, col1_w, row_h, fill=fill, radius=False)
    card(s, left2, y, col2_w, row_h, fill=fill, radius=False)
    textbox(s, left1 + Inches(0.2), y + Inches(0.12), col1_w - Inches(0.4), Inches(0.8),
            [(symptom, 13.5, True, RED, False, 0)])
    textbox(s, left2 + Inches(0.2), y + Inches(0.12), col2_w - Inches(0.4), Inches(0.8),
            [(cause, 13.5, False, DARK_TEXT, False, 0)])
    y += row_h
footer(s, 2)

# ===========================================================================
# Slide 3 — The Impact
# ===========================================================================
s = add_slide()
add_header(s, "02 · The Impact", "TMC pays twice for the same blind spot")

metrics = [
    ("$14M / quarter", "Line stoppage cost", RED),
    ("+28%", "Supplier delay increase", ORANGE),
    ("+52%", "Expedited freight spend increase", ORANGE),
]
m_w = Inches(3.6)
gap = Inches(0.45)
start_left = Inches(0.55)
for i, (big, label, color) in enumerate(metrics):
    left = start_left + i * (m_w + gap)
    card(s, left, Inches(1.55), m_w, Inches(1.9), fill=LIGHT_BG, line_color=RGBColor(0xDD, 0xE3, 0xE8))
    textbox(s, left, Inches(1.75), m_w, Inches(0.9),
            [(big, 34, True, color, False, 0)], align=PP_ALIGN.CENTER)
    textbox(s, left + Inches(0.2), Inches(2.65), m_w - Inches(0.4), Inches(0.7),
            [(label, 13.5, False, GRAY_TEXT, False, 0)], align=PP_ALIGN.CENTER)

textbox(
    s, Inches(0.55), Inches(3.85), Inches(11.5), Inches(2.5),
    [("Every quarter, TMC pays twice: once in stoppages it didn't see coming, and again in panic-priced "
      "freight to unwind the damage. Both costs trace back to the same root cause — nobody connects the dots "
      "across data sources fast enough to act before the line stops.", 16, False, DARK_TEXT, False, 0)],
)
footer(s, 3)

# ===========================================================================
# Slide 4 — The Opportunity
# ===========================================================================
s = add_slide()
add_header(s, "03 · The Opportunity", "The data already exists — nothing reads it together")
textbox(
    s, Inches(0.55), Inches(1.5), Inches(11.5), Inches(1.6),
    [("None of TMC's raw data is actually missing — it already lives in the EDI feed, in supplier emails, "
      "in a spreadsheet someone maintains by hand. What's missing is a system that reads all of it, "
      "continuously, and reasons across it the way a tireless senior analyst would.", 16, False, DARK_TEXT, False, 0)],
)
card(s, Inches(0.55), Inches(3.3), Inches(11.5), Inches(2.6), fill=NAVY)
textbox(
    s, Inches(1.0), Inches(3.65), Inches(10.6), Inches(2.0),
    [
        ("That's a natural fit for an agentic LLM system:", 16, True, TEAL, False, 14),
        ("Each data source becomes a tool an agent can call on demand.", 14.5, False, WHITE, True, 8),
        ("Each reasoning step becomes a specialised agent with a narrow job.", 14.5, False, WHITE, True, 8),
        ("The chain of agents turns fragmented facts into a ranked, dollar-quantified action plan.", 14.5, False, WHITE, True, 0),
    ],
)
footer(s, 4)

# ===========================================================================
# Slide 5 — What the agents solve (4 options)
# ===========================================================================
s = add_slide()
add_header(s, "04 · What the Agents Solve", "Four agentic patterns, combined into one crew")

options = [
    ("A", "Control Tower", "All four symptoms", "Recommend (human-in-the-loop)", "This demo", TEAL),
    ("B", "N-Tier Visibility", "Hidden Tier-2 risk", "Detect & alert", "Built into Agent 2", ORANGE),
    ("C", "ETA / Expedite", "Freight spend + stoppages", "Recommend / auto-decide", "Built into Agents 3-4", ORANGE),
    ("D", "Alternate Sourcing", "Stoppages", "Recommend & draft PO", "Built into Agent 4", ORANGE),
]
o_w = Inches(2.78)
o_gap = Inches(0.18)
o_left = Inches(0.55)
o_top = Inches(1.55)
o_h = Inches(4.6)
for i, (letter, name, targets, autonomy, note, color) in enumerate(options):
    left = o_left + i * (o_w + o_gap)
    card(s, left, o_top, o_w, o_h, fill=LIGHT_BG, line_color=RGBColor(0xDD, 0xE3, 0xE8))
    badge = s.shapes.add_shape(MSO_SHAPE.OVAL, left + Inches(0.18), o_top + Inches(0.18), Inches(0.55), Inches(0.55))
    badge.fill.solid()
    badge.fill.fore_color.rgb = color
    badge.line.fill.background()
    badge.shadow.inherit = False
    bp = badge.text_frame.paragraphs[0]
    bp.text = letter
    bp.font.size = Pt(20)
    bp.font.bold = True
    bp.font.color.rgb = WHITE
    bp.alignment = PP_ALIGN.CENTER
    textbox(s, left + Inches(0.18), o_top + Inches(0.9), o_w - Inches(0.36), Inches(0.6),
            [(name, 16, True, NAVY, False, 0)])
    textbox(s, left + Inches(0.18), o_top + Inches(1.55), o_w - Inches(0.36), Inches(2.5),
            [("Targets", 11, True, GRAY_TEXT, False, 2),
             (targets, 13, False, DARK_TEXT, False, 14),
             ("Autonomy", 11, True, GRAY_TEXT, False, 2),
             (autonomy, 13, False, DARK_TEXT, False, 14),
             (note, 12, True, color, False, 0)])
footer(s, 5)

# ===========================================================================
# Slide 6 — Architecture (agent pipeline)
# ===========================================================================
s = add_slide()
add_header(s, "05 · Agentic System Architecture", "CrewAI · sequential process · 4 specialised agents")
textbox(
    s, Inches(0.55), Inches(1.4), Inches(11.5), Inches(0.7),
    [("Each agent has its own role/goal/backstory and a subset of tools, and shares one Gemini LLM client. "
      "Tasks run in a fixed order; each task's output is passed forward as context.", 14, False, DARK_TEXT, False, 0)],
)

agents = [
    ("🗂️", "Data Aggregator", "Unifies the EDI feed, supplier emails, and spreadsheet into one view."),
    ("🔗", "Tier-2 Risk Analyst", "Maps Tier-1 → Tier-2 dependencies and flags concentration risk."),
    ("📉", "Disruption Forecaster", "Checks ETA risk against plant buffers and quantifies $ exposure."),
    ("🛠️", "Mitigation Planner", "Recommends reroute / alternate-source / expedite, with $ rationale."),
]
a_w = Inches(2.6)
a_gap = Inches(0.42)
a_left = Inches(0.55)
a_top = Inches(2.5)
a_h = Inches(3.4)
for i, (icon, name, desc) in enumerate(agents):
    left = a_left + i * (a_w + a_gap)
    card(s, left, a_top, a_w, a_h, fill=WHITE, line_color=TEAL)
    bar = card(s, left, a_top, a_w, Inches(0.55), fill=NAVY, radius=False)
    textbox(s, left, a_top + Inches(0.08), a_w, Inches(0.4),
            [(f"{icon}  Agent {i+1}", 14, True, WHITE, False, 0)], align=PP_ALIGN.CENTER)
    textbox(s, left + Inches(0.18), a_top + Inches(0.75), a_w - Inches(0.36), Inches(0.7),
            [(name, 14.5, True, NAVY, False, 0)])
    textbox(s, left + Inches(0.18), a_top + Inches(1.5), a_w - Inches(0.36), Inches(1.8),
            [(desc, 12.5, False, GRAY_TEXT, False, 0)])
    if i < len(agents) - 1:
        arrow_left = left + a_w + Inches(0.04)
        arrow = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, arrow_left, a_top + Inches(1.5), Inches(0.34), Inches(0.4))
        arrow.fill.solid()
        arrow.fill.fore_color.rgb = TEAL
        arrow.line.fill.background()
        arrow.shadow.inherit = False
textbox(s, Inches(0.55), Inches(6.15), Inches(11.5), Inches(0.5),
        [("Process.sequential — output of each agent becomes context for the next", 12.5, True, GRAY_TEXT, False, 0)],
        align=PP_ALIGN.CENTER)
footer(s, 6)

# ===========================================================================
# Slide 7 — Tools table
# ===========================================================================
s = add_slide()
add_header(s, "05 · Agentic System Architecture", "Tools — mock data today, live systems at deployment")

tool_rows = [
    ("read_edi_feed", "Aggregator, Forecaster", "mock_data.EDI_SHIPMENTS", "EDI/X12 feed or TMS API"),
    ("read_supplier_emails", "Aggregator, Tier-2 Analyst", "mock_data.SUPPLIER_EMAILS", "Mailbox ingestion + NLP extraction"),
    ("read_supplier_spreadsheet", "Aggregator, Tier-2 Analyst", "mock_data.SUPPLIER_SPREADSHEET", "ERP/SRM Tier-1→Tier-2 export"),
    ("read_plant_buffers", "Forecaster, Mitigation Planner", "mock_data.PLANT_BUFFERS", "MES/ERP inventory & downtime tables"),
    ("read_alternate_suppliers", "Mitigation Planner", "mock_data.ALTERNATE_SUPPLIERS", "Supplier qualification / SRM database"),
]
headers = ["Tool", "Used by", "Mock source today", "Real source at deployment"]
col_widths = [Inches(2.7), Inches(2.7), Inches(3.0), Inches(3.35)]
t_left = Inches(0.55)
t_top = Inches(1.5)
row_h2 = Inches(0.78)
hdr_h = Inches(0.55)

x = t_left
for w, htext in zip(col_widths, headers):
    card(s, x, t_top, w, hdr_h, fill=NAVY, radius=False)
    textbox(s, x + Inches(0.12), t_top + Inches(0.1), w - Inches(0.24), Inches(0.4),
            [(htext, 12.5, True, WHITE, False, 0)])
    x += w

y = t_top + hdr_h
for i, row in enumerate(tool_rows):
    fill = LIGHT_BG if i % 2 == 0 else WHITE
    x = t_left
    for w, val in zip(col_widths, row):
        card(s, x, y, w, row_h2, fill=fill, radius=False)
        textbox(s, x + Inches(0.12), y + Inches(0.1), w - Inches(0.24), Inches(0.6),
                [(val, 11.5, (val == row[0]), DARK_TEXT, False, 0)])
        x += w
    y += row_h2

textbox(
    s, Inches(0.55), y + Inches(0.25), Inches(11.5), Inches(0.9),
    [("Each tool is a plain Python function exposed to the LLM as a function-calling schema. The agent decides "
      "when to call it; swapping mock JSON for a real API/database call requires no change to the agents or tasks.",
      12, False, GRAY_TEXT, False, 0)],
)
footer(s, 7)

# ===========================================================================
# Slide 8 — The LLM
# ===========================================================================
s = add_slide()
add_header(s, "06 · The LLM", "What it is, and how it's used")

llm_points = [
    ("Model", "Google Gemini via CrewAI's LLM wrapper (LiteLLM under the hood) — gemini-2.5-flash by default, "
              "or gemini-2.5-flash-lite for higher free-tier rate limits. Gemini Pro is paid-only, so the demo "
              "targets the free tier (no credit card)."),
    ("Temperature 0.3", "Kept low because this is operational reasoning (cost math, risk ranking), not creative "
                          "writing — consistency across runs matters more than variety."),
    ("One shared client, four personas", "All four agents call the same Gemini model and client; what "
                                           "differentiates them is role/goal/backstory and which tools they can call."),
    ("How each call is made", "CrewAI runs a ReAct-style loop per task: the agent gets its role/goal/backstory, the "
                                "task description, upstream task outputs as context, and its tools' JSON schemas. "
                                "The LLM decides turn-by-turn whether to call a tool or produce the final answer. "
                                "Process.sequential fixes the order: Aggregate → Tier-2 → Forecast → Mitigate."),
]
y = Inches(1.5)
for title, body in llm_points:
    h = Inches(1.3) if len(body) > 160 else Inches(1.0)
    card(s, Inches(0.55), y, Inches(11.5), h, fill=LIGHT_BG, line_color=RGBColor(0xDD, 0xE3, 0xE8))
    textbox(s, Inches(0.8), y + Inches(0.12), Inches(2.6), h - Inches(0.2),
            [(title, 14, True, TEAL, False, 0)])
    textbox(s, Inches(3.5), y + Inches(0.12), Inches(8.3), h - Inches(0.2),
            [(body, 12.5, False, DARK_TEXT, False, 0)])
    y += h + Inches(0.18)
footer(s, 8)

# ===========================================================================
# Slide 9 — Memory
# ===========================================================================
s = add_slide()
add_header(s, "07 · Memory", "Today vs. at deployment")

half_w = Inches(5.6)
left_a = Inches(0.55)
left_b = Inches(6.45)
top_m = Inches(1.5)
h_m = Inches(5.3)

card(s, left_a, top_m, half_w, h_m, fill=LIGHT_BG, line_color=RGBColor(0xDD, 0xE3, 0xE8))
textbox(s, left_a + Inches(0.25), top_m + Inches(0.2), half_w - Inches(0.5), Inches(0.5),
        [("TODAY (this demo)", 15, True, GRAY_TEXT, False, 0)])
textbox(
    s, left_a + Inches(0.25), top_m + Inches(0.85), half_w - Inches(0.5), Inches(4.3),
    [
        ("No persistent memory — each run is stateless; re-running re-reads the mock data from a blank slate.",
         13, False, DARK_TEXT, True, 14),
        ("The only \"memory\" in play is CrewAI's task context: each task's output is passed forward to the "
         "next task within a single sequential run, then discarded.", 13, False, DARK_TEXT, True, 14),
        ("No vector store, no database, no recollection of a previous day's run.", 13, False, DARK_TEXT, True, 0),
    ],
)

card(s, left_b, top_m, half_w, h_m, fill=NAVY)
textbox(s, left_b + Inches(0.25), top_m + Inches(0.2), half_w - Inches(0.5), Inches(0.5),
        [("AT DEPLOYMENT, THIS WOULD ADD", 15, True, TEAL, False, 0)])
textbox(
    s, left_b + Inches(0.25), top_m + Inches(0.85), half_w - Inches(0.5), Inches(4.3),
    [
        ("Short-term memory — RAG-backed working memory (CrewAI Memory, e.g. backed by Chroma) so the crew "
         "recalls earlier steps within a longer monitoring session.", 13, False, WHITE, True, 12),
        ("Entity memory — persistent records for recurring entities (suppliers, parts, plants), so risk history "
         "accumulates across runs instead of being rediscovered.", 13, False, WHITE, True, 12),
        ("Long-term memory — a vector store of past disruptions and mitigations that worked, so recommendations "
         "improve over time.", 13, False, WHITE, True, 12),
        ("A live data store replacing the mock module, since a real Control Tower runs continuously.",
         13, False, WHITE, True, 0),
    ],
)
footer(s, 9)

# ===========================================================================
# Slide 10 — How agents are meant to be used
# ===========================================================================
s = add_slide()
add_header(s, "08 · How These Agents Are Used", "From demo button to standing operations")

usage = [
    ("Trigger", "Scheduled (e.g. every few hours) or event-driven (new EDI update, new supplier email, "
                  "inventory dip) rather than run manually — this demo's \"click to run\" button stands in for that scheduler."),
    ("Human-in-the-loop", "The crew's output is a recommendation — an executive brief with dollar-justified "
                            "actions — not an autonomous purchase order. A human approves before money moves or a supplier is switched."),
    ("Escalation path", "The Mitigation Planner's recommendation can hand off to a procurement system to draft "
                          "(not auto-send) a PO, keeping a human approval gate exactly where Option D in the case study calls for one."),
    ("Extending the crew", "Swap any one mock tool for a real integration without touching the agents/tasks, or "
                             "add further crews (Predictive Maintenance, Robotics Coordination) and orchestrate them alongside this one."),
]
y = Inches(1.55)
for title, body in usage:
    card(s, Inches(0.55), y, Inches(11.5), Inches(1.18), fill=LIGHT_BG, line_color=RGBColor(0xDD, 0xE3, 0xE8))
    textbox(s, Inches(0.8), y + Inches(0.14), Inches(2.6), Inches(0.9),
            [(title, 14, True, TEAL, False, 0)])
    textbox(s, Inches(3.5), y + Inches(0.14), Inches(8.3), Inches(0.95),
            [(body, 12, False, DARK_TEXT, False, 0)])
    y += Inches(1.18) + Inches(0.14)
footer(s, 10)

# ===========================================================================
# Slide 11 — Conclusion & expected impact
# ===========================================================================
s = add_slide()
add_header(s, "09 · Conclusion & Expected Impact", "One fix for four symptoms")

textbox(
    s, Inches(0.55), Inches(1.5), Inches(11.5), Inches(1.1),
    [("This demo shows that TMC's four pain points — late visibility, hidden Tier-2 concentration risk, "
      "reactive expediting, and fragmented data — share one fix: a standing multi-agent system that reads "
      "every data source continuously and reasons across them before the line stops, not after.",
      15, False, DARK_TEXT, False, 0)],
)

impacts = [
    ("Root-cause visibility", "Surfacing Tier-2 concentration risk before a disruption — not after a stall — directly attacks the $14M/quarter stoppage cost."),
    ("Quantified decisions", "Expedite-vs-wait decisions backed by dollar math, instead of reflexive expediting, target the +52% freight spend increase."),
    ("Unified view", "One picture across EDI, email, and spreadsheets removes the lag between \"a supplier emailed a warning\" and \"the plant knows about it.\""),
    ("Actionable trust", "Every recommendation carries a dollar rationale, so leadership can act — or decline to act — with the trade-off already quantified."),
]
i_w = Inches(5.6)
i_gap = Inches(0.3)
i_h = Inches(2.0)
positions = [(Inches(0.55), Inches(2.85)), (Inches(6.45), Inches(2.85)),
             (Inches(0.55), Inches(5.05)), (Inches(6.45), Inches(5.05))]
for (left, top), (title, body) in zip(positions, impacts):
    card(s, left, top, i_w, i_h, fill=LIGHT_BG, line_color=RGBColor(0xDD, 0xE3, 0xE8))
    bullet = s.shapes.add_shape(MSO_SHAPE.OVAL, left + Inches(0.22), top + Inches(0.2), Inches(0.16), Inches(0.16))
    bullet.fill.solid()
    bullet.fill.fore_color.rgb = TEAL
    bullet.line.fill.background()
    bullet.shadow.inherit = False
    textbox(s, left + Inches(0.5), top + Inches(0.12), i_w - Inches(0.7), Inches(0.5),
            [(title, 14.5, True, NAVY, False, 0)])
    textbox(s, left + Inches(0.25), top + Inches(0.6), i_w - Inches(0.5), Inches(1.3),
            [(body, 12.5, False, DARK_TEXT, False, 0)])
footer(s, 11)

# ===========================================================================
# Appendix — Glossary (paginated, ~10 terms per slide, 2 columns)
# ===========================================================================
TERMS_PER_SLIDE = 10
slide_no = 11

for category, terms in GLOSSARY:
    for page_start in range(0, len(terms), TERMS_PER_SLIDE):
        page = terms[page_start:page_start + TERMS_PER_SLIDE]
        slide_no += 1
        s = add_slide()
        suffix = " (cont.)" if page_start > 0 else ""
        add_header(s, "Appendix · Glossary", category + suffix)

        col_w = Inches(5.6)
        col_gap = Inches(0.3)
        col_left = [Inches(0.55), Inches(0.55) + col_w + col_gap]
        half = (len(page) + 1) // 2
        columns = [page[:half], page[half:]]

        for col_terms, left in zip(columns, col_left):
            y = Inches(1.55)
            for term, definition in col_terms:
                h = Inches(0.95) if len(definition) > 110 else Inches(0.75)
                textbox(
                    s, left, y, col_w, h,
                    [(term, 13, True, TEAL, False, 1),
                     (definition, 11.5, False, DARK_TEXT, False, 0)],
                )
                y += h + Inches(0.12)
        footer(s, slide_no)

prs.save("TMC_Supply_Chain_Control_Tower.pptx")
print(f"Saved TMC_Supply_Chain_Control_Tower.pptx ({len(prs.slides)} slides)")
