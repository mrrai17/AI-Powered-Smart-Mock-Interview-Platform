
from io import BytesIO
import re
import html
import unicodedata
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import (
    getSampleStyleSheet,
    ParagraphStyle
)
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Preformatted
)


# ---------------- TEXT CLEANING ----------------

def clean_text(value):
    """Normalize text and repair common escaped characters."""

    text = str(value)

    # Convert HTML entities into their original characters
    text = html.unescape(text)

    # Convert escaped newline and tab characters
    text = text.replace("\\r\\n", "\n")
    text = text.replace("\\n", "\n")
    text = text.replace("\\t", "    ")

    replacements = {
        "\u2010": "-",
        "\u2011": "-",
        "\u2012": "-",
        "\u2013": "-",
        "\u2014": "-",
        "\u2212": "-",
        "\u2022": "-",
        "\u00a0": " ",
        "\u2018": "'",
        "\u2019": "'",
        "\u201c": '"',
        "\u201d": '"',
        "\u2026": "...",
        "\u200b": ""
    }

    for old, new in replacements.items():
        text = text.replace(old, new)

    return unicodedata.normalize("NFKC", text)


def safe_text(value):
    """Escape text before inserting it into a ReportLab Paragraph."""

    return escape(clean_text(value))


# ---------------- INLINE MARKDOWN ----------------

def format_inline_markdown(text):
    """Support bold, italic, and inline code."""

    text = safe_text(text)

    # Inline code
    text = re.sub(
        r"`([^`]+)`",
        r'<font name="Courier" color="#17365D">\1</font>',
        text
    )

    # Bold text
    text = re.sub(
        r"\*\*(.+?)\*\*",
        r"<b>\1</b>",
        text
    )

    # Italic text
    text = re.sub(
        r"(?<!\*)\*([^*]+)\*(?!\*)",
        r"<i>\1</i>",
        text
    )

    return text


# ---------------- CODE DETECTION ----------------

def looks_like_code(text):
    """Identify common Python code patterns."""

    code_patterns = [
        r"^\s*import\s+\w+",
        r"^\s*from\s+\w+",
        r"^\s*def\s+\w+",
        r"^\s*class\s+\w+",
        r"^\s*@app\.",
        r"^\s*return\s+",
        r"^\s*if\s+__name__",
        r"^\s*if\s+.+:",
        r"^\s*for\s+.+:",
        r"^\s*while\s+.+:",
        r"^\s*try:",
        r"^\s*except\s+",
        r"^\s*print\(",
        r"^\s*app\s*=",
        r"^\s*response\s*=",
        r"^\s*data\s*="
    ]

    lines = text.splitlines()

    matches = 0

    for line in lines:
        if any(
            re.search(pattern, line)
            for pattern in code_patterns
        ):
            matches += 1

    return matches >= 2 or any(
        marker in text
        for marker in ["```python", "```py"]
    )


# ---------------- CODE FORMATTING ----------------

def format_code_block(code, code_style):
    """Format code without interpreting HTML entities as markup."""

    code = clean_text(code).strip()

    if not code:
        return []

    # Remove Markdown code fences
    code = re.sub(
        r"^```(?:python|py|bash|cmd)?\s*",
        "",
        code,
        flags=re.IGNORECASE
    )

    code = re.sub(
        r"\s*```$",
        "",
        code
    )

    code = code.replace("```", "").strip()

    return [
        Preformatted(
            code,
            code_style,
            maxLineLength=88
        )
    ]


# ---------------- ANSWER FORMATTING ----------------

def format_answer(answer, normal_style, small_style, code_style):
    """Format AI-generated answers with paragraphs and code blocks."""

    answer = clean_text(answer).strip()

    if not answer:
        return [
            Paragraph(
                "No suggested answer available.",
                small_style
            )
        ]

    elements = []

    # Split text into fenced code and normal text
    parts = re.split(
        r"(```.*?```)",
        answer,
        flags=re.DOTALL
    )

    for part in parts:

        if not part.strip():
            continue

        # Markdown fenced code
        if part.startswith("```"):

            elements.append(
                Paragraph(
                    "<b>Code Example</b>",
                    small_style
                )
            )

            elements.append(Spacer(1, 4))

            elements.extend(
                format_code_block(part, code_style)
            )

            elements.append(Spacer(1, 6))

            continue

        # Detect answers that are primarily code
        if looks_like_code(part):

            elements.append(
                Paragraph(
                    "<b>Code Example</b>",
                    small_style
                )
            )

            elements.append(Spacer(1, 4))

            elements.extend(
                format_code_block(part, code_style)
            )

            elements.append(Spacer(1, 6))

            continue

        # Format normal paragraphs and lists
        for line in part.splitlines():

            line = line.strip()

            if not line:
                elements.append(Spacer(1, 4))
                continue

            if re.match(r"^#{1,6}\s+", line):

                heading = re.sub(
                    r"^#{1,6}\s+",
                    "",
                    line
                )

                elements.append(
                    Paragraph(
                        f"<b>{format_inline_markdown(heading)}</b>",
                        normal_style
                    )
                )

            elif re.match(r"^[-*]\s+", line):

                content = re.sub(
                    r"^[-*]\s+",
                    "",
                    line
                )

                elements.append(
                    Paragraph(
                        "- " + format_inline_markdown(content),
                        small_style
                    )
                )

            elif re.match(r"^\d+[.)]\s+", line):

                elements.append(
                    Paragraph(
                        format_inline_markdown(line),
                        small_style
                    )
                )

            else:

                elements.append(
                    Paragraph(
                        format_inline_markdown(line),
                        small_style
                    )
                )

    return elements


