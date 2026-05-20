#!/usr/bin/env python3
"""Generate Blake's AI Brain walkthrough PDF in MBS Architectural brand style."""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white, black
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, PageBreak, KeepTogether, NextPageTemplate
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
from reportlab.platypus import BaseDocTemplate, Frame, PageTemplate
from reportlab.lib import colors
import os

OUTPUT_PATH = "/Users/blakeproud/Desktop/Blakes claude folder/Blakes AI Brain — User Guide v2.pdf"

# ─── MBS Brand Colours ────────────────────────────────────────────────────────
DARK       = HexColor("#1A1A1A")   # Near black — primary
CHARCOAL   = HexColor("#2C2C2C")   # Section headers
ACCENT     = HexColor("#C4A46B")   # Warm architectural bronze/gold
MID_GREY   = HexColor("#6B6869")   # Secondary text
LIGHT_GREY = HexColor("#F0EDE8")   # Page backgrounds / table rows
OFF_WHITE  = HexColor("#FAFAF8")   # Card backgrounds
RULE_GREY  = HexColor("#D4D0C8")   # Horizontal rules
CODE_BG    = HexColor("#1E1E1E")   # Code block backgrounds
CODE_TEXT  = HexColor("#A8D4A8")   # Code text (green on dark)

W, H = A4

# ─── Document Setup ────────────────────────────────────────────────────────────
doc = BaseDocTemplate(
    OUTPUT_PATH,
    pagesize=A4,
    leftMargin=18*mm,
    rightMargin=18*mm,
    topMargin=22*mm,
    bottomMargin=20*mm,
    title="Blake's AI Brain — User Guide",
    author="MBS Architectural",
)

content_width = W - 36*mm

def header_footer(canvas, doc):
    canvas.saveState()
    # Top accent bar
    canvas.setFillColor(DARK)
    canvas.rect(0, H - 10*mm, W, 10*mm, fill=1, stroke=0)
    # MBS brand mark in top bar
    canvas.setFillColor(ACCENT)
    canvas.setFont("Helvetica-Bold", 8)
    canvas.drawString(18*mm, H - 6.5*mm, "MBS ARCHITECTURAL")
    canvas.setFillColor(white)
    canvas.setFont("Helvetica", 7.5)
    canvas.drawRightString(W - 18*mm, H - 6.5*mm, "AI BRAIN — USER GUIDE")
    # Bottom rule
    canvas.setStrokeColor(ACCENT)
    canvas.setLineWidth(1.2)
    canvas.line(18*mm, 14*mm, W - 18*mm, 14*mm)
    # Page number
    canvas.setFillColor(MID_GREY)
    canvas.setFont("Helvetica", 7.5)
    canvas.drawCentredString(W / 2, 8*mm, str(doc.page))
    canvas.restoreState()

def cover_page(canvas, doc):
    canvas.saveState()
    # Full dark background
    canvas.setFillColor(DARK)
    canvas.rect(0, 0, W, H, fill=1, stroke=0)
    # Accent block top
    canvas.setFillColor(ACCENT)
    canvas.rect(0, H - 28*mm, W, 28*mm, fill=1, stroke=0)
    # MBS logo text in accent bar
    canvas.setFillColor(DARK)
    canvas.setFont("Helvetica-Bold", 13)
    canvas.drawString(18*mm, H - 17*mm, "MBS ARCHITECTURAL")
    # Vertical accent bar left
    canvas.setFillColor(ACCENT)
    canvas.rect(14*mm, 60*mm, 2.5*mm, 140*mm, fill=1, stroke=0)
    # Main title
    canvas.setFillColor(white)
    canvas.setFont("Helvetica-Bold", 38)
    canvas.drawString(24*mm, H - 80*mm, "BLAKE'S")
    canvas.drawString(24*mm, H - 110*mm, "AI BRAIN")
    # Subtitle
    canvas.setFillColor(ACCENT)
    canvas.setFont("Helvetica-Bold", 14)
    canvas.drawString(24*mm, H - 128*mm, "USER GUIDE & REFERENCE")
    # Divider
    canvas.setStrokeColor(RULE_GREY)
    canvas.setLineWidth(0.5)
    canvas.line(24*mm, H - 138*mm, W - 18*mm, H - 138*mm)
    # Description
    canvas.setFillColor(HexColor("#A8A4A0"))
    canvas.setFont("Helvetica", 10)
    lines = [
        "How to use your persistent AI operating system —",
        "commands, Telegram access, brain structure,",
        "and daily workflow."
    ]
    y = H - 152*mm
    for line in lines:
        canvas.drawString(24*mm, y, line)
        y -= 6*mm
    # Bottom footer
    canvas.setFillColor(HexColor("#3A3A3A"))
    canvas.rect(0, 0, W, 22*mm, fill=1, stroke=0)
    canvas.setFillColor(RULE_GREY)
    canvas.setFont("Helvetica", 8)
    canvas.drawString(18*mm, 8*mm, "CONFIDENTIAL — BLAKE PROUD / MBS ARCHITECTURAL")
    canvas.drawRightString(W - 18*mm, 8*mm, "2026")
    canvas.restoreState()

# ─── Page Templates ────────────────────────────────────────────────────────────
frame_cover = Frame(0, 0, W, H, leftPadding=0, rightPadding=0,
                    topPadding=0, bottomPadding=0)
frame_body  = Frame(18*mm, 20*mm, content_width, H - 42*mm,
                    leftPadding=0, rightPadding=0,
                    topPadding=2*mm, bottomPadding=2*mm)

doc.addPageTemplates([
    PageTemplate(id="Cover", frames=[frame_cover], onPage=cover_page),
    PageTemplate(id="Body",  frames=[frame_body],  onPage=header_footer),
])

# ─── Styles ────────────────────────────────────────────────────────────────────
styles = getSampleStyleSheet()

def S(name, **kw):
    return ParagraphStyle(name, **kw)

