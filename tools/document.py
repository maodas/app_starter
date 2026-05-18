from markitdown import MarkItDown, StreamInfo
from io import BytesIO
from pathlib import Path
from pydantic import Field


def binary_document_to_markdown(binary_data: bytes, file_type: str) -> str:
    """Converts binary document data to markdown-formatted text."""
    md = MarkItDown()
    file_obj = BytesIO(binary_data)
    stream_info = StreamInfo(extension=file_type)
    result = md.convert(file_obj, stream_info=stream_info)
    return result.text_content


def document_path_to_markdown(
    path: str = Field(description="Absolute or relative path to a .pdf or .docx file"),
) -> str:
    """Convert a PDF or DOCX file at a given path to markdown-formatted text.

    Reads the file at the provided path as bytes, detects the format from
    the file extension, and returns the document's content as markdown.

    When to use:
    - When you have a file path to a PDF or DOCX document and need its text content
    - Prefer this over binary_document_to_markdown when working with local files

    When NOT to use:
    - When you already have the file's binary content in memory (use binary_document_to_markdown instead)
    - For file formats other than .pdf and .docx

    Examples:
        >>> document_path_to_markdown("/tmp/report.pdf")
        "# Report Title\\n\\nSection content..."
        >>> document_path_to_markdown("/tmp/notes.docx")
        "# Notes\\n\\n- Item one\\n- Item two"
    """
    file_path = Path(path)
    file_type = file_path.suffix.lstrip(".")
    binary_data = file_path.read_bytes()
    return binary_document_to_markdown(binary_data, file_type)
