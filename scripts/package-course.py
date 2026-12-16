"""Build a deterministic course-only ZIP from the Git checkout, without the online connector."""

import hashlib
import json
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PREFIX = "openclass-course-plugin/"
TARGET = Path(sys.argv[1] if len(sys.argv) > 1 else "dist")
TARGET.mkdir(parents=True, exist_ok=True)
archive = TARGET / "openclass-course-plugin.zip"


def catalog(file):
    data = json.loads((ROOT / file).read_text(encoding="utf-8"))
    data["plugins"] = [item for item in data["plugins"] if item["name"] == "openclass"]
    if len(data["plugins"]) != 1:
        raise SystemExit("Missing or ambiguous course plugin")
    data["name"] = "openclass-course-local"
    if "interface" in data:
        data["interface"]["displayName"] = "OpenClass Course"
    return (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode()


names = subprocess.check_output(
    ["git", "ls-files", "-z", "--", "plugins/openclass/"], cwd=ROOT
).decode().split("\0")
files = {}
for file in names + ["LICENSE"]:
    if not file:
        continue
    path = ROOT / file
    if path.is_symlink() or (path.suffix not in {".json", ".md", ".png", ".py", ".js", ".cjs", ".yaml"}
                             and path.name != "LICENSE"):
        raise SystemExit(f"Unexpected plugin file {file}")
    files[file] = path.read_bytes()
for key in [".agents/plugins/marketplace.json", ".claude-plugin/marketplace.json"]:
    files[key] = catalog(key)
doc = (ROOT / "README.md").read_text(encoding="utf-8")
files["README.md"] = ("# OpenClass Course\n\n" + doc[doc.index("### 从 ZIP 安装"):]).encode()
for script in ("structure", "planning", "course", "citations", "teaching", "review", "curriculum", "problems", "outline", "lesson_tags"):
    assert f"plugins/openclass/skills/openclass-course/scripts/{script}.py" in files
assert "plugins/openclass/skills/openclass-course/references/review.md" in files
assert "plugins/openclass/skills/openclass-course/references/design.md" in files
with zipfile.ZipFile(archive, "w") as output:
    for name, body in sorted(files.items()):
        info = zipfile.ZipInfo(PREFIX + name, date_time=(2026, 1, 1, 0, 0, 0))
        info.create_system = 3
        info.external_attr = (0o100755 if name.endswith("/course.py") else 0o100644) << 16
        output.writestr(info, body, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
checksum = hashlib.sha256(archive.read_bytes()).hexdigest()
(TARGET / "SHA256SUMS.txt").write_text(f"{checksum}  {archive.name}\n", encoding="ascii")
print(archive, len(files), checksum)