sty_h1 = S("H1",
    fontName="Helvetica-Bold", fontSize=20, textColor=DARK,
    spaceAfter=4*mm, spaceBefore=6*mm, leading=24)

sty_h2 = S("H2",
    fontName="Helvetica-Bold", fontSize=13, textColor=DARK,
    spaceAfter=2*mm, spaceBefore=5*mm, leading=17, borderPad=0)

sty_h3 = S("H3",
    fontName="Helvetica-Bold", fontSize=10, textColor=CHARCOAL,
    spaceAfter=1.5*mm, spaceBefore=3*mm, leading=14)

sty_body = S("Body",
    fontName="Helvetica", fontSize=9.5, textColor=CHARCOAL,
    spaceAfter=2*mm, leading=14)

sty_caption = S("Caption",
    fontName="Helvetica-Oblique", fontSize=8.5, textColor=MID_GREY,
    spaceAfter=1*mm, leading=12)

sty_code = S("Code",
    fontName="Courier", fontSize=8.5, textColor=CODE_TEXT,
    backColor=CODE_BG, spaceAfter=1*mm, leading=13,
    leftIndent=4*mm, rightIndent=4*mm, spaceBefore=1*mm)

sty_bullet = S("Bullet",
    fontName="Helvetica", fontSize=9.5, textColor=CHARCOAL,
    spaceAfter=1.2*mm, leading=14, leftIndent=5*mm,
    bulletIndent=0, bulletFontName="Helvetica", bulletFontSize=9.5)

sty_label = S("Label",
    fontName="Helvetica-Bold", fontSize=8, textColor=white,
    alignment=TA_CENTER, leading=11)

sty_toc_title = S("TOCTitle",
    fontName="Helvetica-Bold", fontSize=10, textColor=DARK, leading=14)

sty_toc_page = S("TOCPage",
    fontName="Helvetica", fontSize=9, textColor=MID_GREY,
    alignment=TA_RIGHT, leading=14)

def rule():
    return HRFlowable(width="100%", thickness=0.8, color=RULE_GREY, spaceAfter=3*mm, spaceBefore=1*mm)

def accent_rule():
    return HRFlowable(width="100%", thickness=2, color=ACCENT, spaceAfter=3*mm, spaceBefore=0)

def section_header(text):
    """Styled section header with accent left-bar via table."""
    bar = Table(
        [[Paragraph(text, sty_h1)]],
        colWidths=[content_width],
    )
    bar.setStyle(TableStyle([
        ("LEFTPADDING",  (0,0), (-1,-1), 8),
        ("RIGHTPADDING", (0,0), (-1,-1), 0),
        ("TOPPADDING",   (0,0), (-1,-1), 5),
        ("BOTTOMPADDING",(0,0), (-1,-1), 5),
        ("LINEBEFORE",   (0,0), (0,-1), 4, ACCENT),
        ("BACKGROUND",   (0,0), (-1,-1), LIGHT_GREY),
    ]))
    return bar

def cmd_table(rows, col_widths=None):
    """Two-column command reference table."""
    if col_widths is None:
        col_widths = [50*mm, content_width - 50*mm]
    hdr = [
        Paragraph("COMMAND", S("TH", fontName="Helvetica-Bold", fontSize=8,
                               textColor=white, alignment=TA_LEFT, leading=11)),
        Paragraph("WHAT IT DOES", S("TH", fontName="Helvetica-Bold", fontSize=8,
                               textColor=white, alignment=TA_LEFT, leading=11)),
    ]
    data = [hdr]
    for i, (cmd, desc) in enumerate(rows):
        data.append([
            Paragraph(cmd, S(f"CMD{i}", fontName="Courier-Bold", fontSize=8.5,
                             textColor=DARK, leading=13)),
            Paragraph(desc, S(f"DESC{i}", fontName="Helvetica", fontSize=9,
                              textColor=CHARCOAL, leading=13)),
        ])
    t = Table(data, colWidths=col_widths)
    ts = TableStyle([
        ("BACKGROUND",   (0,0), (-1,0), DARK),
        ("ROWBACKGROUNDS",(0,1), (-1,-1), [white, LIGHT_GREY]),
        ("FONTNAME",     (0,0), (-1,0), "Helvetica-Bold"),
        ("TOPPADDING",   (0,0), (-1,-1), 5),
        ("BOTTOMPADDING",(0,0), (-1,-1), 5),
        ("LEFTPADDING",  (0,0), (-1,-1), 6),
        ("RIGHTPADDING", (0,0), (-1,-1), 6),
        ("GRID",         (0,0), (-1,-1), 0.5, RULE_GREY),
        ("VALIGN",       (0,0), (-1,-1), "TOP"),
    ])
    t.setStyle(ts)
    return t

def three_col_table(rows, headers, col_widths=None):
    if col_widths is None:
        col_widths = [45*mm, 45*mm, content_width - 90*mm]
    hdr = [Paragraph(h, S(f"TH3{i}", fontName="Helvetica-Bold", fontSize=8,
                           textColor=white, alignment=TA_LEFT, leading=11))
           for i, h in enumerate(headers)]
    data = [hdr]
    for row in rows:
        data.append([Paragraph(cell, S("td", fontName="Helvetica" if j > 0 else "Courier-Bold",
                                       fontSize=8.5 if j == 0 else 9, textColor=DARK if j==0 else CHARCOAL,
                                       leading=13))
                     for j, cell in enumerate(row)])
    t = Table(data, colWidths=col_widths)
    t.setStyle(TableStyle([
        ("BACKGROUND",    (0,0), (-1,0), DARK),
        ("ROWBACKGROUNDS",(0,1), (-1,-1), [white, LIGHT_GREY]),
        ("TOPPADDING",    (0,0), (-1,-1), 5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 5),
        ("LEFTPADDING",   (0,0), (-1,-1), 6),
        ("RIGHTPADDING",  (0,0), (-1,-1), 6),
        ("GRID",          (0,0), (-1,-1), 0.5, RULE_GREY),
        ("VALIGN",        (0,0), (-1,-1), "TOP"),
    ]))
    return t

