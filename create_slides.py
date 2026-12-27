from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "slides.pptx"

NAVY = RGBColor(24, 49, 83)
BLUE = RGBColor(49, 93, 133)
LIGHT = RGBColor(238, 243, 247)
INK = RGBColor(33, 43, 54)
WHITE = RGBColor(255, 255, 255)
GREEN = RGBColor(42, 115, 92)
ORANGE = RGBColor(196, 112, 48)


def set_slide_bg(slide, color=WHITE):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_text(slide, text, x, y, w, h, size=20, color=INK,
             bold=False, align=PP_ALIGN.LEFT, font="Aptos"):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame = box.text_frame
    frame.clear()
    frame.word_wrap = True
    frame.margin_left = Inches(0.05)
    frame.margin_right = Inches(0.05)
    frame.margin_top = Inches(0.03)
    frame.margin_bottom = Inches(0.03)
    paragraph = frame.paragraphs[0]
    paragraph.alignment = align
    run = paragraph.add_run()
    run.text = text
    run.font.name = font
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    return box


def add_title(slide, title, subtitle=None):
    add_text(slide, title, 0.6, 0.35, 12.1, 0.55, 28, NAVY, True)
    line = slide.shapes.add_shape(1, Inches(0.6), Inches(1.02), Inches(12.1), Inches(0.03))
    line.fill.solid()
    line.fill.fore_color.rgb = BLUE
    line.line.fill.background()
    if subtitle:
        add_text(slide, subtitle, 0.62, 1.12, 12.0, 0.35, 11, BLUE, False)


def add_bullets(slide, items, x=0.75, y=1.55, w=11.8, h=5.2,
                size=20, accent=BLUE):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame = box.text_frame
    frame.clear()
    frame.word_wrap = True
    for index, item in enumerate(items):
        paragraph = frame.paragraphs[0] if index == 0 else frame.add_paragraph()
        paragraph.text = item
        paragraph.level = 0
        paragraph.space_after = Pt(13)
        paragraph.font.name = "Aptos"
        paragraph.font.size = Pt(size)
        paragraph.font.color.rgb = INK
        paragraph.text = ""
        prefix = paragraph.add_run()
        prefix.text = "• "
        prefix.font.bold = True
        prefix.font.color.rgb = accent
        content = paragraph.add_run()
        content.text = item
        content.font.name = "Aptos"
        content.font.size = Pt(size)
        content.font.color.rgb = INK
    return box


def add_code(slide, code, x, y, w, h, size=16):
    shape = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame = shape.text_frame
    frame.clear()
    frame.word_wrap = True
    frame.margin_left = Inches(0.18)
    frame.margin_right = Inches(0.18)
    frame.margin_top = Inches(0.12)
    frame.margin_bottom = Inches(0.12)
    paragraph = frame.paragraphs[0]
    run = paragraph.add_run()
    run.text = code
    run.font.name = "Courier New"
    run.font.size = Pt(size)
    run.font.color.rgb = INK
    shape.fill.solid()
    shape.fill.fore_color.rgb = LIGHT
    shape.line.color.rgb = RGBColor(154, 171, 184)
    return shape


def add_notes(slide, text):
    notes = slide.notes_slide.notes_text_frame
    notes.text = text


def add_footer(slide, number):
    add_text(slide, f"MCS2301 MiniLang  |  {number}", 10.7, 7.05, 2.0, 0.25,
             8, RGBColor(120, 133, 145), False, PP_ALIGN.RIGHT)


