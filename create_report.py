from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle,
    Preformatted, KeepTogether,
)

ROOT = Path(__file__).resolve().parent
TEST_ROOT = ROOT / "25440338" / "MCS2301" / "tests"
OUTPUT = ROOT / "report.pdf"

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="TitleCentered", parent=styles["Title"], alignment=TA_CENTER, leading=22))
styles.add(ParagraphStyle(name="Section", parent=styles["Heading1"], textColor=colors.HexColor("#183153"), spaceBefore=6, spaceAfter=8))
styles.add(ParagraphStyle(name="Subsection", parent=styles["Heading2"], textColor=colors.HexColor("#315d85"), spaceBefore=8, spaceAfter=5))
styles.add(ParagraphStyle(name="BodyCompact", parent=styles["BodyText"], fontSize=9.5, leading=13))
styles.add(ParagraphStyle(name="Small", parent=styles["BodyText"], fontSize=8, leading=10))
styles.add(ParagraphStyle(name="ReportCode", parent=styles["BodyText"], fontName="Courier", fontSize=7.5, leading=9, leftIndent=4))


def para(text, style="BodyCompact"):
    return Paragraph(text, styles[style])


def code(text):
    return Preformatted(text, styles["ReportCode"])


def section_title(number, title):
    return para(f"{number}. {title}", "Section")


