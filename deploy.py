import os
from pathlib import Path
import shutil

base = os.environ["CI_PAGES_URL"].rstrip("/")
redirect = os.environ.get("REDIRECT_URL", "https://tech10.services-plumbing.kz/go/")
shutil.copytree("site", "public", dirs_exist_ok=True)
for path in Path("public").rglob("*"):
    if path.is_file() and path.suffix in {".html", ".css", ".js", ".xml", ".txt", ".svg"}:
        data = path.read_bytes()
        path.write_bytes(data.replace(b"https://pages-url.invalid", base.encode()).replace(b"https://redirect-url.invalid/", redirect.encode()))
