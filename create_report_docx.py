from pathlib import Path

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt, RGBColor

ROOT = Path(__file__).resolve().parent
TEST_ROOT = ROOT / "25440338" / "MCS2301" / "tests"
OUTPUT = ROOT / "report.docx"


def add_heading(doc, text, level=1):
    paragraph = doc.add_heading(text, level=level)
    paragraph.paragraph_format.keep_with_next = True
    return paragraph


def add_body(doc, text):
    paragraph = doc.add_paragraph()
    paragraph.paragraph_format.space_after = Pt(6)
    paragraph.paragraph_format.line_spacing = 1.08
    paragraph.add_run(text)
    return paragraph


def add_code(doc, text):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = table.cell(0, 0)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    paragraph = cell.paragraphs[0]
    run = paragraph.add_run(text)
    run.font.name = "Courier New"
    run.font.size = Pt(8)
    paragraph.paragraph_format.space_after = Pt(0)
    return table


def add_table(doc, headers, rows, widths=None):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    header_cells = table.rows[0].cells
    for index, header in enumerate(headers):
        header_cells[index].text = header
        for run in header_cells[index].paragraphs[0].runs:
            run.bold = True
            run.font.color.rgb = RGBColor(255, 255, 255)
        header_cells[index]._tc.get_or_add_tcPr().append(
            __import__("docx").oxml.parse_xml(
                r'<w:shd {} w:fill="183153"/>'.format(
                    'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
                )
            )
        )
    for row in rows:
        cells = table.add_row().cells
        for index, value in enumerate(row):
            cells[index].text = str(value)
            if widths:
                cells[index].width = widths[index]
    return table


def test_rows():
    rows = []
    for folder in ("public", "mine"):
        folder_path = TEST_ROOT / folder
        if not folder_path.exists():
            continue
        for path in sorted(folder_path.glob("*.ml")):
            text = path.read_text(encoding="utf-8")
            expects = [line.strip().lstrip("# ").strip() for line in text.splitlines() if "# expect" in line]
            if any("TYPE ERROR" in item for item in expects):
                category = "Type error"
            elif any("PARSE ERROR" in item for item in expects):
                category = "Parse error"
            elif any("RUNTIME ERROR" in item for item in expects):
                category = "Runtime error"
            else:
                category = "Successful run"
            rows.append((path.name, category, "; ".join(expects[:4])))
    return rows


