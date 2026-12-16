"""Verify both public catalogs and validate the separate Codex course connector."""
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
for name in ("scripts/review.py", "references/review.md", "references/design.md", "scripts/curriculum.py"):
    assert (skill / name).is_file()
print("Both catalogs point to the same OpenClass Course release.")

agents = [p for p in codex["plugins"] if p["name"] == "openclass-connect"]
assert len(agents) == 1
assert agents[0]["source"] == {"source": "local", "path": "./plugins/openclass-connect"}
assert agents[0]["policy"] == {"installation": "AVAILABLE", "authentication": "ON_INSTALL"}
agent = root / agents[0]["source"]["path"]
manifest = read(agent / "plugin.json")
overlay = read(agent / ".codex-plugin/plugin.json")
assert manifest["name"] == "openclass-connect"
assert manifest["license"] == "MIT"
assert (agent / "LICENSE").read_bytes() == (root / "LICENSE").read_bytes()
assert all(overlay[k] == manifest[k] for k in ("name", "version", "license", "repository", "author"))
assert "email" not in manifest["author"]
ui = manifest["extensions"]["com.openai"]["interface"]
assert ui == overlay["interface"] and ui["displayName"] == "Agent的自动管理"
assert len(ui["shortDescription"]) <= 30
for icon in ["logo", "logoDark", "composerIcon", "composerIconDark"]:
    assert (agent / ui[icon]).read_bytes() == (plugin / ui[icon]).read_bytes()
assert overlay["mcpServers"] == "./.mcp.json" and overlay["skills"] == "./skills/"
assert "name: openclass-connect" in (agent / "skills/openclass-connect/SKILL.md").read_text(encoding="utf-8")
remote = read(agent / "mcp.json")
assert remote["$schema"] == "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json"
endpoint = "https://open-classes.com/api/agent/mcp"
# Server-side OAuth discovery is used by the portable loader. No bundled credentials or arbitrary URLs.
assert remote["mcpServers"] == {"openclass-courses": {"type": "streamable-http", "url": endpoint}}
assert read(agent / ".mcp.json") == {"mcpServers": {"openclass-courses": {
    "type": "http", "url": endpoint, "scopes": ["courses.read", "courses.propose", "courses.review", "courses.merge"]}}}
for path in agent.rglob("*"):
    assert not path.is_symlink()
    if path.is_file():
        assert path.suffix.lower() in {".json", ".md", ".png"} or path.name == "LICENSE"
        assert path.name != ".env"
assert (agent / "README.md").is_file() and (agent / "PRIVACY.md").is_file()
print("Codex connector manifests and permissions verified.")

# Keep the course workflow discoverable without giving an agent a sign-in action.
instructions = (agent / "skills/openclass-connect/SKILL.md").read_text(encoding="utf-8")
for name in ("list_courses", "get_course", "read_lesson", "list_discussions", "preview_correction",
             "save_correction", "preview_component", "save_component", "compare_pr", "submit_pr", "revise_pr","review_pr","approve_pr","reject_pr","merge_pr"):
    assert f"`{name}`" in instructions, name
assert "repository_id" in instructions and "expected_pr_revision" in instructions
assert "禁止替用户运行登录命令" in instructions
assert all(field in instructions for field in ("can_review","can_merge","accepted_lesson_ids","approval_id","expected_target_revision"))
assert "next_offset" in instructions and "仅包含" in instructions and "排除" in instructions
assert "课程数量不限" in (agent/"README.md").read_text(encoding="utf-8")
assert all(key in instructions for key in ("all_owned", "access_expires", "长期全权", "撤销", "以后新增"))
assert "长期全权" in (agent / "PRIVACY.md").read_text(encoding="utf-8")

assert all(term in instructions for term in ("can_edit", "can_propose", "include_future", "7 天", "30 天"))
assert "一键开启全部权限" in (agent / "README.md").read_text(encoding="utf-8")

assert all(x in instructions for x in ('open_lesson_draft','get_course_task','list_course_tasks','control_course_task','companions','operation_id','needs_check'))