def info_box(text, title=None):
    inner = []
    if title:
        inner.append([Paragraph(title, S("IBTitle", fontName="Helvetica-Bold", fontSize=8.5,
                                         textColor=ACCENT, leading=12))])
    inner.append([Paragraph(text, S("IBBody", fontName="Helvetica", fontSize=9,
                                    textColor=CHARCOAL, leading=13))])
    t = Table(inner, colWidths=[content_width - 8*mm])
    t.setStyle(TableStyle([
        ("BOX",          (0,0), (-1,-1), 1, ACCENT),
        ("TOPPADDING",   (0,0), (-1,-1), 5),
        ("BOTTOMPADDING",(0,0), (-1,-1), 5),
        ("LEFTPADDING",  (0,0), (-1,-1), 8),
        ("RIGHTPADDING", (0,0), (-1,-1), 8),
        ("BACKGROUND",   (0,0), (-1,-1), OFF_WHITE),
    ]))
    return t

def bullet(text):
    return Paragraph(f"<bullet>•</bullet> {text}", sty_bullet)

# ─── Build Story ───────────────────────────────────────────────────────────────
story = []

# Cover (empty flowable to trigger cover template)
story.append(NextPageTemplate("Body"))
story.append(PageBreak())

# ── TABLE OF CONTENTS ──────────────────────────────────────────────────────────
story.append(section_header("CONTENTS"))
story.append(Spacer(1, 3*mm))

toc_items = [
    ("01", "What Is The Brain",         "3"),
    ("02", "Session Startup",           "4"),
    ("03", "Core Commands",             "5"),
    ("04", "Telegram — How It Works",   "6"),
    ("05", "Brain File Structure",      "7"),
    ("06", "Auto-Triggered Skills",     "8"),
    ("07", "Daily Workflow",            "9"),
    ("08", "Quick Reference",          "10"),
    ("09", "What The Brain Knows",     "11"),
    ("10", "Brand & Design Guidelines","12"),
]
toc_data = []
for num, title, page in toc_items:
    toc_data.append([
        Paragraph(f"<font color='#C4A46B'><b>{num}</b></font>",
                  S("tn", fontName="Helvetica-Bold", fontSize=10, textColor=ACCENT, leading=14)),
        Paragraph(title, sty_toc_title),
        Paragraph(page, sty_toc_page),
    ])
toc = Table(toc_data, colWidths=[12*mm, content_width - 22*mm, 10*mm])
toc.setStyle(TableStyle([
    ("TOPPADDING",   (0,0), (-1,-1), 4),
    ("BOTTOMPADDING",(0,0), (-1,-1), 4),
    ("LEFTPADDING",  (0,0), (-1,-1), 0),
    ("LINEBELOW",    (0,0), (-1,-2), 0.5, RULE_GREY),
    ("VALIGN",       (0,0), (-1,-1), "MIDDLE"),
]))
story.append(toc)

# ── SECTION 01: WHAT IS THE BRAIN ─────────────────────────────────────────────
story.append(PageBreak())
story.append(section_header("01 — WHAT IS THE BRAIN"))
story.append(Spacer(1, 3*mm))
story.append(Paragraph(
    "Your AI Brain is a persistent, context-aware operating system built on top of Claude Code. "
    "Unlike a standard AI chat, it maintains memory across sessions, loads your business context "
    "automatically, executes modular skills, and operates across your desktop and phone (via Telegram).",
    sty_body))
story.append(Spacer(1, 2*mm))

story.append(info_box(
    "The brain lives at: ~/Desktop/Blakes AIOS Brain/\n"
    "Every session, run /prime to load all context into memory. "
    "On mobile, use /prime-telegram for a faster lightweight load.",
    title="LOCATION & STARTUP"
))
story.append(Spacer(1, 4*mm))

story.append(Paragraph("What It Does", sty_h2))
story.append(accent_rule())
cap_rows = [
    ("Persistent Memory", "Remembers decisions, preferences, product details, and context across every session."),
    ("Session Context", "Loads your business, product, strategy, and communication context each session via /prime."),
    ("Modular Skills", "Auto-detects what you need (email, calendar, PDF, copywriting) and loads the right skill."),
    ("Telegram Integration", "Receive and respond to your AI brain from your phone via Telegram bot."),
    ("CRM & Comms", "Integrates with HubSpot, Microsoft 365, Gmail, and calendar for operational tasks."),
    ("Outputs & Plans", "Generates deliverables (PDFs, docs, plans) and saves them to structured folders."),
]
story.append(cmd_table(cap_rows, col_widths=[52*mm, content_width - 52*mm]))

# ── SECTION 02: SESSION STARTUP ───────────────────────────────────────────────
story.append(PageBreak())
story.append(section_header("02 — SESSION STARTUP"))
story.append(Spacer(1, 3*mm))

story.append(Paragraph("Every new session, run one of these commands first:", sty_body))
story.append(Spacer(1, 2*mm))

story.append(cmd_table([
    ("/prime",
     "Full session startup. Loads Soul.md, User.md, Memory.md, all context files, strategy, "
     "competitor positioning, lessons, and today's session log. Use this at the start of every "
     "desktop session."),
    ("/prime-telegram",
     "Lightweight startup for phone sessions via Telegram. Loads essential context only. "
     "Faster and lower bandwidth."),
], col_widths=[50*mm, content_width - 50*mm]))

story.append(Spacer(1, 4*mm))
story.append(Paragraph("What /prime Loads", sty_h2))
story.append(accent_rule())

