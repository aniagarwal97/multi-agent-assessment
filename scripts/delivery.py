"""Verify PDF/source freshness and package only explicit submission artifacts."""

import argparse
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
import re
import stat
import sys
import zipfile


ROOT = Path(__file__).resolve().parents[1]
ARCHIVE_ROOT = "jenosize-submission"
PDF = "dist/pdf/jenosize-candidate-submission.pdf"
RECEIPT = "dist/pdf/jenosize-candidate-submission.build.json"


def digest(data):
    return sha256(data).hexdigest()


def payload_paths():
    paths = [ROOT / name for name in (
        "Makefile", "README.md", "docs/planning/PROJECT_RECORD.md", "pyproject.toml",
        ".gitignore", "Dockerfile", ".dockerignore", PDF, RECEIPT,
        "docs/submission/assets/fonts/Inter-Regular.ttf", "docs/submission/assets/fonts/Inter-SemiBold.ttf",
        "docs/submission/assets/fonts/OFL-Inter.txt",
    )]
    for folder, patterns in (
        ("src/pilot", ("*.py",)), ("tests", ("*.py",)),
        ("scripts", ("*.py",)), ("examples", ("*.json",)),
        ("docs", ("*.md", "*.json")),
    ):
        for pattern in patterns:
            paths.extend((ROOT / folder).rglob(pattern))
    unique = sorted(set(paths))
    for path in unique:
        relative = path.relative_to(ROOT)
        if not path.is_file() or path.is_symlink() or path.resolve() != ROOT / relative:
            raise ValueError(f"Missing or non-regular payload artifact: {relative}")
        if any(part in {".venv", "__pycache__", "tmp", ".git"} for part in relative.parts):
            raise ValueError(f"Unexpected generated/private artifact: {relative}")
    return unique


def verify_pdf(path):
    try:
        from pypdf import PdfReader
    except ImportError:
        sys.exit("PDF inspection dependency missing. Run make setup-pdf first.")
    receipt = json.loads(path.with_suffix(".build.json").read_text())
    if digest(path.read_bytes()) != receipt["pdf_sha256"]:
        raise ValueError("PDF differs from its build receipt. Rebuild and visually review.")
    required_sources = {"docs/submission/content.json", "docs/planning/CLIENT_UPDATE.md", "scripts/build_pdf.py",
                        "docs/submission/assets/fonts/Inter-Regular.ttf", "docs/submission/assets/fonts/Inter-SemiBold.ttf"}
    if set(receipt["sources"]) != required_sources:
        raise ValueError("Unexpected PDF build source list.")
    for name, expected in receipt["sources"].items():
        if digest((ROOT / name).read_bytes()) != expected:
            raise ValueError(f"PDF source changed: {name}. Run make pdf and review renders.")
    content = json.loads((ROOT / "docs/submission/content.json").read_text())
    reader = PdfReader(path)
    if len(reader.pages) != 8 or len(content["pages"]) != 8 or receipt["pages"] != 8:
        raise ValueError("Expected exactly eight PDF/content pages.")
    for number, (page, expected) in enumerate(zip(reader.pages, content["pages"]), 1):
        if abs(float(page.mediabox.width) - 595.2756) > 1 or abs(
            float(page.mediabox.height) - 841.8898
        ) > 1:
            raise ValueError(f"Page {number} is not A4.")
        text = re.sub(r"\s+", " ", page.extract_text())
        if expected["section"] not in text or re.sub(r"\s+", " ", expected["title"]) not in text:
            raise ValueError(f"Page {number} has unexpected section/title flow.")
    print("PDF verified: 8 A4 pages; section/title flow and build source hashes match.")
    print("Visual review and candidate personal verification are separate from automated checks.")


