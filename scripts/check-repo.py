#!/usr/bin/env python3
'''校验仓库完整性：SKILL.md frontmatter、openai.yaml 调用策略同步、plugin.json 列表与版本同步、以及文档相对链接。'''
import json
import re
import sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
failures = []

# 1. Version sync check
pkg_ver = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))["version"]
plugin_data = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
market_data = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))

if plugin_data.get("version") != pkg_ver:
    failures.append(f"plugin.json version {plugin_data.get('version')} != package.json {pkg_ver}")
if market_data["plugins"][0].get("version") != pkg_ver:
    failures.append(f"marketplace.json version != package.json {pkg_ver}")

# 2. Scan all SKILL.md files
promoted_expected = []
for skill_md in sorted((ROOT / "skills").rglob("SKILL.md")):
    rel = skill_md.relative_to(ROOT).as_posix()
    bucket = skill_md.relative_to(ROOT / "skills").parts[0]
    skill_dir = skill_md.parent
    text = skill_md.read_text(encoding="utf-8")

    m = re.match(r"^---\r?\n([\s\S]*?)\r?\n---", text)
    if not m:
        failures.append(f"{rel}: missing YAML frontmatter")
        continue
    try:
        data = yaml.safe_load(m.group(1))
    except Exception as exc:
        failures.append(f"{rel}: YAML parse error: {exc}")
        continue

    if not isinstance(data, dict):
        failures.append(f"{rel}: frontmatter is not a mapping")
        continue

    for k in ("name", "description"):
        if not isinstance(data.get(k), str) or not data[k].strip():
            failures.append(f"{rel}: missing or empty `{k}`")

    if data.get("name") != skill_dir.name:
        failures.append(f"{rel}: frontmatter name `{data.get('name')}` != folder `{skill_dir.name}`")

    if bucket in ("engineering", "productivity"):
        promoted_expected.append(f"./skills/{bucket}/{skill_dir.name}")
        openai_path = skill_dir / "agents/openai.yaml"
        if not openai_path.exists():
            failures.append(f"{rel}: missing agents/openai.yaml")
        else:
            oy = yaml.safe_load(openai_path.read_text(encoding="utf-8")) or {}
            user_inv = bool(data.get("disable-model-invocation"))
            allow_imp = oy.get("policy", {}).get("allow_implicit_invocation", True)
            if user_inv and allow_imp is not False:
                failures.append(f"{rel}: user-invoked skill missing allow_implicit_invocation: false in openai.yaml")
            if (not user_inv) and ("policy" in oy):
                failures.append(f"{rel}: model-invoked skill should not carry policy block in openai.yaml")

        doc_page = ROOT / "docs" / bucket / f"{skill_dir.name}.md"
        if not doc_page.exists():
            failures.append(f"docs/{bucket}/{skill_dir.name}.md: missing docs page for promoted skill")

# 3. Check plugin.json skills match promoted buckets exactly
actual_promoted = sorted(plugin_data.get("skills", []))
if actual_promoted != sorted(promoted_expected):
    missing = set(promoted_expected) - set(actual_promoted)
    extra = set(actual_promoted) - set(promoted_expected)
    failures.append(f"plugin.json skills mismatch: missing={sorted(missing)}, extra={sorted(extra)}")

# 4. Check em-dashes in newly authored prose (excluding historical CHANGELOG.md and .changeset)
for md in sorted(ROOT.rglob("*.md")):
    rel = md.relative_to(ROOT).as_posix()
    if rel == "CHANGELOG.md" or rel.startswith(".changeset/"):
        continue
    content = md.read_text(encoding="utf-8")
    if "\u2014" in content:
        failures.append(f"{rel}: contains em-dash character")

# 5. Check relative markdown links in README.md and skills/
link_re = re.compile(r"\[[^\]]+\]\(([^)#]+)(?:#[^)]+)?\)")
for md in [ROOT / "README.md", *sorted((ROOT / "skills").rglob("*.md"))]:
    rel = md.relative_to(ROOT).as_posix()
    if rel.startswith("skills/deprecated/"):
        continue
    # Strip fenced code blocks before checking links so example templates don't false-trigger
    stripped = re.sub(r"```[\s\S]*?```", "", md.read_text(encoding="utf-8"))
    for target in link_re.findall(stripped):
        target = target.strip()
        if target.startswith(("http://", "https://", "mailto:", "<")):
            continue
        if "{{" in target or "{" in target or target == "link":
            continue
        resolved = (md.parent / target).resolve()
        if not resolved.exists():
            failures.append(f"{rel}: broken relative link -> {target}")

if failures:
    print("\n".join(failures), file=sys.stderr)
    print(f"\nFAILED with {len(failures)} error(s).", file=sys.stderr)
    sys.exit(1)

print(f"All checks passed! ({len(promoted_expected)} promoted skills verified, version {pkg_ver} in sync.)")