prime_files = [
    "Soul.md", "Voice, tone, hard nos, behavioural rules",
    "User.md", "Who Blake is, working style, product initiatives",
    "Memory.md", "Persistent decisions, preferences, key facts",
    "context/business-info.md", "MBS Architectural identity, brand, CRM stack",
    "context/products.md", "Apollo product line — ICP and positioning",
    "context/personal-info.md", "Blake's role, goals, limits",
    "context/strategy.md", "North star, current bets, 90-day plan",
    "context/current-data.md", "Pipeline, what's working, what's broken",
    "context/competitor-positioning.md", "Competitor categories and differentiation rules",
    "tasks/lessons.md", "Durable rules, corrections, operating patterns",
    "memory/YYYY-MM-DD.md", "Today's and yesterday's session logs",
]
prime_data = []
for i in range(0, len(prime_files), 2):
    prime_data.append([
        Paragraph(prime_files[i], S("pf", fontName="Courier-Bold", fontSize=8,
                                     textColor=DARK, leading=12)),
        Paragraph(prime_files[i+1], S("pd", fontName="Helvetica", fontSize=8.5,
                                       textColor=CHARCOAL, leading=12)),
    ])
pt = Table(prime_data, colWidths=[62*mm, content_width - 62*mm])
pt.setStyle(TableStyle([
    ("ROWBACKGROUNDS", (0,0), (-1,-1), [white, LIGHT_GREY]),
    ("TOPPADDING",    (0,0), (-1,-1), 4),
    ("BOTTOMPADDING", (0,0), (-1,-1), 4),
    ("LEFTPADDING",   (0,0), (-1,-1), 6),
    ("GRID",          (0,0), (-1,-1), 0.5, RULE_GREY),
    ("VALIGN",        (0,0), (-1,-1), "TOP"),
]))
story.append(pt)

# ── SECTION 03: CORE COMMANDS ─────────────────────────────────────────────────
story.append(PageBreak())
story.append(section_header("03 — CORE COMMANDS"))
story.append(Spacer(1, 3*mm))
story.append(Paragraph(
    "Commands are slash-prefixed inputs you type in the Claude Code terminal or via Telegram. "
    "Each command triggers a specific workflow defined in .claude/commands/.",
    sty_body))
story.append(Spacer(1, 3*mm))

story.append(Paragraph("Session & Memory", sty_h2))
story.append(accent_rule())
story.append(cmd_table([
    ("/prime",          "Load full session context — run at the start of every desktop session."),
    ("/prime-telegram", "Lightweight context load for Telegram/phone sessions."),
    ("/init-memory",    "Bootstrap the memory system. Run once during initial setup."),
], col_widths=[50*mm, content_width - 50*mm]))

story.append(Spacer(1, 4*mm))
story.append(Paragraph("Email & Inbox", sty_h2))
story.append(accent_rule())
story.append(cmd_table([
    ("/inbox",
     "Full Gmail triage — classifies every email, drafts replies, flags action items, "
     "routes invoices to accounting. Run daily."),
], col_widths=[50*mm, content_width - 50*mm]))

story.append(Spacer(1, 4*mm))
story.append(Paragraph("Planning & Execution", sty_h2))
story.append(accent_rule())
story.append(cmd_table([
    ("/create-plan",
     "Design a detailed multi-step implementation plan. Saves the plan to plans/ with full "
     "task breakdown. Run before any non-trivial task."),
    ("/implement",
     "Execute a plan created by /create-plan. Reads the saved plan and runs it step-by-step "
     "with progress tracking."),
], col_widths=[50*mm, content_width - 50*mm]))

story.append(Spacer(1, 4*mm))
story.append(Paragraph("Business Context", sty_h2))
story.append(accent_rule())
story.append(cmd_table([
    ("/ingest-mbs-context",
     "Scan ~/Desktop/MBS Context/ for new files and ingest them into the brain. "
     "Reads training docs, price lists, email templates, project files, and contact lists. "
     "Updates products.md, current-data.md, competitor-positioning.md, and Memory.md automatically. "
     "Run whenever new files are added to the MBS Context folder."),
], col_widths=[50*mm, content_width - 50*mm]))

story.append(Spacer(1, 4*mm))
story.append(Paragraph("System Setup", sty_h2))
story.append(accent_rule())
story.append(cmd_table([
    ("/init-telegram",  "Set up Telegram bot connection. Run during initial brain setup."),
    ("/init-heartbeat", "Build and activate proactive notification system."),
], col_widths=[50*mm, content_width - 50*mm]))

# ── SECTION 04: TELEGRAM ──────────────────────────────────────────────────────
story.append(PageBreak())
story.append(section_header("04 — TELEGRAM — HOW IT WORKS"))
story.append(Spacer(1, 3*mm))

story.append(Paragraph(
    "Telegram is your mobile interface to the brain. Your Claude bot listens on Telegram "
    "and responds exactly as it would in the desktop terminal — with full context, skills, "
    "and memory. Everything you can do on desktop, you can do from your phone.",
    sty_body))
story.append(Spacer(1, 3*mm))

story.append(info_box(
    "Your Telegram bot is active and restricted to your account only (chat ID: 8624366541). "
    "No one else can access it. The bot runs 24/7 on your machine.",
    title="ACCESS & SECURITY"
))
story.append(Spacer(1, 4*mm))

story.append(Paragraph("Using Telegram", sty_h2))
story.append(accent_rule())
story.append(cmd_table([
    ("/go or /prime-telegram", "Start a Telegram session — loads lightweight context and confirms active priorities."),
    ("Any natural language",   "Ask questions, request drafts, triage email, check calendar, run commands — exactly as on desktop."),
    ("/inbox",                 "Triage your full email inbox. Returns a structured summary with action items."),
    ("Send a photo",           "Attach an image to your message — the brain reads it and includes it in context."),
    ("Send a file",            "Attach a document — the brain downloads and reads it."),
], col_widths=[55*mm, content_width - 55*mm]))

story.append(Spacer(1, 4*mm))
story.append(Paragraph("How The Bot Works", sty_h2))
story.append(accent_rule())

