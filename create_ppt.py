"""
Generate a professional PowerPoint presentation for the AI Code Auto-Completer project.
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# ── Colors ───────────────────────────────────────────────────
BG_DARK      = RGBColor(0x0F, 0x0C, 0x29)
BG_CARD      = RGBColor(0x1A, 0x1A, 0x2E)
PURPLE       = RGBColor(0x7B, 0x2F, 0xF7)
CYAN         = RGBColor(0x00, 0xD2, 0xFF)
PINK         = RGBColor(0xFF, 0x6F, 0xD8)
GREEN        = RGBColor(0xA6, 0xE3, 0xA1)
YELLOW       = RGBColor(0xF9, 0xE2, 0xAF)
WHITE        = RGBColor(0xE2, 0xE8, 0xF0)
GRAY         = RGBColor(0x94, 0xA3, 0xB8)
DARK_GRAY    = RGBColor(0x64, 0x74, 0x8B)
CODE_BG      = RGBColor(0x1E, 0x1E, 0x2E)
BLUE_LIGHT   = RGBColor(0x89, 0xB4, 0xFA)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)


def set_slide_bg(slide, color=BG_DARK):
    """Set solid background color for a slide."""
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_shape(slide, left, top, width, height, fill_color, border_color=None, radius=None):
    """Add a rounded rectangle shape."""
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if border_color:
        shape.line.color.rgb = border_color
        shape.line.width = Pt(1)
    else:
        shape.line.fill.background()
    return shape


def add_text_box(slide, left, top, width, height, text, font_size=18, color=WHITE,
                 bold=False, alignment=PP_ALIGN.LEFT, font_name="Calibri"):
    """Add a text box with styled text."""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.font.name = font_name
    p.alignment = alignment
    return txBox


def add_bullet_text(slide, left, top, width, height, items, font_size=16,
                    color=GRAY, bullet_color=CYAN, font_name="Calibri"):
    """Add a text box with multiple bullet points."""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.space_before = Pt(6)
        p.space_after = Pt(4)

        # Bullet symbol
        run_bullet = p.add_run()
        run_bullet.text = "▸ "
        run_bullet.font.size = Pt(font_size)
        run_bullet.font.color.rgb = bullet_color
        run_bullet.font.name = font_name

        # Text
        run_text = p.add_run()
        run_text.text = item
        run_text.font.size = Pt(font_size)
        run_text.font.color.rgb = color
        run_text.font.name = font_name
    return txBox


def add_code_block(slide, left, top, width, height, code_text, font_size=13):
    """Add a dark code block."""
    shape = add_shape(slide, left, top, width, height, CODE_BG, RGBColor(0x31, 0x32, 0x44))
    tf = shape.text_frame
    tf.word_wrap = True
    tf.margin_left = Pt(14)
    tf.margin_top = Pt(10)
    tf.margin_right = Pt(14)
    tf.margin_bottom = Pt(10)
    p = tf.paragraphs[0]
    p.text = code_text
    p.font.size = Pt(font_size)
    p.font.color.rgb = GREEN
    p.font.name = "Consolas"
    return shape


def add_accent_line(slide, left, top, width):
    """Add a gradient-like accent line."""
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, Pt(3))
    shape.fill.solid()
    shape.fill.fore_color.rgb = PURPLE
    shape.line.fill.background()
    return shape


def add_number_badge(slide, left, top, number, size=Inches(0.55)):
    """Add a numbered circle badge."""
    shape = slide.shapes.add_shape(MSO_SHAPE.OVAL, left, top, size, size)
    shape.fill.solid()
    shape.fill.fore_color.rgb = PURPLE
    shape.line.fill.background()
    tf = shape.text_frame
    tf.word_wrap = False
    tf.margin_left = Pt(0)
    tf.margin_right = Pt(0)
    tf.margin_top = Pt(0)
    tf.margin_bottom = Pt(0)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    p.text = str(number)
    p.font.size = Pt(16)
    p.font.color.rgb = WHITE
    p.font.bold = True
    p.font.name = "Calibri"
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    return shape


# ═══════════════════════════════════════════════════════════════
# SLIDE 1: Title Slide
# ═══════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank
set_slide_bg(slide)

# Decorative shapes
add_shape(slide, Inches(-1), Inches(-1), Inches(5), Inches(5), PURPLE).fill.fore_color.rgb = RGBColor(0x7B, 0x2F, 0xF7)
shape = slide.shapes[-1]
shape.fill.solid()
shape.fill.fore_color.rgb = PURPLE
shape.rotation = 45
shape.fill.fore_color.brightness = 0.85

# Overlay to dim decorative shape
add_shape(slide, Inches(0), Inches(0), SLIDE_W, SLIDE_H, BG_DARK).fill.fore_color.brightness = 0.1

# Icon
add_text_box(slide, Inches(0), Inches(1.5), SLIDE_W, Inches(1), "⚡", 60, WHITE, alignment=PP_ALIGN.CENTER)

# Title
add_text_box(slide, Inches(1.5), Inches(2.5), Inches(10.3), Inches(1),
             "AI Code Auto-Completer", 44, CYAN, bold=True, alignment=PP_ALIGN.CENTER)

# Subtitle
add_text_box(slide, Inches(2), Inches(3.5), Inches(9.3), Inches(0.7),
             "Mini Version — Intelligent Code Suggestions Powered by AI", 20, GRAY, alignment=PP_ALIGN.CENTER)

# Accent line
add_accent_line(slide, Inches(5), Inches(4.4), Inches(3.3))

# Tags
add_text_box(slide, Inches(2), Inches(5), Inches(9.3), Inches(0.5),
             "Python  •  Hugging Face  •  DistilGPT2  •  Streamlit  •  100% Local & Free",
             14, DARK_GRAY, alignment=PP_ALIGN.CENTER)

# Bottom info
add_text_box(slide, Inches(2), Inches(6.2), Inches(9.3), Inches(0.5),
             "Mini Project Presentation", 13, DARK_GRAY, alignment=PP_ALIGN.CENTER)


# ═══════════════════════════════════════════════════════════════
# SLIDE 2: Project Overview
# ═══════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)

add_text_box(slide, Inches(0.8), Inches(0.5), Inches(6), Inches(0.6),
             "📋  Project Overview", 30, CYAN, bold=True)
add_accent_line(slide, Inches(0.8), Inches(1.15), Inches(4))

# What card
add_shape(slide, Inches(0.8), Inches(1.5), Inches(5.5), Inches(2.5), BG_CARD, RGBColor(0x31, 0x32, 0x44))
add_text_box(slide, Inches(1.1), Inches(1.65), Inches(5), Inches(0.4),
             "🎯  What is it?", 18, YELLOW, bold=True)
add_text_box(slide, Inches(1.1), Inches(2.15), Inches(5), Inches(1.5),
             "An AI-powered tool that predicts and suggests the next line(s) of code based on user input. "
             "It runs 100% locally using a lightweight pretrained model — no API keys, no cloud, no cost.",
             15, GRAY)

# Key facts card
add_shape(slide, Inches(6.8), Inches(1.5), Inches(5.7), Inches(2.5), BG_CARD, RGBColor(0x31, 0x32, 0x44))
add_text_box(slide, Inches(7.1), Inches(1.65), Inches(5), Inches(0.4),
             "📊  Key Facts", 18, YELLOW, bold=True)
add_bullet_text(slide, Inches(7.1), Inches(2.15), Inches(5.2), Inches(1.5), [
    "Model: DistilGPT2 (82M parameters)",
    "Download size: ~330 MB (cached after first run)",
    "Memory usage: ~500 MB RAM",
    "No GPU required — works on CPU",
], 14, GRAY, GREEN)

# Objective card
add_shape(slide, Inches(0.8), Inches(4.3), Inches(11.7), Inches(2.6), BG_CARD, RGBColor(0x31, 0x32, 0x44))
add_text_box(slide, Inches(1.1), Inches(4.45), Inches(5), Inches(0.4),
             "🧠  Core Objectives", 18, YELLOW, bold=True)
add_bullet_text(slide, Inches(1.1), Inches(4.95), Inches(5.2), Inches(2), [
    "Accept partial code input from users",
    "Predict and suggest next line(s) of code",
    "Display suggestions in a clean, modern UI",
], 15, GRAY, PURPLE)
add_bullet_text(slide, Inches(6.8), Inches(4.95), Inches(5.2), Inches(2), [
    "Allow accepting or regenerating suggestions",
    "Support multiple languages (Python, JS, HTML)",
    "Keep it fast, lightweight, and efficient",
], 15, GRAY, PURPLE)


# ═══════════════════════════════════════════════════════════════
# SLIDE 3: Tech Stack
# ═══════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)

add_text_box(slide, Inches(0.8), Inches(0.5), Inches(6), Inches(0.6),
             "🛠️  Technology Stack", 30, CYAN, bold=True)
add_accent_line(slide, Inches(0.8), Inches(1.15), Inches(4))

tech_items = [
    ("🐍", "Python 3.8+", "Core programming language", PURPLE),
    ("🤗", "Hugging Face Transformers", "Model loading & inference pipeline", CYAN),
    ("🧠", "DistilGPT2", "Lightweight 82M param language model", GREEN),
    ("🔥", "PyTorch", "Deep learning backend engine", RGBColor(0xF3, 0x8B, 0x6C)),
    ("🎈", "Streamlit", "Rapid web UI framework", RGBColor(0xFF, 0x4B, 0x4B)),
]

for i, (icon, name, desc, color) in enumerate(tech_items):
    row = i // 3
    col = i % 3
    x = Inches(0.8) + col * Inches(4.1)
    y = Inches(1.6) + row * Inches(2.3)

    add_shape(slide, x, y, Inches(3.8), Inches(1.9), BG_CARD, RGBColor(0x31, 0x32, 0x44))
    add_text_box(slide, x + Inches(0.25), y + Inches(0.2), Inches(3.3), Inches(0.5),
                 f"{icon}  {name}", 20, color, bold=True)
    add_text_box(slide, x + Inches(0.25), y + Inches(0.85), Inches(3.3), Inches(0.8),
                 desc, 14, GRAY)

# Why this stack?
add_shape(slide, Inches(0.8), Inches(5.7), Inches(11.7), Inches(1.3), BG_CARD, RGBColor(0x31, 0x32, 0x44))
add_text_box(slide, Inches(1.1), Inches(5.85), Inches(11), Inches(0.35),
             "💡  Why this stack?", 16, YELLOW, bold=True)
add_text_box(slide, Inches(1.1), Inches(6.3), Inches(11), Inches(0.5),
             "All tools are free & open-source. DistilGPT2 is small enough for CPU inference. "
             "Streamlit enables building a polished UI in pure Python — no frontend skills needed.",
             14, GRAY)


# ═══════════════════════════════════════════════════════════════
# SLIDE 4: Architecture / How It Works
# ═══════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)

add_text_box(slide, Inches(0.8), Inches(0.5), Inches(6), Inches(0.6),
             "⚙️  How It Works", 30, CYAN, bold=True)
add_accent_line(slide, Inches(0.8), Inches(1.15), Inches(4))

# Flow steps
flow_steps = [
    ("1", "User Input", "User types or pastes\npartial code in the\ntext area", PURPLE),
    ("2", "Preprocessing", "Input is cleaned &\ntokenized using the\nHugging Face tokenizer", CYAN),
    ("3", "Model Inference", "DistilGPT2 generates\nnext tokens using\nsampling strategy", GREEN),
    ("4", "Post-processing", "Generated text is\ndecoded, cleaned &\nextracted", YELLOW),
    ("5", "Display Output", "Suggestion shown with\noriginal code in gray,\nnew code in green", PINK),
]

for i, (num, title, desc, color) in enumerate(flow_steps):
    x = Inches(0.5) + i * Inches(2.45)
    y = Inches(1.7)

    add_shape(slide, x, y, Inches(2.2), Inches(2.8), BG_CARD, color)
    add_number_badge(slide, x + Inches(0.8), y + Inches(0.2), num)
    add_text_box(slide, x + Inches(0.15), y + Inches(0.9), Inches(1.9), Inches(0.4),
                 title, 15, color, bold=True, alignment=PP_ALIGN.CENTER)
    add_text_box(slide, x + Inches(0.15), y + Inches(1.4), Inches(1.9), Inches(1.2),
                 desc, 12, GRAY, alignment=PP_ALIGN.CENTER)

    # Arrow between cards
    if i < len(flow_steps) - 1:
        add_text_box(slide, x + Inches(2.15), y + Inches(1.1), Inches(0.35), Inches(0.4),
                     "→", 22, DARK_GRAY, alignment=PP_ALIGN.CENTER)

# Key parameters
add_shape(slide, Inches(0.8), Inches(5.0), Inches(11.7), Inches(2), BG_CARD, RGBColor(0x31, 0x32, 0x44))
add_text_box(slide, Inches(1.1), Inches(5.15), Inches(5), Inches(0.35),
             "🔧  Generation Parameters", 16, YELLOW, bold=True)
add_bullet_text(slide, Inches(1.1), Inches(5.55), Inches(5.2), Inches(1.3), [
    "max_new_tokens: 16–128 (controls output length)",
    "temperature: 0.1–1.5 (controls creativity)",
    "top_k: 50 (limits sampling vocabulary)",
], 13, GRAY, BLUE_LIGHT)
add_bullet_text(slide, Inches(6.8), Inches(5.55), Inches(5.2), Inches(1.3), [
    "repetition_penalty: 1.2 (avoids loops)",
    "do_sample: True (enables sampling)",
    "pad_token = eos_token (handles padding)",
], 13, GRAY, BLUE_LIGHT)


# ═══════════════════════════════════════════════════════════════
# SLIDE 5: Project Structure
# ═══════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)

add_text_box(slide, Inches(0.8), Inches(0.5), Inches(6), Inches(0.6),
             "📂  Project Structure", 30, CYAN, bold=True)
add_accent_line(slide, Inches(0.8), Inches(1.15), Inches(4))

# File tree
files_info = [
    ("app.py", "Main Streamlit application — UI, layout, user interaction, CSS styling", PURPLE),
    ("model.py", "Model loading (cached) & predict_next_code() function with DistilGPT2", CYAN),
    ("utils.py", "Helper functions: input cleaning, output formatting, example snippets", GREEN),
    ("requirements.txt", "Dependencies: streamlit, transformers, torch", YELLOW),
    ("README.md", "Documentation: setup guide, examples, configuration reference", PINK),
    ("setup_guide.html", "Interactive HTML setup guide with copy-paste commands", BLUE_LIGHT),
]

for i, (fname, desc, color) in enumerate(files_info):
    y = Inches(1.5) + i * Inches(0.95)
    add_shape(slide, Inches(0.8), y, Inches(11.7), Inches(0.8), BG_CARD, RGBColor(0x31, 0x32, 0x44))
    add_text_box(slide, Inches(1.1), y + Inches(0.1), Inches(2.5), Inches(0.35),
                 f"📄  {fname}", 15, color, bold=True)
    add_text_box(slide, Inches(3.8), y + Inches(0.12), Inches(8.4), Inches(0.35),
                 desc, 13, GRAY)


# ═══════════════════════════════════════════════════════════════
# SLIDE 6: Core Code — model.py
# ═══════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)

add_text_box(slide, Inches(0.8), Inches(0.5), Inches(8), Inches(0.6),
             "💻  Core Code — model.py", 30, CYAN, bold=True)
add_accent_line(slide, Inches(0.8), Inches(1.15), Inches(4))

# Code block left
add_code_block(slide, Inches(0.8), Inches(1.5), Inches(5.5), Inches(5.2),
               'def load_model():\n'
               '    """Load & cache DistilGPT2."""\n'
               '    global _model, _tokenizer\n'
               '    if _model is None:\n'
               '        _tokenizer = AutoTokenizer\\\n'
               '            .from_pretrained("distilgpt2")\n'
               '        _model = AutoModelForCausalLM\\\n'
               '            .from_pretrained("distilgpt2")\n'
               '        _model.eval()\n'
               '    return _model, _tokenizer',
               12)

# Code block right
add_code_block(slide, Inches(6.8), Inches(1.5), Inches(5.7), Inches(5.2),
               'def predict_next_code(input_code,\n'
               '    max_new_tokens=64, temperature=0.7):\n\n'
               '    model, tokenizer = load_model()\n\n'
               '    inputs = tokenizer(input_code,\n'
               '        return_tensors="pt",\n'
               '        truncation=True, max_length=512)\n\n'
               '    with torch.no_grad():\n'
               '        outputs = model.generate(\n'
               '            **inputs,\n'
               '            max_new_tokens=max_new_tokens,\n'
               '            temperature=temperature,\n'
               '            do_sample=True,\n'
               '            repetition_penalty=1.2)\n\n'
               '    return tokenizer.decode(outputs[0])',
               12)

# Labels
add_text_box(slide, Inches(0.8), Inches(6.8), Inches(5.5), Inches(0.3),
             "▲ Model Loading (Cached)", 11, DARK_GRAY, alignment=PP_ALIGN.CENTER)
add_text_box(slide, Inches(6.8), Inches(6.8), Inches(5.7), Inches(0.3),
             "▲ Prediction Function", 11, DARK_GRAY, alignment=PP_ALIGN.CENTER)


# ═══════════════════════════════════════════════════════════════
# SLIDE 7: UI Features
# ═══════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)

add_text_box(slide, Inches(0.8), Inches(0.5), Inches(6), Inches(0.6),
             "🎨  UI Features", 30, CYAN, bold=True)
add_accent_line(slide, Inches(0.8), Inches(1.15), Inches(4))

ui_features = [
    ("🌙", "Dark Theme", "Glassmorphism design with\ngradient backgrounds &\nblur effects", PURPLE),
    ("✏️", "Code Input", "Monospace text area with\nsyntax-friendly formatting\nusing JetBrains Mono", CYAN),
    ("🚀", "Generate Button", "One-click code generation\nwith gradient styled button\n& hover animations", GREEN),
    ("🔄", "Regenerate", "Get a different suggestion\nwithout changing input —\njust click regenerate", YELLOW),
    ("🎨", "Highlighted Output", "Original code in gray,\nnew suggestion in green\nwith left border accent", PINK),
    ("⚙️", "Sidebar Settings", "Adjustable max tokens &\ntemperature sliders +\nexample snippet loader", BLUE_LIGHT),
]

for i, (icon, title, desc, color) in enumerate(ui_features):
    row = i // 3
    col = i % 3
    x = Inches(0.8) + col * Inches(4.1)
    y = Inches(1.5) + row * Inches(2.7)

    add_shape(slide, x, y, Inches(3.8), Inches(2.3), BG_CARD, color)
    add_text_box(slide, x + Inches(0.25), y + Inches(0.2), Inches(3.3), Inches(0.5),
                 f"{icon}  {title}", 18, color, bold=True)
    add_text_box(slide, x + Inches(0.25), y + Inches(0.8), Inches(3.3), Inches(1.2),
                 desc, 14, GRAY)


# ═══════════════════════════════════════════════════════════════
# SLIDE 8: Demo / Examples
# ═══════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)

add_text_box(slide, Inches(0.8), Inches(0.5), Inches(6), Inches(0.6),
             "🧪  Example Inputs & Outputs", 30, CYAN, bold=True)
add_accent_line(slide, Inches(0.8), Inches(1.15), Inches(4))

examples = [
    ("Python — Function",
     "def fibonacci(n):\n    if n <= 1:\n        return n",
     "    return fibonacci(n-1) + fibonacci(n-2)"),
    ("Python — Loop",
     "numbers = [1, 2, 3, 4, 5]\nfor num in numbers:",
     "    print(num)"),
    ("Python — Class",
     "class Calculator:\n    def __init__(self):",
     "        self.result = 0\n        self.history = []"),
]

for i, (title, inp, out) in enumerate(examples):
    y = Inches(1.5) + i * Inches(1.9)

    # Title
    add_text_box(slide, Inches(0.8), y, Inches(3), Inches(0.35), title, 14, YELLOW, bold=True)

    # Input block
    add_code_block(slide, Inches(0.8), y + Inches(0.4), Inches(5.5), Inches(1.3), inp, 12)
    # Recolor to gray for input
    slide.shapes[-1].text_frame.paragraphs[0].runs[0].font.color.rgb = GRAY

    # Arrow
    add_text_box(slide, Inches(6.1), y + Inches(0.7), Inches(0.6), Inches(0.4),
                 "→", 24, PURPLE, bold=True, alignment=PP_ALIGN.CENTER)

    # Output block
    add_code_block(slide, Inches(6.8), y + Inches(0.4), Inches(5.7), Inches(1.3), out, 12)

# Note
add_text_box(slide, Inches(0.8), Inches(7), Inches(11.7), Inches(0.3),
             "💡 Outputs may vary due to sampling. Lower temperature → more predictable results.",
             12, DARK_GRAY, alignment=PP_ALIGN.CENTER)


# ═══════════════════════════════════════════════════════════════
# SLIDE 9: Setup & Run
# ═══════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)

add_text_box(slide, Inches(0.8), Inches(0.5), Inches(6), Inches(0.6),
             "▶️  How to Run", 30, CYAN, bold=True)
add_accent_line(slide, Inches(0.8), Inches(1.15), Inches(4))

steps = [
    ("1", "Open Project", 'code "AI Code Auto-Completer"', "Open folder in VS Code"),
    ("2", "Create Venv", "python -m venv venv", "Isolate dependencies"),
    ("3", "Activate", ".\\venv\\Scripts\\activate", "Switch to virtual env"),
    ("4", "Install", "pip install -r requirements.txt", "Downloads ~2 GB first time"),
    ("5", "Run App", "streamlit run app.py", "Opens at localhost:8501"),
]

for i, (num, title, cmd, note) in enumerate(steps):
    y = Inches(1.5) + i * Inches(1.1)

    add_number_badge(slide, Inches(0.8), y + Inches(0.1), num)
    add_text_box(slide, Inches(1.5), y + Inches(0.05), Inches(2), Inches(0.35),
                 title, 16, WHITE, bold=True)
    add_code_block(slide, Inches(3.8), y, Inches(5.5), Inches(0.55), cmd, 13)
    add_text_box(slide, Inches(9.6), y + Inches(0.08), Inches(3.5), Inches(0.35),
                 note, 12, DARK_GRAY)


# ═══════════════════════════════════════════════════════════════
# SLIDE 10: Optimizations & Limitations
# ═══════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)

add_text_box(slide, Inches(0.8), Inches(0.5), Inches(8), Inches(0.6),
             "⚡  Optimizations & Limitations", 30, CYAN, bold=True)
add_accent_line(slide, Inches(0.8), Inches(1.15), Inches(4))

# Optimizations
add_shape(slide, Inches(0.8), Inches(1.5), Inches(5.5), Inches(5.2), BG_CARD, RGBColor(0x31, 0x32, 0x44))
add_text_box(slide, Inches(1.1), Inches(1.65), Inches(5), Inches(0.4),
             "✅  Optimizations", 20, GREEN, bold=True)
add_bullet_text(slide, Inches(1.1), Inches(2.2), Inches(5.0), Inches(4), [
    "Global model caching — loads only once",
    "model.eval() disables dropout for faster inference",
    "torch.no_grad() skips gradient computation",
    "Input truncation at 512 tokens prevents OOM",
    "Lightweight DistilGPT2 (82M vs GPT-2's 124M)",
    "Repetition penalty avoids degenerate loops",
    "CPU-only — no GPU drivers needed",
], 14, GRAY, GREEN)

# Limitations
add_shape(slide, Inches(6.8), Inches(1.5), Inches(5.7), Inches(5.2), BG_CARD, RGBColor(0x31, 0x32, 0x44))
add_text_box(slide, Inches(7.1), Inches(1.65), Inches(5), Inches(0.4),
             "⚠️  Current Limitations", 20, YELLOW, bold=True)
add_bullet_text(slide, Inches(7.1), Inches(2.2), Inches(5.2), Inches(4), [
    "DistilGPT2 is a general LM, not code-specific",
    "Suggestions may not always be syntactically correct",
    "Limited context window (512 tokens)",
    "No real-time / keystroke-level suggestions",
    "Single suggestion at a time",
    "No fine-tuning — uses pretrained weights only",
    "Best suited for Python; basic multi-lang support",
], 14, GRAY, YELLOW)


# ═══════════════════════════════════════════════════════════════
# SLIDE 11: Future Enhancements
# ═══════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)

add_text_box(slide, Inches(0.8), Inches(0.5), Inches(6), Inches(0.6),
             "🚀  Future Enhancements", 30, CYAN, bold=True)
add_accent_line(slide, Inches(0.8), Inches(1.15), Inches(4))

enhancements = [
    ("🧠", "Better Model", "Switch to CodeGen or StarCoder\nfor code-specific predictions", PURPLE),
    ("⌨️", "VS Code Extension", "Integrate directly into VS Code\nfor inline suggestions", CYAN),
    ("📝", "Multi-line Output", "Generate entire functions or\ncode blocks at once", GREEN),
    ("🎨", "Syntax Highlighting", "Add proper syntax coloring to\nthe suggestion output", YELLOW),
    ("🌐", "Multi-language", "Better support for JS, Java,\nC++, and more", PINK),
    ("📊", "Confidence Score", "Show model confidence for\neach suggestion", BLUE_LIGHT),
]

for i, (icon, title, desc, color) in enumerate(enhancements):
    row = i // 3
    col = i % 3
    x = Inches(0.8) + col * Inches(4.1)
    y = Inches(1.5) + row * Inches(2.7)

    add_shape(slide, x, y, Inches(3.8), Inches(2.3), BG_CARD, color)
    add_text_box(slide, x + Inches(0.25), y + Inches(0.2), Inches(3.3), Inches(0.5),
                 f"{icon}  {title}", 18, color, bold=True)
    add_text_box(slide, x + Inches(0.25), y + Inches(0.8), Inches(3.3), Inches(1.2),
                 desc, 14, GRAY)


# ═══════════════════════════════════════════════════════════════
# SLIDE 12: Thank You
# ═══════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)

add_text_box(slide, Inches(0), Inches(2), SLIDE_W, Inches(1),
             "🙏", 60, WHITE, alignment=PP_ALIGN.CENTER)
add_text_box(slide, Inches(1.5), Inches(3), Inches(10.3), Inches(0.8),
             "Thank You!", 44, CYAN, bold=True, alignment=PP_ALIGN.CENTER)
add_accent_line(slide, Inches(5), Inches(3.95), Inches(3.3))
add_text_box(slide, Inches(2), Inches(4.3), Inches(9.3), Inches(0.6),
             "AI Code Auto-Completer — Mini Version", 18, GRAY, alignment=PP_ALIGN.CENTER)
add_text_box(slide, Inches(2), Inches(5.2), Inches(9.3), Inches(0.5),
             "Built with Python  •  Hugging Face  •  DistilGPT2  •  Streamlit",
             14, DARK_GRAY, alignment=PP_ALIGN.CENTER)
add_text_box(slide, Inches(2), Inches(6), Inches(9.3), Inches(0.5),
             "100% Local  •  100% Free  •  Zero API Keys",
             14, PURPLE, alignment=PP_ALIGN.CENTER)


# ═══════════════════════════════════════════════════════════════
# SAVE
# ═══════════════════════════════════════════════════════════════
output_path = "AI_Code_AutoCompleter_Presentation.pptx"
prs.save(output_path)
print(f"Presentation saved: {output_path}")
print(f"Slides: {len(prs.slides)}")
