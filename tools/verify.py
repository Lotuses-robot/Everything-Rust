import hashlib
import json
import sys
import tempfile
from pathlib import Path

from derive import DIST, MANIFEST, ROOT, SKILL_NAME, SKILL_TARGETS, SOURCE_DIR, DerivationError, content_hash

VECTOR_EMPTY = "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
VECTOR_SINGLE = "93c36952d8843b33e68ae970ebabcc03e1687c9bb0dd1ecaf357060318952f55"
VECTOR_PAIR = "b22c4d22aa319d2924312fa18fcbfedc88fa89c74dbd8f298c683e1caf7b7f24"
VECTORS = (
    ({}, VECTOR_EMPTY),
    ({"SKILL.md": b"# hi\n"}, VECTOR_SINGLE),
    ({"SKILL.md": b"a\n", "docs/b.md": b"b\n"}, VECTOR_PAIR),
)


def dist_path(relative):
    path = DIST / relative
    if not path.resolve().is_relative_to(DIST):
        raise DerivationError(f"manifest path {relative!r} resolves outside dist/")
    return path


def check_vectors():
    with tempfile.TemporaryDirectory() as scratch:
        root = Path(scratch)
        for index, (files, expected) in enumerate(VECTORS):
            case = root / str(index)
            case.mkdir()
            for relative, data in files.items():
                path = case / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
            actual = content_hash(case)
            if actual != expected:
                raise DerivationError(f"hash vector {index} expected {expected}, got {actual}")
            print(f"vector {index}: {actual} ok")


def check_skill_copies(manifest):
    source_hash = content_hash(SOURCE_DIR)
    if manifest["skill"]["source"] != SOURCE_DIR.relative_to(ROOT).as_posix():
        raise DerivationError("manifest skill source does not name the source directory")
    if manifest["skill"]["sourceHash"] != source_hash:
        raise DerivationError(
            f"source directory drifted from manifest: manifest {manifest['skill']['sourceHash']}, disk {source_hash}"
        )
    expected_targets = {f"{target}/{SKILL_NAME}" for target in SKILL_TARGETS}
    recorded = manifest["skill"]["targets"]
    if set(recorded) != expected_targets:
        raise DerivationError(f"manifest skill targets {sorted(recorded)} do not match {sorted(expected_targets)}")
    for relative, expected in sorted(recorded.items()):
        actual = content_hash(dist_path(relative))
        if actual != expected:
            raise DerivationError(f"{relative} drifted: manifest {expected}, disk {actual}")
        print(f"skill copy {relative}: {actual} ok")


def check_generated_files(manifest):
    for relative, entry in sorted(manifest["files"].items()):
        path = dist_path(relative)
        if not path.is_file():
            raise DerivationError(f"{relative} is missing from dist/")
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        if actual != entry["sha256"]:
            raise DerivationError(f"{relative} drifted: manifest {entry['sha256']}, disk {actual}")
        print(f"generated {relative}: {actual} ok")


def check_inventory(manifest):
    expected = set(manifest["files"]) | {"manifest.json"}
    for relative in manifest["skill"]["targets"]:
        directory = dist_path(relative)
        expected.update(
            f"{relative}/{path.relative_to(directory).as_posix()}"
            for path in directory.rglob("*")
            if path.is_file()
        )
    actual = {path.relative_to(DIST).as_posix() for path in DIST.rglob("*") if path.is_file()}
    if actual != expected:
        raise DerivationError(
            f"dist/ inventory drifted: untracked {sorted(actual - expected)}, missing {sorted(expected - actual)}"
        )
    print(f"inventory: {len(actual)} files ok")


def main():
    check_vectors()
    manifest = json.loads(MANIFEST.read_bytes().decode("utf-8"))
    check_skill_copies(manifest)
    check_generated_files(manifest)
    check_inventory(manifest)
    print("verify: no drift")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except DerivationError as error:
        print(f"verify: {error}", file=sys.stderr)
        sys.exit(1)