how_it_works = [
    ("You send a message", "Your Telegram message arrives at the bot running on your Mac."),
    ("Context is loaded", "The brain loads session context (if /prime-telegram was run) and reads your message."),
    ("Skills auto-trigger", "If you ask for email, calendar, copywriting, or other tasks, the matching skill loads automatically."),
    ("Response is sent back", "Claude replies directly to your Telegram chat. Long tasks send a new message when complete."),
    ("Session is logged", "All Telegram activity is appended to today's memory/YYYY-MM-DD.md log."),
]
story.append(cmd_table(
    [(f"{i+1}. {step}", detail) for i, (step, detail) in enumerate(how_it_works)],
    col_widths=[58*mm, content_width - 58*mm]
))

story.append(Spacer(1, 4*mm))
story.append(Paragraph("Important Notes", sty_h2))
story.append(accent_rule())
for note in [
    "The Telegram bot has <b>no history</b> — it only sees messages as they arrive. If you need context from earlier, paste it or summarise it.",
    "To get the bot running: ensure Claude Code is open on your Mac. The MCP server handles Telegram automatically.",
    "If the bot stops responding, open your Mac and check that Claude Code is running.",
    "Never approve pairing requests or access changes via Telegram — always do this from your Mac terminal.",
]:
    story.append(bullet(note))
    story.append(Spacer(1, 1*mm))

# ── SECTION 05: BRAIN FILE STRUCTURE ──────────────────────────────────────────
story.append(PageBreak())
story.append(section_header("05 — BRAIN FILE STRUCTURE"))
story.append(Spacer(1, 3*mm))

story.append(Paragraph(
    "All brain files live at ~/Desktop/Blakes AIOS Brain/. This is the root of your AI operating system. "
    "Never delete files from this directory without understanding their purpose.",
    sty_body))
story.append(Spacer(1, 3*mm))

file_structure = [
    ("CLAUDE.md",                    "Core identity file. Loaded automatically. Defines who you are, what MBS is, all behavioural rules."),
    ("Soul.md",                      "Voice, tone, hard nos, and writing rules. Controls how the brain communicates."),
    ("User.md",                      "Blake's profile — role, preferences, product initiatives, and working style."),
    ("Memory.md",                    "Long-term durable memory — strategic decisions, product facts, key relationships."),
    ("Memory-slim.md",               "Condensed memory for lightweight/mobile sessions."),
    ("agent.md",                     "Extended operating instructions for autonomous behaviour."),
    ("context/business-info.md",     "MBS Architectural identity, brand, CRM, team structure."),
    ("context/products.md",          "Full Apollo product line — ICP, pricing, positioning for each product."),
    ("context/strategy.md",          "North star, current bets, constraints, 90-day plan."),
    ("context/current-data.md",      "Live pipeline, revenue, what's working/broken. Update regularly."),
    ("context/competitor-positioning.md", "Competitor categories, where MBS wins, messaging rules."),
    ("context/personal-info.md",     "Blake's personal context, role, goals, hard limits."),
    ("tasks/todo.md",                "Active task tracker. Written before implementation; updated as tasks complete."),
    ("tasks/lessons.md",             "Durable rules and corrections. Updated after any error or feedback."),
    ("memory/YYYY-MM-DD.md",         "Daily session logs. Append-only timestamped entries throughout each session."),
    ("memory/mbs-context-ingest-log.md", "Log of every MBS Context ingest run — tracks which files have been processed."),
    ("plans/",                       "Implementation plans generated by /create-plan."),
    ("outputs/",                     "Work products: PDFs, docs, dashboards. Structured by type."),
    (".claude/commands/",            "Slash command definitions (prime.md, inbox.md, ingest-mbs-context.md, etc.)."),
    (".claude/skills/",              "Modular skill packages. Auto-triggered based on your request."),
    (".mcp.json",                    "MCP server config: Telegram, context7, Firecrawl."),
    (".env",                         "API keys. Never committed. Never share."),
    ("brand/guidelines.md",          "MBS brand rules — colours, tone, typography, approved language, and template inventory."),
    ("brand/assets.md",              "Asset tracker — what exists, what's needed (logo, photography, templates, social)."),
    ("~/Desktop/MBS Context/",       "Live business file server — training docs, projects, contacts, price lists, templates. Ingested via /ingest-mbs-context."),
    ("~/Desktop/Blakes claude folder/", "Generated deliverables — PDFs, user guides, reference documents."),
]
story.append(cmd_table(file_structure, col_widths=[68*mm, content_width - 68*mm]))

# ── SECTION 06: AUTO-TRIGGERED SKILLS ─────────────────────────────────────────
story.append(PageBreak())
story.append(section_header("06 — AUTO-TRIGGERED SKILLS"))
story.append(Spacer(1, 3*mm))

story.append(Paragraph(
    "Skills are modular capability packages that activate automatically when you say something that "
    "matches their trigger. You never need to name a skill — just describe what you want.",
    sty_body))
story.append(Spacer(1, 3*mm))

