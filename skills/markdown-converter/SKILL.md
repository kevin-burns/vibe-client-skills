---
name: markdown-converter
description: >-
  Convert a file or URL you already have to Markdown with markitdown, once: PDF, Word, PowerPoint, Excel, HTML, CSV, JSON, XML, images (EXIF and OCR), audio (transcription), ZIP, EPub, Outlook .msg and YouTube URLs. To fetch a source and keep it as a pinned, re-readable snapshot, use source-snapshot.
---
# Markdown Converter

Convert files to Markdown with markitdown, one command per file — or, inside Vibe,
with its native file reading for the formats it already covers.

## Choosing the invocation (read this first)

**Inside the Vibe sandbox, package installs are forbidden**, so markitdown is usually
not an option there. Use Vibe's built-in file reading for what it covers — it extracts
PDF, Word, PowerPoint and Excel content as text directly — and say so when a format
needs markitdown rather than silently failing.

**Wherever `pip install` is allowed** (your machine, CI), markitdown ships format
support as **optional extras**. A bare `markitdown` install only handles HTML, plain
text, CSV, JSON, and XML. PDF, Office files, audio, YouTube, and Outlook each need an
extra, so install the extras you use — otherwise the run fails with a
missing-dependency error.

```bash
# All formats, simplest — use this unless you have a reason not to:
pip install 'markitdown[all]'
markitdown input.pdf

# Lighter: install only the extra you need (faster install, smaller footprint):
pip install 'markitdown[pdf]'
markitdown input.pdf -o output.md
```

Available extras: `pptx`, `docx`, `xlsx`, `xls`, `pdf`, `outlook`,
`audio-transcription`, `youtube-transcription`, `az-doc-intel`,
`az-content-understanding`, and `all`.

## Basic Usage

```bash
# To stdout
markitdown input.pdf

# To a file
markitdown input.pdf -o output.md
markitdown input.docx > output.md

# From stdin — give a type hint since there's no filename to sniff
cat input.pdf | markitdown -x .pdf > output.md
```

## Supported Formats

- **Documents**: PDF, Word (.docx), PowerPoint (.pptx), Excel (.xlsx, .xls)
- **Web/Data**: HTML, CSV, JSON, XML
- **Media**: Images (EXIF + OCR), Audio (EXIF + transcription)
- **Mail**: Outlook (.msg)
- **Other**: ZIP (iterates contents), YouTube URLs, EPub

## Options

```bash
-o, --output OUTPUT     # Output file (default: stdout)
-x, --extension EXT     # Hint file extension (for stdin), e.g. .pdf
-m, --mime-type MIME    # Hint MIME type
-c, --charset CHARSET   # Hint charset, e.g. UTF-8
--keep-data-uris        # Keep base64 images in output (truncated by default)
-p, --use-plugins       # Enable 3rd-party plugins
--list-plugins          # List installed plugins
-d, --use-docintel      # Use Azure Document Intelligence (requires -e)
-e, --endpoint URL      # Document Intelligence endpoint
--use-cu                # Use Azure Content Understanding (requires --cu-endpoint)
--cu-endpoint URL       # Content Understanding endpoint
--cu-analyzer ID        # Content Understanding analyzer (auto-selected if omitted)
--cu-file-types LIST    # Comma-separated types to route to Content Understanding
-v, --version           # Print version
```

`-d` and `--use-cu` are mutually exclusive — pick one cloud path, or neither for
fully offline conversion.

## Examples

```bash
# Word document
markitdown report.docx -o report.md

# Excel spreadsheet
markitdown data.xlsx > data.md

# PowerPoint presentation
markitdown slides.pptx -o slides.md

# Keep embedded images (e.g. for downstream OCR) instead of truncating them
markitdown brochure.pdf --keep-data-uris -o brochure.md

# Scanned/complex PDF via Azure Document Intelligence
markitdown scan.pdf -d -e "https://your-resource.cognitiveservices.azure.com/"
```

## Notes

- Output preserves document structure: headings, tables, lists, links.
- First run resolves and caches dependencies; later runs are faster. `[all]`
  caches more than a single extra.
- Requires Python 3.10+.
- For scanned or layout-heavy PDFs where offline extraction is poor, use `-d`
  with Azure Document Intelligence.
- Discover plugins by searching GitHub for the `#markitdown-plugin` topic.

## Python API

For programmatic use — LLM-generated image descriptions, byte-stream
conversion, or Azure Content Understanding analyzers — markitdown exposes a
Python API beyond what the CLI covers. See `references/python-api.md`.

## Provenance

This skill is a thin wrapper around **[markitdown](https://github.com/microsoft/markitdown)** (© Microsoft, MIT licensed), installed once with `pip`. markitdown does the actual conversion; this skill documents the workflow and is not affiliated with Microsoft. The optional `-d` / `--use-cu` paths use Azure services, which require your own Azure resource and credentials.
