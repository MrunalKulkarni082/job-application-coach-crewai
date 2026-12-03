"""Read a CV (PDF, DOCX or text) and number its lines, so agents can cite exact lines as evidence."""
import re
import zipfile
from pathlib import Path


def read_cv(path: str) -> str:
    p = Path(path)
    suf = p.suffix.lower()
    if suf == ".pdf":
        from pypdf import PdfReader
        return "\n".join((pg.extract_text() or "") for pg in PdfReader(str(p)).pages[:6])
    if suf == ".docx":
        xml = zipfile.ZipFile(p).read("word/document.xml").decode("utf8", "ignore")
        xml = re.sub(r"</w:p>", "\n", xml)
        return re.sub(r"<[^>]+>", "", xml)
    return p.read_text(errors="ignore")


def number_lines(text: str, max_lines: int = 120) -> dict:
    """{"L1": "first non-empty line", ...}. Very long lines are kept whole; bullets are cleaned."""
    lines = [re.sub(r"^[\s•\-–*●▪]+", "", l).strip() for l in text.splitlines()]
    lines = [l for l in lines if len(l) > 2][:max_lines]
    return {f"L{i + 1}": l for i, l in enumerate(lines)}


def as_prompt(lines: dict) -> str:
    return "\n".join(f"{k}: {v}" for k, v in lines.items())