def build():
    document = Document()
    section = document.sections[0]
    section.top_margin = Inches(0.65)
    section.bottom_margin = Inches(0.65)
    section.left_margin = Inches(0.75)
    section.right_margin = Inches(0.75)

    styles = document.styles
    styles["Normal"].font.name = "Aptos"
    styles["Normal"].font.size = Pt(10)
    for style_name in ("Title", "Subtitle", "Heading 1", "Heading 2"):
        styles[style_name].font.name = "Aptos Display"
    styles["Heading 1"].font.color.rgb = RGBColor(24, 49, 83)
    styles["Heading 2"].font.color.rgb = RGBColor(49, 93, 133)

    title = document.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.paragraph_format.space_before = Pt(90)
    run = title.add_run("MCS2301 Principles of Programming Languages")
    run.bold = True
    run.font.size = Pt(16)

    subtitle = document.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = subtitle.add_run("MiniLang: Syntax, Semantics, and Implementation")
    run.bold = True
    run.font.size = Pt(20)

    document.add_paragraph()
    add_table(document,
        ["Field", "Details"],
        [
            ("Student", "A.W.P.M Wijethunge"),
            ("Index number", "25440338"),
            ("Email", "awpathum@gmail.com"),
            ("Variant", "d1 = 3, d2 = 8"),
            ("Extra constructs", "A: exclusive or (xor); B: <= and !="),
            ("Power associativity", "Left-associative: 2 ^ 3 ^ 2 = 64"),
            ("Git repository", "https://github.com/awpathum/PPL_MiniLang.git"),
            ("Commit under review", "6b6d27ca1d4a923f4947891226cec25490ef0887"),
            ("Final tag", "PENDING: create tag final before submission"),
            ("YouTube video", "PENDING: upload an Unlisted video and replace this value"),
        ],
    )
    add_body(document, "This submission was implemented independently. The report and code are reproducible from the listed repository.")

    document.add_page_break()

    add_heading(document, "1. Variant", 1)
    add_body(document, "The source index number is 25440338. Therefore d1 = 3 and d2 = 8. Since d1 is odd, ^ is left-associative, so 2 ^ 3 ^ 2 evaluates as (2 ^ 3) ^ 2 = 64.")
    add_body(document, "Construct A is exclusive-or, using the spelling xor. Construct B is the comparison row selected by the tie-breaker: <= and !=. Because both digits identify the same row, the PDF tie-breaker advances Construct B to the following row.")
    add_body(document, "Task 1 test sentences are: 2 ^ 3 ^ 2 - 4 - 1 * 3, true or false xor true and false, and 1 + 2 <= 3 and 4 != 5.")
    add_body(document, "Contributors: A.W.P.M Wijethunge - 100%.")

    add_heading(document, "2. Syntax (Task 1)", 1)
    add_body(document, "The grammar in grammar.ebnf separates expression levels so precedence is encoded structurally. The lowest levels are or and xor, followed by and and not. Comparisons, additive operators, multiplicative operators, and power then form progressively tighter levels.")
    add_code(document, (ROOT / "grammar.ebnf").read_text(encoding="utf-8").strip())
    add_body(document, "The grammar is unambiguous because each operator level has exactly one parent level and the power level is left-associative. A comparison is allowed at most once, so chained comparisons do not have an interpretation. Or, xor, and, additive, multiplicative, and power loops consume left-associative sequences.")
    add_body(document, "Contributors: A.W.P.M Wijethunge - 100%.")

    add_heading(document, "3. Parser (Task 2)", 1)
    add_body(document, "The implementation uses recursive-descent methods in minilang_kit/parser.py. parse_expr dispatches let and if expressions, while precedence-specific methods descend from or to primary values.")
    add_body(document, "Left-recursive grammar forms for or, xor, and, additive, multiplicative, power, and comparison are rewritten as loops or guarded methods. This produces left association for power and list operators. Comparisons stop after one operator and leave a second comparison token for EOF validation, producing a parse error rather than silently treating chains as valid.")
    add_body(document, "Operators use BinOp(op, left, right). Xor uses (xor left right), <= uses (<= left right), and != uses (!= left right). Let, if, function definition, and application use Let, If, FunDef, and Call.")
    add_body(document, "Parse errors come from ParseError(line, col, expected) and are printed as exactly one line starting with PARSE ERROR.")
    add_body(document, "Contributors: A.W.P.M Wijethunge - 100%.")

    add_heading(document, "4. Static Semantics (Task 3)", 1)
    add_body(document, "The type checker uses an inherited environment env mapping names to int, bool, or int -> int. Each expression has a synthesized type. A variable lookup fails if its name is absent. Let adds the synthesized value type to a copied environment for the body.")
    add_body(document, "Arithmetic, power, division, and modulo require int operands and synthesize int. And, or, and xor require bool operands and synthesize bool. < and <= require ints and synthesize bool. == and != require matching int or bool operands and synthesize bool.")
    add_body(document, "If requires a bool condition and equal branch types. A function definition binds its parameter to int and its name to int -> int while checking the body and rest expression. A call requires a known function and an int argument, and synthesizes int.")
    add_body(document, "Contributors: A.W.P.M Wijethunge - 100%.")

    add_heading(document, "5. Dynamic Semantics (Task 4)", 1)
    add_body(document, "The interpreter dispatches every AST node and uses closures for function values under static scope. A closure retains the parameter, body, and defining environment. Static calls evaluate the body in a copy of that environment plus the argument. Dynamic calls evaluate in the caller environment plus the argument.")
    add_body(document, "Integer division rounds toward zero by using abs(a) // abs(b) and restoring a sign. Negative exponents and division/modulo by zero raise RuntimeErrorML. And/or are short-circuit, and xor compares the Boolean values of its operands.")
    add_heading(document, "Original scoping test A", 2)
    add_code(document, "let x = 2 in\nlet fun f(n) = n + x in\nlet x = 100 in\nf(3) + x")
    add_body(document, "Static scope returns 105: f is bound where x is 2, and the inner x is 100. Dynamic scope returns 203: f uses the call environment where x is 100.")
    add_heading(document, "Original scoping test B", 2)
    add_code(document, "let base = 4 in\nlet fun addbase(n) = n + base in\nlet base = 20 in\naddbase(5)")
    add_body(document, "Static scope returns 9 and dynamic scope returns 25.")
    add_body(document, "Contributors: A.W.P.M Wijethunge - 100%.")

    add_heading(document, "6. Design Trade-offs and Limitations (Task 5)", 1)
    add_body(document, "A hand-written recursive-descent parser is explicit and small, but it requires each precedence rule to be maintained manually. A parser generator would reduce grammar/dispatcher boilerplate, but it would add a tool or library and conflict with the assignment restriction. The current approach makes error positions and left-associative rewrites straightforward to trace.")
    add_body(document, "A key limitation is that chained comparisons are rejected. A future implementation could define a clearer rule for chained comparisons and test it consistently. The parser's parse_comparison method is the local extension point for this change.")
    add_body(document, "Contributors: A.W.P.M Wijethunge - 100%.")

    add_heading(document, "7. Individual Contributions", 1)
    add_table(document,
        ["Student", "Tasks / files / sections", "Estimated share"],
        [("A.W.P.M Wijethunge", "Lexer and parser; AST and CLI; type checker; interpreter; static/dynamic scope; tests; report Sections 1–6", "100%")],
    )

    add_heading(document, "Appendix A. Attribute Grammar", 1)
    add_table(document,
        ["Production", "Semantic rules"],
        [
            ("n", "T(n) = int"),
            ("true / false", "T(b) = bool"),
            ("x", "T(x) = lookup(env, x); undeclared -> type error"),
            ("e1 op e2, arithmetic", "If T(e1)=T(e2)=int then int else type error"),
            ("e1 < e2 / e1 <= e2", "If T(e1)=T(e2)=int then bool else type error"),
            ("e1 == e2 / e1 != e2", "If types match and are int/bool then bool else type error"),
            ("e1 and e2 / or / xor", "If both bool then bool else type error"),
            ("let x=e1 in e2", "T(e2) under env[x <- T(e1)]"),
            ("if c then e2 else e3", "If T(c)=bool and T(e2)=T(e3) then that type else type error"),
            ("let fun f(x)=e1 in e2", "Check e1 under env[x:int,f:int->int]; rest under env[f:int->int]"),
            ("f(e)", "If lookup(f)=int->int and T(e)=int then int else type error"),
        ],
    )

    add_heading(document, "Appendix B. Big-Step Operational Semantics", 1)
    add_code(document, "Let:\n⟨e1, env⟩ ⇓ v1    ⟨e2, env[x↦v1]⟩ ⇓ v2\n------------------------------------------ [LET]\n⟨let x=e1 in e2, env⟩ ⇓ v2")
    add_code(document, "If true:\n⟨c, env⟩ ⇓ true    ⟨e1, env⟩ ⇓ v\n---------------------------------------- [IF-T]\n⟨if c then e1 else e2, env⟩ ⇓ v")
    add_code(document, "If false:\n⟨c, env⟩ ⇓ false    ⟨e2, env⟩ ⇓ v\n---------------------------------------- [IF-F]\n⟨if c then e1 else e2, env⟩ ⇓ v")
    add_code(document, "Function application:\nClosure: <x, body, env_def>\n⟨arg, env_call⟩ ⇓ v\n⟨body, env_def[x↦v]⟩ ⇓ r          [APP-STATIC]\n⟨f(arg), env_call⟩ ⇓ r\n\n⟨body, env_call[x↦v]⟩ ⇓ r          [APP-DYNAMIC]\n⟨f(arg), env_call⟩ ⇓ r")

    add_heading(document, "Appendix C. Test Results", 1)
    add_body(document, "Command: python3 run_tests.py tests/public tests/mine --out ../../../results.txt. The most recent run is 41/41 expectations passed, with 14 test programs.")
    add_table(document,
        ["Program", "Category", "Expected behavior"],
        test_rows(),
    )
    add_body(document, "Key verified outputs: public arithmetic = 17; let/if = 10; static scoping = 7; dynamic scoping = 0; mismatched-if = TYPE ERROR; missing-in parse = PARSE ERROR at 3:11; xor = true; <=/!= = true; scoping A = 105/203; scoping B = 9/25; division by zero = RUNTIME ERROR.")

    add_heading(document, "Appendix D. Parse Trees and Full Grammar", 1)
    add_heading(document, "Full grammar", 2)
    add_code(document, (ROOT / "grammar.ebnf").read_text(encoding="utf-8").strip())
    add_heading(document, "Three parse trees", 2)
    add_code(document, (ROOT / "parse" / "tree.txt").read_text(encoding="utf-8").strip())

    document.core_properties.title = "MCS2301 MiniLang Assignment Report"
    document.core_properties.author = "A.W.P.M Wijethunge"
    document.save(OUTPUT)
    print(OUTPUT)


if __name__ == "__main__":
    build()