skills_data = [
    ("Email & Calendar",      [
        ("check my email / triage inbox", "gws-gmail-triage — full inbox classification"),
        ("send an email to...", "gws-gmail-send"),
        ("reply to that email", "gws-gmail-reply"),
        ("forward the email",   "gws-gmail-forward"),
        ("read that email",     "gws-gmail-read"),
        ("what's on my calendar", "gws-calendar-agenda"),
        ("schedule a meeting",  "gws-calendar-insert"),
    ]),
    ("Documents & Files",     [
        ("find a file / search Drive", "gws-drive"),
        ("upload to Drive",     "gws-drive-upload"),
        ("read the spreadsheet", "gws-sheets-read"),
        ("add a row / append data", "gws-sheets-append"),
        ("write to a Google Doc", "gws-docs-write"),
        ("create a PDF",        "pdf"),
        ("create a Word doc",   "docx"),
        ("presentation / PowerPoint", "pptx"),
    ]),
    ("Marketing & Content",   [
        ("write copy / headline / marketing", "copywriting"),
        ("draft / compose an email", "email-composer"),
        ("write a prompt",      "prompt-engineering"),
        ("improve this prompt", "prompt-engineering"),
        ("create a poster / design visual", "canvas-design"),
        ("brand colours / style guide", "brand-guidelines"),
    ]),
    ("Research & Web",        [
        ("scrape / crawl / extract from website", "firecrawl-scraper"),
        ("search the web",      "firecrawl-search"),
        ("build a landing page", "web-designer"),
        ("build a UI / interface", "frontend-design"),
    ]),
    ("Business Operations",   [
        ("invoice / billing / payment reminder", "billing-automation"),
        ("follow up / chase leads / nurture", "follow-up-nurture"),
        ("meeting notes / action items", "meeting-notes"),
        ("check a task / to-do", "gws-tasks"),
    ]),
    ("MBS Context",           [
        ("ingest MBS context / update business files", "ingest-mbs-context — scans MBS Context folder for new files and updates all brain context"),
        ("new files downloaded", "ingest-mbs-context — auto-detected trigger for MBS Context folder changes"),
    ]),
]

for category, skill_rows in skills_data:
    story.append(KeepTogether([
        Paragraph(category, sty_h2),
        accent_rule(),
        cmd_table(skill_rows, col_widths=[78*mm, content_width - 78*mm]),
        Spacer(1, 3*mm),
    ]))

# ── SECTION 07: DAILY WORKFLOW ────────────────────────────────────────────────
story.append(PageBreak())
story.append(section_header("07 — DAILY WORKFLOW"))
story.append(Spacer(1, 3*mm))

story.append(Paragraph("Recommended Daily Pattern", sty_h2))
story.append(accent_rule())

workflow = [
    ("START OF DAY",
     "Open Claude Code terminal.\nRun /prime.\nAsk: 'What do I have on today?' — brain checks calendar and open emails.\nRun /inbox for a full email triage."),
    ("DURING THE DAY",
     "Use direct requests: 'Draft a reply to [name]', 'Write a LinkedIn post about [topic]', "
     "'Create a quote for [project]', 'Check HubSpot for [contact]'.\n"
     "On your phone: open Telegram, send /prime-telegram, then ask anything."),
    ("PLANNING & STRATEGY",
     "For any non-trivial task (3+ steps): run /create-plan first.\n"
     "Review the plan. Approve it. Then run /implement.\n"
     "This prevents mistakes and keeps a record of intent vs outcome."),
    ("END OF DAY",
     "Ask: 'Log today's session' — brain writes key notes to memory/YYYY-MM-DD.md.\n"
     "If any durable facts were learned (decisions, new contacts, strategy changes), ask: 'Update Memory.md with...'"),
    ("MOBILE (TELEGRAM)",
     "Open Telegram → your Claude bot.\nSend /prime-telegram to load context.\n"
     "Treat it exactly like the desktop terminal — same commands, same skills."),
]

wf_data = []
for step, desc in workflow:
    wf_data.append([
        Paragraph(step, S("wfh", fontName="Helvetica-Bold", fontSize=8,
                          textColor=white, leading=11)),
        Paragraph(desc.replace("\n", "<br/>"), S("wfb", fontName="Helvetica", fontSize=9,
                                                   textColor=CHARCOAL, leading=13)),
    ])
wft = Table(wf_data, colWidths=[40*mm, content_width - 40*mm])
wft.setStyle(TableStyle([
    ("BACKGROUND",    (0,0), (0,-1), DARK),
    ("ROWBACKGROUNDS",(1,0), (1,-1), [white, LIGHT_GREY]),
    ("ROWBACKGROUNDS",(0,0), (0,-1), [DARK]),
    ("TOPPADDING",    (0,0), (-1,-1), 6),
    ("BOTTOMPADDING", (0,0), (-1,-1), 6),
    ("LEFTPADDING",   (0,0), (-1,-1), 7),
    ("RIGHTPADDING",  (0,0), (-1,-1), 7),
    ("GRID",          (0,0), (-1,-1), 0.5, RULE_GREY),
    ("VALIGN",        (0,0), (-1,-1), "TOP"),
    ("LINEAFTER",     (0,0), (0,-1), 3, ACCENT),
]))
story.append(wft)

story.append(Spacer(1, 5*mm))
story.append(Paragraph("Memory Update Guidelines", sty_h2))
story.append(accent_rule())
for item in [
    "<b>What to save in Memory.md:</b> Strategic decisions, product positioning, key relationships, preferences, long-term initiatives, durable business facts.",
    "<b>What NOT to save:</b> Code patterns, git history, debugging fixes, temporary task details, or anything already in CLAUDE.md.",
    "<b>Daily logs (memory/YYYY-MM-DD.md):</b> Append-only. Every session. Timestamped. Captures decisions, actions, and context from that day.",
    "<b>Lessons (tasks/lessons.md):</b> Update immediately after any correction. This prevents the brain from repeating mistakes.",
]:
    story.append(bullet(item))
    story.append(Spacer(1, 1*mm))

# ── SECTION 08: QUICK REFERENCE ───────────────────────────────────────────────
story.append(PageBreak())
story.append(section_header("08 — QUICK REFERENCE"))
story.append(Spacer(1, 3*mm))

story.append(Paragraph("Most-Used Commands", sty_h2))
story.append(accent_rule())
story.append(cmd_table([
    ("/prime",                  "Start every desktop session. Load full context."),
    ("/prime-telegram",         "Start every Telegram/mobile session."),
    ("/inbox",                  "Full email triage with action items and drafts."),
    ("/create-plan",            "Design a plan before any non-trivial task."),
    ("/implement",              "Execute a plan created by /create-plan."),
    ("/ingest-mbs-context",     "Scan MBS Context folder for new files and update brain context."),
    ("/init-memory",            "Bootstrap the memory system (first-time setup only)."),
    ("/init-telegram",          "Set up Telegram bot (first-time setup only)."),
    ("/init-heartbeat",         "Activate the proactive notification system."),
], col_widths=[52*mm, content_width - 52*mm]))

