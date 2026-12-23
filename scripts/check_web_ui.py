"""Check the inline JavaScript in the packaged web interface with Node.js."""

from pathlib import Path
import re
import subprocess
import tempfile

HTML_PATH = Path(__file__).resolve().parents[1] / "liteguard" / "web_ui" / "index.html"
html = HTML_PATH.read_text(encoding="utf-8")
scripts = re.findall(r"<script(?:\s[^>]*)?>([\s\S]*?)</script\s*>", html, re.IGNORECASE)

if len(scripts) != 1:
    raise SystemExit(f"Expected exactly one inline script, found {len(scripts)}")

with tempfile.NamedTemporaryFile(mode="w", suffix=".js", encoding="utf-8") as js_file:
    js_file.write(scripts[0])
    js_file.flush()
    result = subprocess.run(["node", "--check", js_file.name], check=False)

if result.returncode:
    raise SystemExit(result.returncode)

print("Web UI JavaScript syntax is valid.")
