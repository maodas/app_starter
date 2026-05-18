# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Start the MCP server
uv run main.py

# Run all tests
uv run pytest

# Run a single test file
uv run pytest tests/test_document.py

# Run a single test by name
uv run pytest tests/test_document.py::TestBinaryDocumentToMarkdown::test_binary_document_to_markdown_with_docx
```

## Architecture

This is an MCP (Model Context Protocol) server built with **FastMCP**. The server exposes Python functions as tools that AI assistants can call.

- `main.py` — Creates the FastMCP server instance (`mcp = FastMCP("docs")`) and registers tools via `mcp.tool()(fn)`. Run with `mcp.run()`.
- `tools/` — Each module groups related tool functions. Functions are defined here and imported into `main.py` for registration.
- `tests/fixtures/` — Binary test files (`.docx`, `.pdf`) used by document tool tests.

**Current tools:**
- `tools/math.py` — `add(a, b)` — registered in `main.py`
- `tools/document.py` — `binary_document_to_markdown(binary_data, file_type)` — defined but **not yet registered** in `main.py`

## Defining MCP Tools

Tools are plain Python functions registered with the server. The docstring and `Field` descriptions are what the AI assistant reads, so they must be precise.

### Registration

```python
# In main.py
from tools.my_module import my_function
mcp.tool()(my_function)
```

### Function signature

Use `Field` from pydantic for every parameter:

```python
from pydantic import Field

def my_tool(
    param1: str = Field(description="Detailed description of this parameter"),
    param2: int = Field(description="Explain what this parameter does"),
) -> ReturnType:
    """One-line summary.

    Detailed explanation of what the tool does and how it works internally.

    When to use this tool (and when NOT to use it).

    Examples:
        >>> my_tool("hello", 42)
        "expected output"
    """
    # implementation
```

### Type annotations

Every parameter and return value must have an explicit type annotation. Never use bare `Any` when a more specific type is available.

### Docstring conventions

- **Line 1**: single-sentence summary (this is the tool's display name in the assistant)
- **Body**: explain the mechanism, not just the outcome
- **When to use / not use**: helps the assistant pick the right tool
- **Examples**: show concrete input → output pairs