story.append(Spacer(1, 5*mm))
story.append(Paragraph("Natural Language Shortcuts", sty_h2))
story.append(accent_rule())
story.append(cmd_table([
    ("check my email",              "Triggers full inbox triage."),
    ("what's on today",             "Loads today's calendar agenda."),
    ("draft a reply to [name]",     "Reads thread and writes a reply in your voice."),
    ("write a post about [topic]",  "Generates LinkedIn content in MBS brand style."),
    ("create a quote for [project]","Structures a project quote or follow-up email."),
    ("scrape [URL]",                "Extracts content from any webpage."),
    ("save this to memory",         "Appends durable info to Memory.md."),
    ("log today's session",         "Writes session summary to today's daily log."),
], col_widths=[62*mm, content_width - 62*mm]))

story.append(Spacer(1, 5*mm))
story.append(Paragraph("Key File Locations", sty_h2))
story.append(accent_rule())
story.append(cmd_table([
    ("~/Desktop/Blakes AIOS Brain/",        "Root of the brain system."),
    ("memory/YYYY-MM-DD.md",                "Today's session log."),
    ("tasks/todo.md",                       "Active task tracker."),
    ("tasks/lessons.md",                    "Durable rules and corrections."),
    ("context/strategy.md",                 "Current priorities and 90-day plan."),
    ("context/products.md",                 "Apollo product line details."),
    ("outputs/",                            "Generated deliverables — PDFs, docs, dashboards."),
    ("plans/",                              "Plans generated by /create-plan."),
], col_widths=[70*mm, content_width - 70*mm]))

story.append(Spacer(1, 5*mm))
story.append(info_box(
    "The brain is only as good as the context files you maintain. "
    "Update context/current-data.md regularly with real pipeline numbers. "
    "Run tasks/lessons.md updates after every correction. "
    "Run /ingest-mbs-context whenever new files land in the MBS Context folder. "
    "The more accurate your context, the more commercially useful every output becomes.",
    title="KEEP IT CURRENT"
))

# ── SECTION 09: WHAT THE BRAIN KNOWS ──────────────────────────────────────────
story.append(PageBreak())
story.append(section_header("09 — WHAT THE BRAIN KNOWS"))
story.append(Spacer(1, 3*mm))
story.append(Paragraph(
    "The brain has been loaded with real MBS business context ingested from the MBS Context file server. "
    "This is what it knows as of the last ingest run.",
    sty_body))
story.append(Spacer(1, 3*mm))

story.append(Paragraph("Products — Apollo Proprietary", sty_h2))
story.append(accent_rule())
story.append(cmd_table([
    ("Apollo Timber Battens",   "Modular batten system — concealed clip fixing, acoustic backing, wall and ceiling applications."),
    ("Apollo Screening",        "Floor-to-ceiling aluminium screening with proprietary concealed u-brackets."),
    ("Apollo Service Troughs",  "Folded aluminium service trough system — Compression Fold, Return Flange, Flush profiles."),
    ("Apollo eMineral",         "Acoustic ceiling tile system for commercial interiors."),
    ("Expanded Mesh Systems",   "Proprietary concealed double-hook grid system. Proof point: 750sqm at 480 Swan St / Australia Post HQ."),
], col_widths=[52*mm, content_width - 52*mm]))

story.append(Spacer(1, 4*mm))
story.append(Paragraph("Products — Distributed Brands", sty_h2))
story.append(accent_rule())
story.append(cmd_table([
    ("AMF Mineral Fibre",       "Acoustic ceiling tiles and grid systems. Tegular, concealed, lay-in. NRC 0.55–0.90."),
    ("Heradesign (Wood Wool)",  "Premium wood wool acoustic panels. Superfine, Fine, Macro, Micro, Lines, Baffles. NRC up to 0.95. 15/25/35mm."),
    ("ACS Metal Ceilings",      "Coruline, Linear 5, Spac Deckform, Key-Crate Waffle, Chrome Open Cell. CAC 35–44."),
    ("Kingspan Kooltherm",      "Under-soffit insulation. K10 (80–90% of specs), K10 Plus (Group 1 fire), K17, K12, K3. MBS is major stockist — 17–25% price advantage."),
    ("SAS Systems",             "Open cell and paddle/blade ceiling systems. Distributed brand with 30–40% MBS markup."),
], col_widths=[52*mm, content_width - 52*mm]))

story.append(Spacer(1, 4*mm))
story.append(Paragraph("Live Projects (as at May 2026)", sty_h2))
story.append(accent_rule())
story.append(cmd_table([
    ("VIC (105 projects)",      "Flagship: Melbourne Airport T2 International Expansion, Melbourne Airport Elevated Road & Forecourt, "
                                "ANZ Fit Out 833 Collins, 700 Collins BOM National Operations Centre, EMBC Tarrawarra, "
                                "Jam Factory Stage 1, 525 Collins St, 600 Bourke St, MUFG Liberty Place, Monash Medical Centre Tower."),
    ("SA (5 projects)",         "Defence SA, Flinders Medical Centre, Glenelg BMW, Prospect Apollo Timber, Skyline Apartments."),
    ("WA / NT",                 "Folders exist — no active project files at last ingest."),
], col_widths=[42*mm, content_width - 42*mm]))

story.append(Spacer(1, 4*mm))
story.append(Paragraph("Key Competitors (named)", sty_h2))
story.append(accent_rule())
story.append(cmd_table([
    ("Autex",                   "Acoustic fabric panels. Products: Quietspace, AutexGO, Vertiface, Cube. Positioned on colour range and DIY install. MBS wins on architectural credibility and system integration."),
    ("Armstrong / USG Boral",   "Large-format mineral fibre. Strong spec pathway. MBS wins on project-specific support and design flexibility."),
    ("Woven Image / Instyle",   "Premium acoustic fabric panels. Design-led. MBS competes with Heradesign wood wool."),
    ("Acoufelt",                "Felt acoustic panels. Strong in fitout market. MBS wins on technical depth and ceiling system integration."),
    ("OWA Ceilings",            "European metal and mineral fibre. Limited local support. MBS wins on responsiveness."),
], col_widths=[42*mm, content_width - 42*mm]))