def build():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # 1. Title
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, NAVY)
    add_text(slide, "MiniLang", 0.75, 1.45, 11.8, 0.9, 44, WHITE, True, PP_ALIGN.CENTER)
    add_text(slide, "Syntax, static semantics, and dynamic semantics", 0.75, 2.35,
             11.8, 0.55, 22, RGBColor(214, 228, 239), False, PP_ALIGN.CENTER)
    add_text(slide, "A.W.P.M Wijethunge | 25440338", 0.75, 3.45, 11.8, 0.45,
             18, WHITE, True, PP_ALIGN.CENTER)
    add_text(slide, "d1 = 3  •  d2 = 8  •  xor  •  <= and !=", 0.75, 4.05,
             11.8, 0.45, 16, RGBColor(214, 228, 239), False, PP_ALIGN.CENTER)
    add_text(slide, "MCS2301 Principles of Programming Languages", 0.75, 5.62,
             11.8, 0.4, 12, RGBColor(214, 228, 239), False, PP_ALIGN.CENTER)
    add_notes(slide, "Opening: introduce both members if applicable. State my name, index 25440338, d1=3, d2=8, Construct A xor, and Construct B <= and !=. Then preview the implementation and live demonstration.")

    # 2. Variant
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide)
    add_title(slide, "Variant 3 / 8", "Odd d1 determines left-associative exponentiation")
    add_bullets(slide, [
        "d1 = 3 is odd, so ^ is left-associative",
        "2 ^ 3 ^ 2 = (2 ^ 3) ^ 2 = 64",
        "Construct A is Boolean exclusive-or: xor",
        "Equal row digits activate the tie-breaker for Construct B",
        "Construct B is <= and !=",
    ], y=1.45, size=19)
    add_code(slide, "Task 1 sentences\n2 ^ 3 ^ 2 - 4 - 1 * 3\ntrue or false xor true and false\n1 + 2 <= 3 and 4 != 5", 8.2, 1.55, 4.35, 2.55, 14)
    add_footer(slide, 2)
    add_notes(slide, "Explain how d1 and d2 were derived. Emphasize the left-associative power result and the tie-breaker that changes the second construct to <= and !=.")

    # 3. Grammar and parser
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide)
    add_title(slide, "Grammar and Parser", "Recursive descent; precedence encoded in grammar levels")
    add_code(slide, "or_expr  ::= xor_expr (\"or\" xor_expr)*\nxor_expr ::= and_expr (\"xor\" and_expr)*\nand_expr ::= not_expr (\"and\" not_expr)*\ncomparison ::= additive ((\"<\" | \"<=\" | \"==\" | \"!=\") additive)?\nadditive ::= multiplicative ((\"+\" | \"-\") multiplicative)*\nmultiplicative ::= power ((\"*\" | \"/\" | \"%\") power)*\npower ::= primary (\"^\" primary)*", 0.75, 1.55, 7.05, 3.75, 13)
    add_bullets(slide, [
        "No parser generator or parsing library",
        "Each left-recursive level becomes a loop",
        "Power loop creates left association",
        "Comparison guard accepts at most one operator",
        "AST is built while parsing",
    ], x=8.15, y=1.55, w=4.4, h=3.85, size=16)
    add_footer(slide, 3)
    add_notes(slide, "Name the parser methods and trace a test sentence. Show that parse_comparison handles exactly one comparison, while parse_power uses a loop for left associativity.")

    # 4. AST
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide)
    add_title(slide, "AST and CLI", "One S-expression, one exact result format")
    add_code(slide, "2 ^ 3 ^ 2\n(^ (^ 2 3) 2)\n\ntrue or false xor true and false\n(or true (xor false (and true false)))\n\n1 + 2 <= 3 and 4 != 5\n(and (<= (+ 1 2) 3) (!= 4 5))", 0.75, 1.55, 6.3, 4.35, 16)
    add_bullets(slide, [
        "ast: prints one S-expression",
        "check: prints OK or TYPE ERROR",
        "run: prints only the value",
        "static/dynamic selected by --scope",
        "Parse/type/runtime errors use required prefixes",
    ], x=7.45, y=1.62, w=5.1, h=4.0, size=17)
    add_footer(slide, 4)
    add_notes(slide, "Run an AST command live. Explain one construct from each variant and show that the parser's AST shape reflects precedence and associativity.")

    # 5. Static semantics
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide)
    add_title(slide, "Static Semantics", "Synthesized expression type; inherited environment")
    add_bullets(slide, [
        "env: name to int, bool, or int -> int",
        "Arithmetic and power: int -> int",
        "and, or, xor: bool -> bool",
        "<=: int -> bool",
        "!=: int or bool pair -> bool",
        "if: bool condition and matching branch types",
    ], x=0.75, y=1.5, w=6.3, h=4.7, size=18)
    add_code(slide, "if c then e1 else e2\n\n1. T(c) = bool\n2. T(e1) = T(e2)\n3. synthesize T(e1)", 7.35, 1.55, 5.2, 3.1, 16)
    add_footer(slide, 5)
    add_notes(slide, "Explain the if attribute rule in detail and show how type_of() implements it. Mention unknown variables, mismatched branches, and Boolean arguments to functions.")

    # 6. Dynamic semantics
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide)
    add_title(slide, "Static vs. Dynamic Scoping", "Closures capture the defining environment")
    add_code(slide, "let x = 2 in\nlet fun f(n) = n + x in\nlet x = 100 in\nf(3) + x", 0.75, 1.55, 5.45, 2.55, 16)
    add_bullets(slide, [
        "Static: f sees x = 2 -> 105",
        "Dynamic: f sees caller x = 100 -> 203",
        "Second test: 9 statically, 25 dynamically",
        "Division/modulo by zero is a runtime error",
        "Negative exponent is a runtime error",
    ], x=6.55, y=1.55, w=6.0, h=4.4, size=18)
    add_footer(slide, 6)
    add_notes(slide, "Explain the closure and environment at the call. Run both scoping modes live for the original test and describe why the output differs.")

    # 7. Live demo
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide)
    add_title(slide, "Live Demonstration", "Public suite plus original scope tests")
    add_code(slide, "python3 run_tests.py tests/public tests/mine --out results.txt\n\npython3 minilang.py ast tests/mine/07_xor.ml\npython3 minilang.py check tests/mine/08_comparisons.ml\npython3 minilang.py run tests/mine/09_scoping_original_a.ml --scope=static\npython3 minilang.py run tests/mine/09_scoping_original_a.ml --scope=dynamic", 0.75, 1.55, 11.8, 3.4, 15)
    add_text(slide, "Verified: 41/41 expectations passed", 0.75, 5.35, 11.8, 0.5,
             22, GREEN, True, PP_ALIGN.CENTER)
    add_footer(slide, 7)
    add_notes(slide, "First run the complete suite, then run at least two own tests in both scope modes. Show xor and <=/!= AST or check behavior and one runtime error.")

    # 8. Takeaway
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide)
    add_title(slide, "Result and Takeaway", "From syntax to meaning")
    add_bullets(slide, [
        "Hand-written recursive-descent parser",
        "Attribute-grammar-inspired type checking",
        "Big-step semantics implemented as closures and evaluation",
        "Static and dynamic scope both supported",
        "Main limitation: chained-comparison semantics is intentionally rejected",
        "Next step: a clearer, richer comparison rule",
    ], x=0.75, y=1.45, w=8.2, h=4.85, size=18)
    add_code(slide, "Repository\nhttps://github.com/awpathum/PPL_MiniLang.git\n\nBranch\ndevelop_4", 9.15, 1.55, 3.4, 2.35, 14)
    add_footer(slide, 8)
    add_notes(slide, "Close by summarizing the implementation path and limitation. State the repository URL and invite questions. Both speakers should have presented substantial parts before this slide.")

    prs.core_properties.title = "MiniLang MCS2301 Video Slides"
    prs.core_properties.author = "A.W.P.M Wijethunge"
    prs.save(OUTPUT)
    print(OUTPUT)


if __name__ == "__main__":
    build()