def table(rows, widths=None):
    t = Table(rows, colWidths=widths, repeatRows=1, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#183153")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#9aabb8")),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 7.5),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#eef3f7")]),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return t


def test_rows():
    rows = [["Program", "Category", "Expected behavior"]]
    for folder in ("public", "mine"):
        folder_path = TEST_ROOT / folder
        if not folder_path.exists():
            continue
        for path in sorted(folder_path.glob("*.ml")):
            text = path.read_text(encoding="utf-8")
            expects = [line.strip().lstrip("# ").strip() for line in text.splitlines() if "# expect" in line]
            first_line = next((line.strip().lstrip("# ").strip() for line in text.splitlines()[1:] if line.strip()), "")
            if any("TYPE ERROR" in x for x in expects):
                category = "Type error"
            elif any("PARSE ERROR" in x for x in expects):
                category = "Parse error"
            elif any("RUNTIME ERROR" in x for x in expects):
                category = "Runtime error"
            else:
                category = "Successful run"
            rows.append([path.name, category, "; ".join(expects[:4])])
    return rows


def build():
    doc = SimpleDocTemplate(
        str(OUTPUT), pagesize=A4,
        rightMargin=16*mm, leftMargin=16*mm,
        topMargin=14*mm, bottomMargin=14*mm,
        title="MCS2301 MiniLang Assignment Report",
        author="A.W.P.M Wijethunge",
    )
    story = []

    story += [
        Spacer(1, 25*mm),
        para("MCS2301 Principles of Programming Languages", "Title"),
        Spacer(1, 4*mm),
        para("MiniLang: Syntax, Semantics, and Implementation", "TitleCentered"),
        Spacer(1, 12*mm),
        table([
            ["Field", "Details"],
            ["Student", "A.W.P.M Wijethunge"],
            ["Index number", "25440338"],
            ["Email", "awpathum@gmail.com"],
            ["Variant", "d1 = 3, d2 = 8"],
            ["Extra constructs", "A: exclusive or (xor); B: <= and !="],
            ["Power associativity", "Left-associative: 2 ^ 3 ^ 2 = 64"],
            ["Git repository", "https://github.com/awpathum/PPL_MiniLang.git"],
            ["Commit under review", "6b6d27ca1d4a923f4947891226cec25490ef0887"],
            ["Final tag", "PENDING: create tag final after report submission"],
            ["YouTube video", "PENDING: upload Unlisted video and replace this value"],
        ], [38*mm, 125*mm]),
        Spacer(1, 10*mm),
        para("This submission was implemented independently. The report and code are reproducible from the listed repository.", "Small"),
        PageBreak(),
    ]

    story += [
        section_title("1", "Variant"),
        para("The source index number is <b>25440338</b>. Therefore d1 = 3 and d2 = 8. Since d1 is odd, ^ is left-associative, so 2 ^ 3 ^ 2 evaluates as (2 ^ 3) ^ 2 = 64."),
        para("Construct A is exclusive-or, using the spelling <b>xor</b>. Construct B is the comparison row selected by the tie-breaker: <= and !=. Because both digits identify the same row, the PDF tie-breaker advances Construct B to the following row."),
        para("Task 1 test sentences are: <b>2 ^ 3 ^ 2 - 4 - 1 * 3</b>, <b>true or false xor true and false</b>, and <b>1 + 2 <= 3 and 4 != 5</b>."),
        para("Contributors: A.W.P.M Wijethunge - 100%."),
        PageBreak(),

        section_title("2", "Syntax (Task 1)"),
        para("The grammar in [grammar.ebnf](grammar.ebnf) separates expression levels so precedence is encoded structurally. The lowest levels are or and xor, followed by and and not. Comparisons, additive operators, multiplicative operators, and power then form progressively tighter levels."),
        code((ROOT / "grammar.ebnf").read_text(encoding="utf-8").strip()),
        Spacer(1, 3*mm),
        para("The grammar is unambiguous because each operator level has exactly one parent level and the power level is left-associative. A comparison is allowed at most once, so chained comparisons do not have an interpretation. Or, xor, and, additive, multiplicative, and power loops consume left-associative sequences."),
        para("Contributors: A.W.P.M Wijethunge - 100%."),
        PageBreak(),

        section_title("3", "Parser (Task 2)"),
        para("The implementation uses recursive-descent methods in <b>minilang_kit/parser.py</b>. [parse_expr()](25440338/MCS2301/minilang_kit/parser.py) dispatches let and if expressions, while precedence-specific methods descend from or to primary values."),
        para("The left-recursive grammar forms for or, xor, and, additive, multiplicative, power, and comparison are rewritten as while-loops. This yields left association. Comparisons stop after one operator and leave a second comparison token for EOF validation, producing a parse error rather than silently treating chains as valid."),
        para("AST nodes are Python dataclasses. Operators use BinOp(op, left, right); not uses Not; let, if, function definition, and application use Let, If, FunDef, and Call. Xor uses (xor left right), <= uses (<= left right), and != uses (!= left right)."),
        para("Parse errors come from ParseError(line, col, expected) and are printed as exactly one line. The CLI catches MiniLangError and returns the required prefix."),
        para("Contributors: A.W.P.M Wijethunge - 100%."),
        PageBreak(),

        section_title("4", "Static Semantics (Task 3)"),
        para("The type checker uses an inherited environment env mapping names to int, bool, or int -> int. Each expression has a synthesized type. A variable lookup fails if its name is absent. Let adds the synthesized value type to a copied environment for the body."),
        para("Arithmetic, /^/, division, and modulo require int operands and synthesize int. And, or, and xor require bool operands and synthesize bool. < and <= require ints and synthesize bool. == and != require matching int or bool operands and synthesize bool."),
        para("If requires a bool condition and equal branch types. A function definition binds its parameter to int and its name to int -> int while checking the body and rest expression. A call requires a known function and an int argument, and synthesizes int."),
        para("Contributors: A.W.P.M Wijethunge - 100%."),
        PageBreak(),

        section_title("5", "Dynamic Semantics (Task 4)"),
        para("The interpreter dispatches every AST node and uses closures for function values under static scope. A closure retains the parameter, body, and defining environment. Static calls evaluate the body in a copy of that environment plus the argument. Dynamic calls evaluate in the caller environment plus the argument."),
        para("Integer division rounds toward zero by using abs(a) // abs(b) and restoring a sign. Negative exponents and division/modulo by zero raise RuntimeErrorML. And/or are short-circuit, and xor compares the Boolean values of its operands."),
        para("Original scoping test A:", "Subsection"),
        code("let x = 2 in\nlet fun f(n) = n + x in\nlet x = 100 in\nf(3) + x"),
        para("Static scope returns 105: f is bound to a closure where x is 2, and the inner x is 100. Dynamic scope returns 203: f uses the call environment where x is 100."),
        para("Original scoping test B:", "Subsection"),
        code("let base = 4 in\nlet fun addbase(n) = n + base in\nlet base = 20 in\naddbase(5)"),
        para("Static scope returns 9 and dynamic scope returns 25."),
        para("Contributors: A.W.P.M Wijethunge - 100%."),
        PageBreak(),

        section_title("6", "Design Trade-offs and Limitations (Task 5)"),
        para("A hand-written recursive-descent parser is explicit and small, but it requires each precedence rule to be maintained manually. A parser generator would reduce grammar/dispatcher boilerplate, but it would add an external tool or library and conflict with the assignment restriction. The current approach makes error positions and left-associative rewrites straightforward to trace."),
        para("A key limitation is that chained comparisons are rejected, even though a future implementation could permit or reject them based on a well-defined Boolean-semantics rule. The current fix can be made by defining a dedicated comparison loop and deciding whether to reject the second operator, as required by this assignment, or synthesize conjunction. The parser already has the cheapest local extension point: parse_comparison."),
        para("Contributors: A.W.P.M Wijethunge - 100%."),
        PageBreak(),

        section_title("7", "Individual Contributions"),
        table([
            ["Student", "Tasks / files / sections", "Estimated share"],
            ["A.W.P.M Wijethunge", "Lexer and parser; AST and CLI; type checker; interpreter; static/dynamic scope; tests; report Sections 1–6", "100%"],
        ], [38*mm, 98*mm, 27*mm]),
        PageBreak(),

        section_title("Appendix A", "Attribute Grammar"),
        table([
            ["Production", "Semantic rules"],
            ["n", "T(n) = int"],
            ["true / false", "T(b) = bool"],
            ["x", "T(x) = lookup(env, x); undeclared -> type error"],
            ["-e", "if T(e)=int then int else type error"],
            ["e1 op e2, arithmetic", "if T(e1)=T(e2)=int then int else type error"],
            ["e1 < e2 / e1 <= e2", "if T(e1)=T(e2)=int then bool else type error"],
            ["e1 == e2 / e1 != e2", "if types match and are int/bool then bool else type error"],
            ["e1 and e2 / or / xor", "if both bool then bool else type error"],
            ["let x=e1 in e2", "T(e2) under env[x <- T(e1)]"],
            ["if c then e2 else e3", "if T(c)=bool and T(e2)=T(e3) then that type else type error"],
            ["let fun f(x)=e1 in e2", "check e1 under env[x:int,f:int->int]; rest under env[f:int->int]"],
            ["f(e)", "if lookup(f)=int->int and T(e)=int then int else type error"],
        ], [62*mm, 101*mm]),
        PageBreak(),

        section_title("Appendix B", "Big-Step Operational Semantics"),
        code("Let"),
        code("  ⟨e1, env⟩ ⇓ v1    ⟨e2, env[x↦v1]⟩ ⇓ v2\n  ------------------------------------------  [LET]\n  ⟨let x=e1 in e2, env⟩ ⇓ v2"),
        Spacer(1, 4*mm),
        code("If - true and false"),
        code("  ⟨c, env⟩ ⇓ true    ⟨e1, env⟩ ⇓ v\n  ----------------------------------------  [IF-T]\n  ⟨if c then e1 else e2, env⟩ ⇓ v\n\n  ⟨c, env⟩ ⇓ false    ⟨e2, env⟩ ⇓ v\n  ----------------------------------------  [IF-F]\n  ⟨if c then e1 else e2, env⟩ ⇓ v"),
        Spacer(1, 4*mm),
        code("Function application"),
        code("  Closure: <x, body, env_def>\n  ⟨arg, env_call⟩ ⇓ v\n  ⟨body, env_def[x↦v]⟩ ⇓ r          [APP-STATIC]\n  --------------------------------\n  ⟨f(arg), env_call⟩ ⇓ r\n\n  ⟨body, env_call[x↦v]⟩ ⇓ r          [APP-DYNAMIC]\n  --------------------------------\n  ⟨f(arg), env_call⟩ ⇓ r"),
        PageBreak(),

        section_title("Appendix C", "Test Results"),
        para("Command: <b>python3 run_tests.py tests/public tests/mine --out ../../../results.txt</b>. The most recent run is 41/41 expectations passed, with 14 test programs."),
        table(test_rows(), [45*mm, 28*mm, 90*mm]),
        Spacer(1, 4*mm),
        para("Key verified outputs: public arithmetic = 17; let/if = 10; static scoping = 7; dynamic scoping = 0; mismatched-if = TYPE ERROR; missing-in parse = PARSE ERROR at 3:11; xor = true; <=/!= = true; scoping A = 105/203; scoping B = 9/25; division by zero = RUNTIME ERROR.", "Small"),
        PageBreak(),

        section_title("Appendix D", "Parse Trees and Full Grammar"),
        para("Full grammar:", "Subsection"),
        code((ROOT / "grammar.ebnf").read_text(encoding="utf-8").strip()),
        para("Three parse trees:", "Subsection"),
        code((ROOT / "parse" / "tree.txt").read_text(encoding="utf-8").strip()),
    ]

    def add_page_number(canvas, doc):
        canvas.saveState()
        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(colors.HexColor("#526777"))
        canvas.drawRightString(A4[0]-16*mm, 8*mm, f"Page {doc.page}")
        canvas.restoreState()

    doc.build(story, onFirstPage=add_page_number, onLaterPages=add_page_number)


if __name__ == "__main__":
    build()
    print(OUTPUT)