def verify_coverage():
    coverage = json.loads((ROOT / "docs/evidence/REQUIREMENT_COVERAGE.json").read_text())["requirements"]
    if set(coverage) != {f"R{i:02}" for i in range(1, 17)}:
        raise ValueError("Expected coverage entries R01-R16.")
    for requirement, evidence in coverage.items():
        if not evidence["pages"] or any(type(p) is not int or not 1 <= p <= 8 for p in evidence["pages"]):
            raise ValueError(f"Invalid PDF page mapping: {requirement}")
        for name in evidence["files"]:
            path = ROOT / name
            if ROOT not in path.resolve().parents or not path.is_file():
                raise ValueError(f"Missing/invalid evidence artifact: {requirement}: {name}")
    kb = json.loads((ROOT / "examples/knowledge_base.json").read_text())
    if kb.get("fictional") is not True:
        raise ValueError("Knowledge-base fixture must be labeled fictional.")
    tickets = list((ROOT / "examples/tickets").glob("*.json"))
    if not tickets:
        raise ValueError("Expected fictional ticket fixtures.")
    for path in tickets:
        if not json.loads(path.read_text())["id"].startswith("SYN-"):
            raise ValueError("Expected synthetic fixture identifiers.")
    print("Coverage verified: R01-R16 have valid artifact/page mappings; fictional "
          "KB label and synthetic ticket IDs present. Content provenance was reviewed separately.")


def check_archive(path):
    with zipfile.ZipFile(path) as archive:
        names = archive.namelist()
        if len(names) != len(set(names)) or archive.testzip() is not None:
            raise ValueError("Duplicate or corrupt ZIP member.")
        for info in archive.infolist():
            member = PurePosixPath(info.filename)
            if (member.is_absolute() or ".." in member.parts
                    or len(member.parts) < 2 or member.parts[0] != ARCHIVE_ROOT
                    or stat.S_ISLNK(info.external_attr >> 16)):
                raise ValueError("Unsafe ZIP member.")
        manifest_name = f"{ARCHIVE_ROOT}/MANIFEST.json"
        manifest = json.loads(archive.read(manifest_name))
        expected_paths = {p.relative_to(ROOT).as_posix(): p for p in payload_paths()}
        if set(manifest["files"]) != set(expected_paths):
            raise ValueError("Archive manifest differs from current workspace payload list.")
        expected_names = {f"{ARCHIVE_ROOT}/{name}" for name in expected_paths} | {manifest_name}
        if set(names) != expected_names:
            raise ValueError("Archive contains unexpected or missing files.")
        for name, workspace_path in expected_paths.items():
            data = archive.read(f"{ARCHIVE_ROOT}/{name}")
            if manifest["files"][name] != {"sha256": digest(data), "bytes": len(data)}:
                raise ValueError(f"Manifest integrity mismatch: {name}")
            if data != workspace_path.read_bytes():
                raise ValueError(f"Archive is stale relative to workspace: {name}")
    print(f"Archive verified: {len(expected_paths)} payload files + manifest; CRC, "
          "SHA-256, safe paths, and workspace identity passed.")


def package(path):
    paths = payload_paths()
    manifest = {"schema": 1, "files": {}}
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(".zip.tmp")
    try:
        with zipfile.ZipFile(temporary, "w", compression=zipfile.ZIP_DEFLATED) as archive:
            for source in paths:
                name = source.relative_to(ROOT).as_posix()
                data = source.read_bytes()
                manifest["files"][name] = {"sha256": digest(data), "bytes": len(data)}
                archive.writestr(f"{ARCHIVE_ROOT}/{name}", data)
            archive.writestr(f"{ARCHIVE_ROOT}/MANIFEST.json",
                             json.dumps(manifest, indent=2, sort_keys=True) + "\n")
        check_archive(temporary)
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)
    path.with_suffix(path.suffix + ".sha256").write_text(
        f"{digest(path.read_bytes())}  {path.name}\n", encoding="utf-8")
    print(f"Packaged {path} ({path.stat().st_size:,} bytes).")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("verify", "package", "check-archive"))
    parser.add_argument("--pdf", type=Path, default=ROOT / PDF)
    parser.add_argument("--archive", type=Path, default=ROOT / "dist/jenosize-submission.zip")
    args = parser.parse_args()
    if args.command == "verify":
        payload_paths()
        verify_pdf(args.pdf)
        verify_coverage()
    elif args.command == "package":
        verify_pdf(ROOT / PDF)
        package(args.archive)
    else:
        check_archive(args.archive)


if __name__ == "__main__":
    main()
