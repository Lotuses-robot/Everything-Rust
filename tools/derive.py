import hashlib
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_NAME = "everything-rust"
SOURCE_DIR = ROOT / "skills" / SKILL_NAME
SOURCE_TEXT = SOURCE_DIR / "SKILL.md"
DIST = ROOT / "dist"
MANIFEST = DIST / "manifest.json"

SKILL_TARGETS = ("agents-skills", "claude-skills")
SPEC_FIELDS = ("name", "description", "license", "compatibility", "metadata", "allowed-tools")
HASH_EXCLUDED_NAMES = ("metadata.json",)
HASH_EXCLUDED_DIRS = (".git", "__pycache__", "__pypackages__")
NAME_PATTERN = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
FIELD_PATTERN = re.compile(r"([A-Za-z][A-Za-z0-9-]*):(?: (.*))?\Z")


class DerivationError(Exception):
    pass


def _fail(message):
    raise DerivationError(message)


def _frontmatter_entries(text):
    lines = text.split("\n")
    if lines[0] != "---":
        _fail(f"{SOURCE_TEXT} must open with a --- frontmatter fence")
    if "---" not in lines[1:]:
        _fail(f"{SOURCE_TEXT} frontmatter fence is never closed")
    entries = {}
    for line in lines[1 : lines.index("---", 1)]:
        match = FIELD_PATTERN.fullmatch(line)
        if match is None:
            _fail(f"{SOURCE_TEXT} frontmatter line is not a scalar field: {line!r}")
        key, value = match.group(1), match.group(2)
        if key in entries:
            _fail(f"{SOURCE_TEXT} frontmatter repeats the key {key!r}")
        entries[key] = value or ""
    return entries


def load_frontmatter():
    entries = _frontmatter_entries(SOURCE_TEXT.read_bytes().decode("utf-8"))
    for key in entries:
        if key not in SPEC_FIELDS:
            _fail(
                f"{SOURCE_TEXT} frontmatter has an unexpected key {key!r}. "
                f"Agent Skills accepts only {', '.join(SPEC_FIELDS)}."
            )
    for key in ("name", "description"):
        if not entries.get(key):
            _fail(f"{SOURCE_TEXT} frontmatter is missing the required field {key!r}")
    name = entries["name"]
    if len(name) > 64 or NAME_PATTERN.fullmatch(name) is None:
        _fail(f"{SOURCE_TEXT} name {name!r} must be 1-64 characters of a-z, 0-9 and single hyphens")
    if name != SOURCE_DIR.name:
        _fail(f"{SOURCE_TEXT} name {name!r} must equal its parent directory {SOURCE_DIR.name!r}")
    if len(entries["description"]) > 1024:
        _fail(f"{SOURCE_TEXT} description exceeds 1024 characters")
    if len(entries.get("compatibility", "")) > 500:
        _fail(f"{SOURCE_TEXT} compatibility exceeds 500 characters")
    return entries


def source_files(directory):
    files = []
    for path in sorted(directory.rglob("*"), key=lambda item: item.name.encode("utf-8")):
        if path.is_symlink():
            _fail(f"{path} is a symbolic link. The skill source must contain only regular files and directories.")
        if path.is_dir():
            continue
        if any(part in HASH_EXCLUDED_DIRS for part in path.relative_to(directory).parts[:-1]):
            continue
        if path.name in HASH_EXCLUDED_NAMES:
            continue
        files.append(path)
    return files


def content_hash(directory):
    files = {}
    for path in source_files(directory):
        data = path.read_bytes()
        if b"\x00" not in data:
            data = data.replace(b"\r\n", b"\n")
        files[path.relative_to(directory).as_posix()] = data
    digest = hashlib.sha256()
    for relative in sorted(files, key=lambda value: value.encode("utf-8")):
        data = files[relative]
        digest.update(relative.encode("utf-8"))
        digest.update(b"\x00")
        digest.update(str(len(data)).encode("ascii"))
        digest.update(b"\x00")
        digest.update(data)
    return digest.hexdigest()


def skill_pointer(frontmatter, skill_root):
    return (
        f"# {SKILL_NAME}\n"
        "\n"
        f"{frontmatter['description']}\n"
        "\n"
        f"The skill lives in a directory. Read `{skill_root}/SKILL.md` and follow its "
        "pipeline before producing anything. Its `references/` files are read only when the "
        "pipeline points at them.\n"
    )