# ---------------- PDF GENERATION ----------------

def generate_pdf_report(
    domain,
    role,
    experience,
    difficulty,
    evaluations,
    total_questions,
    questions
):
    """Generate a professional PDF interview performance report."""

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=0.55 * inch,
        leftMargin=0.55 * inch,
        topMargin=0.55 * inch,
        bottomMargin=0.55 * inch
    )

    styles = getSampleStyleSheet()

    # ---------------- PDF STYLES ----------------

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        fontSize=19,
        leading=24,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#17365D"),
        spaceAfter=6
    )

    subtitle_style = ParagraphStyle(
        "Subtitle",
        parent=styles["Normal"],
        fontSize=9,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#666666"),
        spaceAfter=16
    )

    section_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        fontSize=13,
        leading=17,
        textColor=colors.HexColor("#17365D"),
        spaceBefore=12,
        spaceAfter=8
    )

    normal_style = ParagraphStyle(
        "CustomBody",
        parent=styles["BodyText"],
        fontSize=9,
        leading=13,
        spaceAfter=4
    )

    small_style = ParagraphStyle(
        "SmallText",
        parent=normal_style,
        fontSize=8,
        leading=12,
        spaceAfter=3
    )

    question_style = ParagraphStyle(
        "QuestionText",
        parent=normal_style,
        fontSize=10,
        leading=14,
        textColor=colors.HexColor("#17365D")
    )

    card_label_style = ParagraphStyle(
        "CardLabel",
        parent=normal_style,
        fontSize=8,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#555555")
    )

    card_value_style = ParagraphStyle(
        "CardValue",
        parent=normal_style,
        fontSize=15,
        leading=19,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#17365D")
    )

    code_style = ParagraphStyle(
        "CodeBlock",
        fontName="Courier",
        fontSize=7.5,
        leading=11,
        leftIndent=6,
        rightIndent=6,
        borderPadding=7,
        backColor=colors.HexColor("#EDF2F7"),
        textColor=colors.HexColor("#172B4D"),
        spaceBefore=4,
        spaceAfter=7,
        wordWrap="CJK"
    )

    story = []

    # ---------------- HELPER FUNCTION ----------------

    def make_box(content, background_color, border_color=None):

        box = Table(
            [[content]],
            colWidths=[7.35 * inch],
            splitInRow=1
        )

        box.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), background_color),
            (
                "BOX",
                (0, 0),
                (-1, -1),
                0.8,
                border_color or background_color
            ),
            ("LEFTPADDING", (0, 0), (-1, -1), 10),
            ("RIGHTPADDING", (0, 0), (-1, -1), 10),
            ("TOPPADDING", (0, 0), (-1, -1), 9),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
            ("VALIGN", (0, 0), (-1, -1), "TOP")
        ]))

        return box

    # ---------------- REPORT HEADER ----------------

    story.append(
        Paragraph(
            "AI-POWERED SMART MOCK INTERVIEW",
            title_style
        )
    )

    story.append(
        Paragraph(
            "INTERVIEW PERFORMANCE REPORT",
            subtitle_style
        )
    )

    story.append(Spacer(1, 5))

    # ---------------- INTERVIEW DETAILS ----------------

    story.append(
        Paragraph(
            "1. Interview Details",
            section_style
        )
    )

    details = [
        [
            Paragraph("<b>Domain</b>", normal_style),
            Paragraph(safe_text(domain), normal_style)
        ],
        [
            Paragraph("<b>Job Role</b>", normal_style),
            Paragraph(safe_text(role), normal_style)
        ],
        [
            Paragraph("<b>Experience Level</b>", normal_style),
            Paragraph(safe_text(experience), normal_style)
        ],
        [
            Paragraph("<b>Difficulty</b>", normal_style),
            Paragraph(safe_text(difficulty), normal_style)
        ]
    ]

    details_table = Table(
        details,
        colWidths=[2.0 * inch, 5.35 * inch]
    )

    details_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#DCE6F1")),
        ("BACKGROUND", (1, 0), (1, -1), colors.HexColor("#F7F9FC")),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#B4C7E7")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 9),
        ("RIGHTPADDING", (0, 0), (-1, -1), 9),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7)
    ]))

    story.append(details_table)
    story.append(Spacer(1, 10))

    # ---------------- PERFORMANCE SUMMARY ----------------

    attempted = len(evaluations)

    scores = [
        float(item["score"])
        for item in evaluations.values()
    ]

    total_marks = sum(scores)
    maximum_marks = attempted * 10

    average_score = (
        total_marks / attempted
        if attempted else 0
    )

    percentage = (
        (total_marks / maximum_marks) * 100
        if maximum_marks else 0
    )

    if average_score >= 8:
        performance = "Excellent"
    elif average_score >= 6:
        performance = "Good"
    elif average_score >= 4:
        performance = "Average"
    else:
        performance = "Needs Improvement"

    story.append(
        Paragraph(
            "2. Overall Performance",
            section_style
        )
    )

    summary_data = [
        [
            Paragraph("<b>Questions Attempted</b>", card_label_style),
            Paragraph("<b>Total Marks</b>", card_label_style),
            Paragraph("<b>Average Score</b>", card_label_style),
            Paragraph("<b>Percentage</b>", card_label_style)
        ],
        [
            Paragraph(f"{attempted}/{total_questions}", card_value_style),
            Paragraph(f"{total_marks:.1f}/{maximum_marks}", card_value_style),
            Paragraph(f"{average_score:.2f}/10", card_value_style),
            Paragraph(f"{percentage:.1f}%", card_value_style)
        ]
    ]

    summary_table = Table(
        summary_data,
        colWidths=[1.8375 * inch] * 4
    )

    summary_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#EAF2F8")),
        ("BOX", (0, 0), (-1, -1), 0.8, colors.HexColor("#9FBAD0")),
        ("INNERGRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#B4C7E7")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 9),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 9)
    ]))

    story.append(summary_table)
    story.append(Spacer(1, 10))

    story.append(
        make_box(
            Paragraph(
                f"<b>Performance Summary:</b> {safe_text(performance)}",
                normal_style
            ),
            colors.HexColor("#E2F0D9"),
            colors.HexColor("#A9D18E")
        )
    )

    story.append(Spacer(1, 8))

    # ---------------- QUESTION-WISE EVALUATION ----------------

    story.append(
        Paragraph(
            "3. Individual Question Evaluations",
            section_style
        )
    )

    for index in sorted(evaluations):

        evaluation = evaluations[index]

        question = (
            questions[index]
            if isinstance(index, int) and 0 <= index < len(questions)
            else "Question text unavailable."
        )

        score = float(evaluation["score"])

        strengths = evaluation.get("strengths", [])
        improvements = evaluation.get("improvements", [])

        feedback = evaluation.get(
            "feedback",
            "No feedback available."
        )

        suggested_answer = evaluation.get(
            "suggested_answer",
            "No suggested answer available."
        )

        question_content = []

        question_content.append(
            Paragraph(
                f"<b>QUESTION {index + 1}</b>"
                f" &nbsp;&nbsp; | &nbsp;&nbsp; "
                f"<b>Score: {score:.1f}/10</b>",
                normal_style
            )
        )

        question_content.append(Spacer(1, 5))

        question_content.append(
            Paragraph(
                f"<b>Interview Question:</b><br/>"
                f"{safe_text(question)}",
                question_style
            )
        )

        question_content.append(Spacer(1, 8))

        question_content.append(
            Paragraph("<b>Strengths</b>", normal_style)
        )

        if strengths:
            for point in strengths:
                question_content.append(
                    Paragraph(
                        "- " + safe_text(point),
                        small_style
                    )
                )
        else:
            question_content.append(
                Paragraph(
                    "No strengths recorded.",
                    small_style
                )
            )

        question_content.append(Spacer(1, 6))

        question_content.append(
            Paragraph(
                "<b>Areas for Improvement</b>",
                normal_style
            )
        )

        if improvements:
            for point in improvements:
                question_content.append(
                    Paragraph(
                        "- " + safe_text(point),
                        small_style
                    )
                )
        else:
            question_content.append(
                Paragraph(
                    "No improvements recorded.",
                    small_style
                )
            )

        question_content.append(Spacer(1, 6))

        question_content.append(
            Paragraph(
                f"<b>Personalized Feedback:</b><br/>"
                f"{safe_text(feedback)}",
                small_style
            )
        )

        question_content.append(Spacer(1, 6))

        question_content.append(
            Paragraph(
                "<b>Suggested Answer:</b>",
                normal_style
            )
        )

        question_content.extend(
            format_answer(
                suggested_answer,
                normal_style,
                small_style,
                code_style
            )
        )

        question_box = make_box(
            question_content,
            colors.HexColor("#F7F9FC"),
            colors.HexColor("#B4C7E7")
        )

        story.append(question_box)
        story.append(Spacer(1, 10))

    # ---------------- FOOTER NOTE ----------------

    story.append(Spacer(1, 10))

    story.append(
        make_box(
            Paragraph(
                "<b>Disclaimer:</b> Scores and feedback are "
                "AI-generated practice assessments. They are "
                "intended to support interview preparation and "
                "are not official interview results.",
                small_style
            ),
            colors.HexColor("#FFF2CC"),
            colors.HexColor("#FFD966")
        )
    )

    # ---------------- BUILD PDF ----------------

    document.build(story)

    pdf_data = buffer.getvalue()
    buffer.close()

    return pdf_data
