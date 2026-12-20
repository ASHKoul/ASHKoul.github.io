"""Fail closed without printing any matched content."""
from pathlib import Path
from html import unescape
import re
import sys

SECRET = re.compile(r"-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----|github_pat_[A-Za-z0-9_]{40,}|gh[pousr]_[A-Za-z0-9]{36,}|AKIA[A-Z0-9]{16}|sk-(?:proj-)?[A-Za-z0-9_-]{32,}")
CONTACT = re.compile(r"[\w.+-]+@[\w.-]+\.[a-z]{2,}", re.I)
PRIVATE = re.compile(r"(?:[a-z]:[\\/]users[\\/]|/(?:home|Users)/[^/]+/|tel:|\+\d{1,3}[ -]\d{2,4}[ -]\d{2,4}[ -]\d{2,5})", re.I)


def check(text, profile=False):
    value = unescape(text)
    if SECRET.search(value):
        raise ValueError("Secret-like text blocked")
    if profile:
        if PRIVATE.search(value) or any(address.lower()!="ashwani.koul@liu.se" for address in CONTACT.findall(value)):
            raise ValueError("Unapproved contact details blocked")


def scan(root):
    for path in root.rglob("*"):
        if path.is_symlink() or path.name.lower() in {".env",".npmrc","credentials.json","resume.json","example_pdf.pdf","albert_einstein_cv.pdf"} or path.suffix.lower() in {".pem",".key",".pfx",".py",".cjs"}:
            raise ValueError("Unexpected deployment file")
        if path.is_file() and path.suffix.lower() in {".html",".json",".js",".xml",".txt",".md",".yml"}:
            content=path.read_text(encoding="utf8", errors="replace")
            profile=path.relative_to(root).as_posix() in {"index.html","cv/index.html","publications/index.html","service/index.html","teaching/index.html"}
            check(content, profile)


if __name__=="__main__":
    scan(Path(sys.argv[1]))
