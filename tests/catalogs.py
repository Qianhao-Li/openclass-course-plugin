"""Verify that the two public catalogs and all client manifests describe one plugin."""
from pathlib import Path
import json

root = Path(__file__).resolve().parents[1]
def read(path):
    return json.loads((root / path).read_text(encoding="utf-8"))

codex = read(".agents/plugins/marketplace.json")
claude = read(".claude-plugin/marketplace.json")
assert codex["name"] == claude["name"] == "openclass-plugins"
first, second = codex["plugins"][0], claude["plugins"][0]
assert first["source"]["path"] == second["source"] == "./plugins/openclass"
plugin = root / second["source"]
base = read(plugin / "plugin.json")
assert first["name"] == second["name"] == base["name"] == "openclass"
assert second["version"] == base["version"]
for path in [".claude-plugin/plugin.json", ".codex-plugin/plugin.json"]:
    overlay = read(plugin / path)
    assert all(overlay[k] == base[k] for k in ("name", "version", "repository", "license"))
ui = base["extensions"]["com.openai"]["interface"]
assert ui == read(plugin / ".codex-plugin/plugin.json")["interface"]
for icon in ["logo", "logoDark", "composerIcon", "composerIconDark"]:
    assert (plugin / ui[icon]).is_file()
skill = plugin / "skills/openclass-course"
assert "name: openclass-course" in (skill / "SKILL.md").read_text()
assert (skill / "scripts/course.py").is_file()
print("Both catalogs point to the same plugin and version.")
