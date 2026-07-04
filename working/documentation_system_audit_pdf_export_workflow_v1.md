# Documentation System Audit PDF Export Workflow v1

## Purpose

This workflow defines how to export Documentation System Audit private client-use Markdown artifacts to PDF viewing/export artifacts.

This workflow does not alter source Markdown authority.

This workflow does not authorize public release, public posting, quote sharing, paid use, proposal language, contract language, or public service listing.

## Authority Boundary

- Markdown files remain the source of truth.
- PDFs are export/viewing artifacts only.
- PDFs must not be treated as governance artifacts.
- PDFs must not replace Markdown source artifacts.
- If a PDF disagrees with Markdown, the Markdown controls.
- PDF generation does not authorize use beyond existing governance.

## Source Markdown Files

- `docs/engagement/documentation_system_audit_private_service_explanation_v1.md`
- `docs/engagement/documentation_system_audit_private_intake_message_v1.md`
- `docs/engagement/documentation_system_audit_private_walkthrough_checklist_v1.md`
- `docs/engagement/documentation_system_audit_private_summary_deliverable_template_v1.md`
- `docs/engagement/documentation_system_audit_private_quote_artifact_template_v1.md`

## Output Directory

`exports/pdf/documentation_system_audit/`

## Planned PDF Outputs

- `exports/pdf/documentation_system_audit/documentation_system_audit_private_service_explanation_v1.pdf`
- `exports/pdf/documentation_system_audit/documentation_system_audit_private_intake_message_v1.pdf`
- `exports/pdf/documentation_system_audit/documentation_system_audit_private_walkthrough_checklist_v1.pdf`
- `exports/pdf/documentation_system_audit/documentation_system_audit_private_summary_deliverable_template_v1.pdf`
- `exports/pdf/documentation_system_audit/documentation_system_audit_private_quote_artifact_template_v1.pdf`

## Tool Inspection Result

Tool inspection showed that Python is available:

- `python3`: `/usr/bin/python3`
- Python version: `3.13.5`

Common Markdown-to-PDF tools were not available:

- `pandoc`: not installed
- `wkhtmltopdf`: not installed
- `weasyprint`: not installed
- `markdown-pdf`: not installed
- `md-to-pdf`: not installed
- `grip`: not installed
- `lowdown`: not installed
- `cmark`: not installed
- `commonmark`: not installed
- `libreoffice`: not installed
- `soffice`: not installed

Common JavaScript and package tools were not available:

- `npm`: not installed
- `npx`: not installed
- `node`: not installed
- `pipx`: not installed
- `pip`: not installed

Python PDF and Markdown-related modules were not available:

- `markdown`: not installed
- `weasyprint`: not installed
- `reportlab`: not installed
- `pypandoc`: not installed
- `mistune`: not installed
- `markdown_it`: not installed
- `bs4`: not installed
- `jinja2`: not installed

Because common Markdown-to-PDF tools were not available, no PDF/Markdown Python modules were available, and Python 3.13.5 was available, the selected export path is a repository-local Python 3 standard-library-only PDF exporter.

## Selected Export Method

The selected method is a repository-local Python 3 standard-library-only PDF exporter.

The exporter should:

- read the five approved Markdown source files
- preserve headings as visible section labels
- preserve paragraphs
- preserve bullet lists
- preserve checklist markers as text
- preserve code/path references as text
- use deterministic page size, margins, font selection, line wrapping, and metadata
- avoid external dependencies
- avoid network access
- avoid modifying Markdown files
- write PDFs only to `exports/pdf/documentation_system_audit/`

## Export Verification Requirements

After PDFs are generated, verification must include:

- confirm all five expected PDFs exist
- confirm all five PDFs are non-empty
- confirm no Markdown files changed
- confirm export directory contains only the expected PDF outputs unless later governed
- inspect basic PDF headers
- run grep checks against source Markdown files for corruption/forbidden authorization language as applicable
- treat visual/layout review as advisory unless a later renderer is available

## Use Limits

This workflow does not authorize:

- public release
- public posting
- public service listing
- public pricing
- quote sharing
- paid use
- pilot use
- proposal language
- contract language
- marketing copy
- public proof
- public sample
- public case study
- public testimonial

## Recommended Next Step

Create the repository-local Python 3 standard-library-only PDF exporter as the next step.

Do not create PDFs yet.

Do not modify Markdown files.

Do not modify any other file.