def rules_artifacts(frontmatter):
    return {
        "rules/cursor/everything-rust.mdc": (
            "---\n"
            f"description: {frontmatter['description']}\n"
            "alwaysApply: false\n"
            "---\n"
            "\n" + skill_pointer(frontmatter, f".claude/skills/{SKILL_NAME}")
        ),
        "rules/copilot/everything-rust.instructions.md": (
            "---\n"
            'applyTo: "**"\n'
            "---\n"
            "\n" + skill_pointer(frontmatter, f"../../.claude/skills/{SKILL_NAME}")
        ),
        "rules/cline/everything-rust.md": skill_pointer(frontmatter, f".claude/skills/{SKILL_NAME}"),
        "rules/agents/AGENTS.fragment.md": skill_pointer(frontmatter, f".claude/skills/{SKILL_NAME}"),
    }


def dist_readme():
    return (
        "# dist/\n"
        "\n"
        "本目录全部由 `python3 tools/derive.py` 生成，不要手改。设计意图见 "
        "[../docs/architecture.md](../docs/architecture.md)，安装路径见 "
        "[../README.md](../README.md)。\n"
        "\n"
        "## skills 通道\n"
        "\n"
        "`agents-skills/everything-rust/` 与 `claude-skills/everything-rust/` 是真源目录的逐字节副本，"
        "正文未经任何转换。装到项目的 `.agents/skills/` 或 `.claude/skills/`，两个目录合起来覆盖已核实的七家。\n"
        "\n"
        "## rules 通道\n"
        "\n"
        "`rules/` 下每份文件是一个薄指针，摘要由生成器从真源 frontmatter 的 description 抽取。"
        "各文件的安装位置与它指向的 skill 目录路径一一对应，见 [../README.md 的 rules 表](../README.md)。\n"
        "\n"
        "## 未核实项\n"
        "\n"
        "Cursor 与 Windsurf 的支持状态、各自的证据缺口与兜底做法，见 "
        "[../README.md 的未核实项](../README.md#未核实项)。本目录不宣称它们可用。\n"
        "\n"
        "## 校验\n"
        "\n"
        "`manifest.json` 记录每份生成物的来源与内容哈希。`python3 tools/verify.py` 重算并比对，"
        "任何一字节漂移都让它退出非 0。\n"
    )


def build_outputs(frontmatter):
    outputs = rules_artifacts(frontmatter)
    outputs["README.md"] = dist_readme()
    return outputs


def stage_skill_directories(staging):
    for target in SKILL_TARGETS:
        destination = staging / target / SKILL_NAME
        for path in source_files(SOURCE_DIR):
            copy = destination / path.relative_to(SOURCE_DIR)
            copy.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, copy)


def skill_copy_manifest(staging, source_hash):
    return {
        "source": SOURCE_DIR.relative_to(ROOT).as_posix(),
        "sourceHash": source_hash,
        "targets": {
            f"{target}/{SKILL_NAME}": content_hash(staging / target / SKILL_NAME) for target in SKILL_TARGETS
        },
    }


def file_manifest(outputs):
    return {
        relative: {
            "source": SOURCE_TEXT.relative_to(ROOT).as_posix(),
            "sha256": hashlib.sha256(data).hexdigest(),
        }
        for relative, data in sorted(outputs.items())
    }


def render(frontmatter, staging, source_hash):
    outputs = {relative: text.encode("utf-8") for relative, text in build_outputs(frontmatter).items()}
    manifest = {
        "algorithm": "sha256 over path-sorted files, vercel-labs/skills lock file content hash",
        "skill": skill_copy_manifest(staging, source_hash),
        "files": file_manifest(outputs),
    }
    outputs["manifest.json"] = (json.dumps(manifest, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
    return outputs


def stage_generated_files(staging, outputs):
    for relative, data in sorted(outputs.items()):
        destination = staging / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(data)


def swap_in(staging):
    if not DIST.exists():
        staging.rename(DIST)
        return
    retired = DIST.with_name(DIST.name + ".retired")
    if retired.exists():
        shutil.rmtree(retired)
    DIST.rename(retired)
    try:
        staging.rename(DIST)
    except OSError:
        retired.rename(DIST)
        raise
    shutil.rmtree(retired)


def main():
    frontmatter = load_frontmatter()
    source_hash = content_hash(SOURCE_DIR)
    DIST.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".dist-staging-", dir=DIST.parent) as scratch:
        staging = Path(scratch) / DIST.name
        staging.mkdir()
        stage_skill_directories(staging)
        outputs = render(frontmatter, staging, source_hash)
        stage_generated_files(staging, outputs)
        swap_in(staging)
    print(f"derived {len(outputs)} generated files and {len(SKILL_TARGETS)} skill copies into {DIST}")
    print(f"source hash {source_hash}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except DerivationError as error:
        print(f"derive: {error}", file=sys.stderr)
        sys.exit(1)