story.append(Spacer(1, 4*mm))
story.append(Paragraph("Company Details", sty_h2))
story.append(accent_rule())
story.append(cmd_table([
    ("MBS Architectural VIC",   "7 Haymer Court, Braeside VIC 3195. Ph: +61 (3) 9580 7800. Sales: Jordan Wearne (VIC), Daniel Wearne."),
    ("MBS Architectural QLD",   "13 Pease Court, Bethania QLD 4205. Ph: 07 2101 4129. Sales: Dean Pearson."),
    ("CRM",                     "HubSpot. 471 contacts in database (215 architects, 88 customers, 31 builders, 49 vendors) across VIC + QLD."),
    ("Key client relationships","AFL entertainment program: J Z Lee (4 contacts — most invested client), Hassell, Cox, Studio 103, FK Australia, Star Ceilings."),
], col_widths=[42*mm, content_width - 42*mm]))

story.append(Spacer(1, 4*mm))
story.append(info_box(
    "Run /ingest-mbs-context at any time to update this section with the latest data from the MBS Context folder. "
    "The brain checks its ingest log to avoid re-reading already-processed files.",
    title="KEEPING THIS CURRENT"
))

# ── SECTION 10: BRAND & DESIGN GUIDELINES ─────────────────────────────────────
story.append(PageBreak())
story.append(section_header("10 — BRAND & DESIGN GUIDELINES"))
story.append(Spacer(1, 3*mm))
story.append(Paragraph(
    "The brain maintains a brand folder at brand/ inside the brain directory. "
    "This is the single source of truth for MBS Architectural's visual identity, tone, "
    "approved language, and asset inventory. Update it as brand assets are confirmed.",
    sty_body))
story.append(Spacer(1, 3*mm))

story.append(Paragraph("Colour Palette (Working)", sty_h2))
story.append(accent_rule())
story.append(cmd_table([
    ("#1A1A1A — Primary Dark",  "Near-black. Used for headings, dark backgrounds, and primary text."),
    ("#C4A46B — Accent Gold",   "Warm architectural bronze. Used for headers, rules, highlights, and brand mark."),
    ("#2C2C2C — Charcoal",      "Body text and secondary dark elements."),
    ("#6B6869 — Mid Grey",      "Captions, secondary text, and footer elements."),
    ("#F0EDE8 — Light Cream",   "Page backgrounds, alternating table rows."),
    ("#FFFFFF — White",         "Primary background for documents and digital content."),
], col_widths=[52*mm, content_width - 52*mm]))

story.append(Spacer(1, 2*mm))
story.append(info_box(
    "These colours are working approximations used in AI-generated outputs. "
    "Confirm official hex codes with Blake or the brand designer and update brand/guidelines.md.",
    title="NOTE"
))

story.append(Spacer(1, 4*mm))
story.append(Paragraph("Tone of Voice Rules", sty_h2))
story.append(accent_rule())
for rule_text in [
    "<b>Direct and clear.</b> Lead with the practical or technical value. No preamble.",
    "<b>Architecturally credible.</b> Write as if talking to a senior architect or PM.",
    "<b>Precise product references.</b> Use correct product names and specs — no approximations.",
    "<b>No corporate jargon.</b> Avoid buzzwords, 'world-class', 'innovative solutions', 'synergies'.",
    "<b>Let quality speak.</b> Don't oversell. Let the product and track record do the work.",
]:
    story.append(bullet(rule_text))
    story.append(Spacer(1, 1*mm))

story.append(Spacer(1, 4*mm))
story.append(Paragraph("Approved Product Names", sty_h2))
story.append(accent_rule())
story.append(cmd_table([
    ("MBS Architectural",   "Not: MBS, MBS Arch"),
    ("Apollo eMineral",     "Not: eMineral, Apollo mineral"),
    ("Heradesign",          "Not: HeraDesign, HERADESIGN"),
    ("AMF Ceilings",        "Not: AMF, A.M.F."),
    ("Kingspan Kooltherm",  "Not: Kooltherm alone, kingspan alone"),
    ("SAS Systems",         "Use full name in technical contexts"),
], col_widths=[52*mm, content_width - 52*mm]))

story.append(Spacer(1, 4*mm))
story.append(Paragraph("What Blake Needs to Provide", sty_h2))
story.append(accent_rule())
story.append(cmd_table([
    ("1. Logo files",               "SVG or high-res PNG — primary, reversed, icon-only variants."),
    ("2. Official colour palette",  "Confirmed hex codes from brand guide or designer."),
    ("3. Typography",               "Font names used in documents and website."),
    ("4. Email signature",          "Current HTML or text version for Blake and team."),
    ("5. Photography library",      "Location of project photos (local folder, OneDrive, Google Drive)."),
    ("6. Social media URLs",        "LinkedIn company page + Blake's personal LinkedIn."),
    ("7. Document templates",       "Quote, proposal, spec sheet — any .docx or .xlsx templates."),
    ("8. ABN (both entities)",      "VIC and QLD ABNs for letterheads and formal documents."),
], col_widths=[52*mm, content_width - 52*mm]))

story.append(Spacer(1, 3*mm))
story.append(info_box(
    "Brand files live at: ~/Desktop/Blakes AIOS Brain/brand/\n"
    "guidelines.md — brand rules, colours, tone, typography\n"
    "assets.md — full inventory of what exists vs what's needed",
    title="BRAND FOLDER LOCATION"
))

# ─── Build PDF ─────────────────────────────────────────────────────────────────
doc.build(story)
print(f"PDF generated: {OUTPUT_PATH}")
