#!/usr/bin/env python3
"""校验仓库完整性：SKILL.md frontmatter（拒绝重复键）、openai.yaml 调用策略同步、plugin.json 列表与版本同步、破折号检查与文档相对链接。

依赖：Python 3 与 PyYAML（pip install pyyaml）。
Windows 下若无 python3 命令，请使用 `python scripts/check-repo.py`。
"""

import json
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print(
        "Missing dependency: PyYAML. Install it with `pip install pyyaml`.\n"
        "On Windows, use `python scripts/check-repo.py` if `python3` is unavailable.",
        file=sys.stderr,
    )
    sys.exit(2)


class StrictLoader(yaml.SafeLoader):
    """对齐 check-frontmatter.mjs 的 uniqueKeys 语义，拒绝 YAML 映射中的重复键。"""


def _construct_strict_mapping(loader, node, deep=False):
    loader.flatten_mapping(node)
    mapping = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if key in mapping:
            raise yaml.constructor.ConstructorError(
                "while constructing a mapping",
                node.start_mark,
                f"found duplicate key {key!r}",
                key_node.start_mark,
            )
        mapping[key] = loader.construct_object(value_node, deep=deep)
    return mapping


StrictLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG,
    _construct_strict_mapping,
)


def parse_yaml_strict(text):
    return yaml.load(text, Loader=StrictLoader)


ROOT = Path(__file__).resolve().parent.parent
failures = []

# 1. Version sync check
pkg_ver = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))["version"]
plugin_data = json.loads(
    (ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8")
)
market_data = json.loads(
    (ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8")
)

if plugin_data.get("version") != pkg_ver:
    failures.append(
        f"plugin.json version {plugin_data.get('version')} != package.json {pkg_ver}"
    )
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
        data = parse_yaml_strict(m.group(1))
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
        failures.append(
            f"{rel}: frontmatter name `{data.get('name')}` != folder `{skill_dir.name}`"
        )

    if bucket in ("engineering", "productivity"):
        promoted_expected.append(f"./skills/{bucket}/{skill_dir.name}")
        openai_path = skill_dir / "agents/openai.yaml"
        if not openai_path.exists():
            failures.append(f"{rel}: missing agents/openai.yaml")
        else:
            try:
                oy = parse_yaml_strict(openai_path.read_text(encoding="utf-8")) or {}
            except Exception as exc:
                failures.append(f"{rel}: agents/openai.yaml parse error: {exc}")
                continue
            user_inv = bool(data.get("disable-model-invocation"))
            allow_imp = oy.get("policy", {}).get("allow_implicit_invocation", True)
            if user_inv and allow_imp is not False:
                failures.append(
                    f"{rel}: user-invoked skill missing allow_implicit_invocation: false in openai.yaml"
                )
            if (not user_inv) and ("policy" in oy):
                failures.append(
                    f"{rel}: model-invoked skill should not carry policy block in openai.yaml"
                )

        doc_page = ROOT / "docs" / bucket / f"{skill_dir.name}.md"
        if not doc_page.exists():
            failures.append(
                f"docs/{bucket}/{skill_dir.name}.md: missing docs page for promoted skill"
            )

# 3. Check plugin.json skills match promoted buckets exactly
actual_promoted = sorted(plugin_data.get("skills", []))
if actual_promoted != sorted(promoted_expected):
    missing = set(promoted_expected) - set(actual_promoted)
    extra = set(actual_promoted) - set(promoted_expected)
    failures.append(
        f"plugin.json skills mismatch: missing={sorted(missing)}, extra={sorted(extra)}"
    )

# 4. Check forbidden dashes (U+2014, U+2015, U+2E3A) in markdown (excluding historical CHANGELOG.md and .changeset)
dash_re = re.compile(r"[\u2014\u2015\u2e3a]")
for md in sorted(ROOT.rglob("*.md")):
    rel = md.relative_to(ROOT).as_posix()
    if rel == "CHANGELOG.md" or rel.startswith(".changeset/"):
        continue
    content = md.read_text(encoding="utf-8")
    hit = dash_re.search(content)
    if hit:
        failures.append(
            f"{rel}: contains forbidden dash character U+{ord(hit.group(0)):04X}"
        )

# 5. Check relative markdown links across root docs, .agents/, docs/, and skills/
link_re = re.compile(r"\[[^\]]+\]\(([^)#]+)(?:#[^)]+)?\)")
link_targets = [
    ROOT / "README.md",
    ROOT / "AGENTS.md",
    ROOT / "GLOSSARY.md",
    ROOT / "SCOPE.md",
    ROOT / "CONTRIBUTING.md",
    *sorted((ROOT / ".agents").rglob("*.md")),
    *sorted((ROOT / "docs").rglob("*.md")),
    *sorted((ROOT / "skills").rglob("*.md")),
]
seen = set()
for md in link_targets:
    if not md.exists() or md in seen:
        continue
    seen.add(md)
    rel = md.relative_to(ROOT).as_posix()
    if rel.startswith("skills/deprecated/"):
        continue
    # 先剥离围栏代码块与行内代码，避免示例模板触发误报
    raw = md.read_text(encoding="utf-8")
    stripped = re.sub(r"```[\s\S]*?```", "", raw)
    stripped = re.sub(r"`[^`\n]+`", "", stripped)
    for target in link_re.findall(stripped):
        target = target.strip()
        if not target or target.startswith(("http://", "https://", "mailto:", "<")):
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

print(
    f"All checks passed! ({len(promoted_expected)} promoted skills verified, version {pkg_ver} in sync.)"
)
