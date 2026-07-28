"""Shared builders for parsed documents and inspection contexts in tests."""

from __future__ import annotations

from pathlib import Path

from docguard.markdown import parse_markdown_document
from docguard.models import (
    DocumentInspectionContext,
    DocumentTypeConfiguration,
    ParsedMarkdownDocument,
)

DEFAULT_MAX_DOCUMENT_LINES = 400
DEFAULT_MAX_SECTION_LINES = 120


def build_parsed_document(
    temporary_project_directory: Path,
    markdown_text: str,
    document_path: str = "docs/sample.md",
) -> ParsedMarkdownDocument:
    absolute_path = temporary_project_directory / document_path
    absolute_path.parent.mkdir(parents=True, exist_ok=True)
    absolute_path.write_text(markdown_text, encoding="utf-8")
    return parse_markdown_document(absolute_path, document_path)


def build_inspection_context(
    temporary_project_directory: Path,
    markdown_text: str,
    document_path: str = "docs/sample.md",
    document_type: DocumentTypeConfiguration | None = None,
) -> DocumentInspectionContext:
    parsed_document = build_parsed_document(
        temporary_project_directory,
        markdown_text,
        document_path,
    )
    return DocumentInspectionContext(
        parsed_document=parsed_document,
        document_type=document_type,
        max_document_lines=DEFAULT_MAX_DOCUMENT_LINES,
        max_section_lines=DEFAULT_MAX_SECTION_LINES,
    )
