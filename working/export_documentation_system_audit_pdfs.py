#!/usr/bin/env python3
"""Repository-local standard library-only PDF exporter for DSA artifacts."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import re
import textwrap
import unicodedata


REPO_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = Path("exports/pdf/documentation_system_audit")

SOURCE_TO_OUTPUT = {
    Path("docs/engagement/documentation_system_audit_private_service_explanation_v1.md"): Path(
        "exports/pdf/documentation_system_audit/documentation_system_audit_private_service_explanation_v1.pdf"
    ),
    Path("docs/engagement/documentation_system_audit_private_intake_message_v1.md"): Path(
        "exports/pdf/documentation_system_audit/documentation_system_audit_private_intake_message_v1.pdf"
    ),
    Path("docs/engagement/documentation_system_audit_private_walkthrough_checklist_v1.md"): Path(
        "exports/pdf/documentation_system_audit/documentation_system_audit_private_walkthrough_checklist_v1.pdf"
    ),
    Path("docs/engagement/documentation_system_audit_private_summary_deliverable_template_v1.md"): Path(
        "exports/pdf/documentation_system_audit/documentation_system_audit_private_summary_deliverable_template_v1.pdf"
    ),
    Path("docs/engagement/documentation_system_audit_private_quote_artifact_template_v1.md"): Path(
        "exports/pdf/documentation_system_audit/documentation_system_audit_private_quote_artifact_template_v1.pdf"
    ),
}

PDF_VERSION = "1.4"
PAGE_SIZE = (612.0, 792.0)
MARGINS = {
    "left": 54.0,
    "right": 54.0,
    "top": 54.0,
    "bottom": 54.0,
}
FONTS = {
    "body": {"resource": "F1", "base": "Helvetica", "size": 10.0, "leading": 14.0, "width": 0.52},
    "bold": {"resource": "F2", "base": "Helvetica-Bold", "size": 10.5, "leading": 14.0, "width": 0.54},
    "h1": {"resource": "F2", "base": "Helvetica-Bold", "size": 18.0, "leading": 22.0, "width": 0.56},
    "h2": {"resource": "F2", "base": "Helvetica-Bold", "size": 14.0, "leading": 18.0, "width": 0.55},
    "h3": {"resource": "F2", "base": "Helvetica-Bold", "size": 12.0, "leading": 16.0, "width": 0.55},
    "mono": {"resource": "F3", "base": "Courier", "size": 9.0, "leading": 12.0, "width": 0.60},
}
METADATA = {
    "Title": "Documentation System Audit Private Client-Use Artifacts",
    "Author": "blAIne Professional Services Framework",
    "Creator": "working/export_documentation_system_audit_pdfs.py",
    "Producer": "Python standard library deterministic PDF exporter",
    "CreationDate": "D:20260703000000Z",
    "ModDate": "D:20260703000000Z",
}


@dataclass(frozen=True)
class LayoutLine:
    text: str
    style: str = "body"
    indent: float = 0.0
    space_before: float = 0.0
    space_after: float = 0.0


def read_markdown(path: Path) -> str:
    full_path = REPO_ROOT / path
    if not full_path.is_file():
        raise FileNotFoundError(f"Missing source Markdown file: {path}")
    return full_path.read_text(encoding="utf-8")


def normalize_text(text: str) -> str:
    replacements = {
        "\u2014": " - ",
        "\u2013": "-",
        "\u2018": "'",
        "\u2019": "'",
        "\u201c": '"',
        "\u201d": '"',
        "\u2026": "...",
        "\u00a0": " ",
        "\u2192": "->",
        "\u2713": "x",
        "\u25a0": "",
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    text = unicodedata.normalize("NFKD", text)
    return text.encode("ascii", "ignore").decode("ascii")


def escape_pdf_text(text: str) -> str:
    normalized = normalize_text(text)
    return normalized.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def markdown_to_layout_lines(markdown_text: str) -> list[LayoutLine]:
    layout: list[LayoutLine] = []
    in_code_block = False

    for raw_line in markdown_text.splitlines():
        line = raw_line.rstrip()
        stripped = line.strip()

        if stripped.startswith("```"):
            in_code_block = not in_code_block
            layout.append(LayoutLine(stripped, "mono", space_before=2.0, space_after=2.0))
            continue

        if in_code_block:
            layout.append(LayoutLine(line, "mono"))
            continue

        if not stripped:
            layout.append(LayoutLine("", "body", space_before=4.0, space_after=4.0))
            continue

        heading_match = re.match(r"^(#{1,6})\s+(.*)$", stripped)
        if heading_match:
            level = len(heading_match.group(1))
            text = heading_match.group(2).strip()
            style = "h1" if level == 1 else "h2" if level == 2 else "h3"
            before = 10.0 if layout else 0.0
            layout.append(LayoutLine(text, style, space_before=before, space_after=4.0))
            continue

        if stripped.startswith("|"):
            layout.append(LayoutLine(stripped, "mono"))
            continue

        leading_spaces = len(line) - len(line.lstrip(" "))
        indent = min(36.0, leading_spaces * 3.0)

        if re.match(r"^[-*]\s+", stripped) or re.match(r"^[-*]\s+\[[ xX]\]\s+", stripped):
            layout.append(LayoutLine(stripped, "body", indent=indent + 10.0))
            continue

        if re.match(r"^\d+\.\s+", stripped):
            layout.append(LayoutLine(stripped, "body", indent=indent + 10.0))
            continue

        layout.append(LayoutLine(stripped, "body", indent=indent))

    return layout


def wrap_text(text: str, style: str, indent: float) -> list[str]:
    font = FONTS[style]
    available_width = PAGE_SIZE[0] - MARGINS["left"] - MARGINS["right"] - indent
    max_chars = max(16, int(available_width / (font["size"] * font["width"])))
    normalized = normalize_text(text)
    if not normalized:
        return [""]
    return textwrap.wrap(
        normalized,
        width=max_chars,
        break_long_words=False,
        break_on_hyphens=False,
        replace_whitespace=False,
        drop_whitespace=True,
    ) or [normalized]


def paginate(layout_lines: list[LayoutLine]) -> list[list[tuple[str, str, float, float]]]:
    pages: list[list[tuple[str, str, float, float]]] = [[]]
    y = PAGE_SIZE[1] - MARGINS["top"]

    for item in layout_lines:
        font = FONTS[item.style]
        y -= item.space_before

        if item.text == "":
            y -= font["leading"]
            if y < MARGINS["bottom"]:
                pages.append([])
                y = PAGE_SIZE[1] - MARGINS["top"]
            continue

        chunks = wrap_text(item.text, item.style, item.indent)
        for index, chunk in enumerate(chunks):
            if y - font["leading"] < MARGINS["bottom"]:
                pages.append([])
                y = PAGE_SIZE[1] - MARGINS["top"]
            continuation_indent = 12.0 if index else 0.0
            x = MARGINS["left"] + item.indent + continuation_indent
            pages[-1].append((chunk, item.style, x, y))
            y -= font["leading"]

        y -= item.space_after

    return pages


def pdf_object(number: int, body: bytes) -> bytes:
    return b"%d 0 obj\n" % number + body + b"\nendobj\n"


def pdf_dictionary_string(values: dict[str, str]) -> bytes:
    parts = []
    for key, value in values.items():
        parts.append(f"/{key} ({escape_pdf_text(value)})")
    return ("<< " + " ".join(parts) + " >>").encode("ascii")


def build_page_stream(page: list[tuple[str, str, float, float]]) -> bytes:
    commands = ["0 0 0 rg"]
    for text, style, x, y in page:
        font = FONTS[style]
        escaped = escape_pdf_text(text)
        commands.append(
            f"BT /{font['resource']} {font['size']:.2f} Tf 1 0 0 1 {x:.2f} {y:.2f} Tm ({escaped}) Tj ET"
        )
    return ("\n".join(commands) + "\n").encode("ascii")


def build_pdf_bytes(title: str, markdown_text: str) -> bytes:
    layout = markdown_to_layout_lines(markdown_text)
    pages = paginate(layout)

    objects: dict[int, bytes] = {
        1: b"<< /Type /Catalog /Pages 2 0 R >>",
        3: b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>",
        4: b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>",
        5: b"<< /Type /Font /Subtype /Type1 /BaseFont /Courier /Encoding /WinAnsiEncoding >>",
    }

    page_numbers: list[int] = []
    next_number = 6
    for page in pages:
        stream = build_page_stream(page)
        content_number = next_number
        page_number = next_number + 1
        next_number += 2

        objects[content_number] = (
            f"<< /Length {len(stream)} >>\nstream\n".encode("ascii") + stream + b"endstream"
        )
        objects[page_number] = (
            f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {PAGE_SIZE[0]:.0f} {PAGE_SIZE[1]:.0f}] "
            f"/Resources << /Font << /F1 3 0 R /F2 4 0 R /F3 5 0 R >> >> "
            f"/Contents {content_number} 0 R >>"
        ).encode("ascii")
        page_numbers.append(page_number)

    kids = " ".join(f"{number} 0 R" for number in page_numbers)
    objects[2] = f"<< /Type /Pages /Kids [{kids}] /Count {len(page_numbers)} >>".encode("ascii")

    info_number = next_number
    info_metadata = dict(METADATA)
    info_metadata["Title"] = title
    objects[info_number] = pdf_dictionary_string(info_metadata)

    max_object_number = info_number
    output = bytearray()
    output.extend(f"%PDF-{PDF_VERSION}\n".encode("ascii"))
    output.extend(b"%\xE2\xE3\xCF\xD3\n")

    offsets = [0] * (max_object_number + 1)
    for number in range(1, max_object_number + 1):
        offsets[number] = len(output)
        output.extend(pdf_object(number, objects[number]))

    xref_offset = len(output)
    output.extend(f"xref\n0 {max_object_number + 1}\n".encode("ascii"))
    output.extend(b"0000000000 65535 f \n")
    for number in range(1, max_object_number + 1):
        output.extend(f"{offsets[number]:010d} 00000 n \n".encode("ascii"))
    output.extend(
        (
            f"trailer\n<< /Size {max_object_number + 1} /Root 1 0 R /Info {info_number} 0 R >>\n"
            f"startxref\n{xref_offset}\n%%EOF\n"
        ).encode("ascii")
    )
    return bytes(output)


def ensure_output_path_allowed(output_path: Path) -> Path:
    output_dir = (REPO_ROOT / OUTPUT_DIR).resolve()
    full_output_path = (REPO_ROOT / output_path).resolve()
    if not output_dir.is_dir():
        raise FileNotFoundError(f"Missing output directory: {OUTPUT_DIR}")
    if full_output_path.parent != output_dir:
        raise ValueError(f"Output path is outside allowed directory: {output_path}")
    return full_output_path


def generate_pdf(source_path: Path, output_path: Path) -> Path:
    markdown_text = read_markdown(source_path)
    full_output_path = ensure_output_path_allowed(output_path)
    title = source_path.stem.replace("_", " ").title()
    pdf_bytes = build_pdf_bytes(title, markdown_text)
    full_output_path.write_bytes(pdf_bytes)
    return full_output_path


def export_all() -> list[Path]:
    exported: list[Path] = []
    for source_path, output_path in SOURCE_TO_OUTPUT.items():
        exported.append(generate_pdf(source_path, output_path))
    return exported


def main() -> None:
    exported = export_all()
    print(f"Exported {len(exported)} PDF file(s).")
    for path in exported:
        print(path.relative_to(REPO_ROOT))


if __name__ == "__main__":
    main()
