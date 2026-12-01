"""Validate requirement tracking and relative Markdown links after file moves."""

from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]


def main():
    record = (ROOT / "docs/planning/PROJECT_RECORD.md").read_text()
    problems = []
    for prefix, count in {"R": 16, "D": 26, "A": 10}.items():
        for number in range(1, count + 1):
            key = f"{prefix}{number:02}"
            if not re.search(r"^\| " + key + r" \|", record, re.M):
                problems.append(f"Missing tracking entry: {key}")
    if re.findall(r"^- \[[ x]\] Phase (\d):", record, re.M) != list("0123456"):
        problems.append("Expected phases 0-6 once each")
    for path in [ROOT / "README.md", *(ROOT / "docs").rglob("*.md")]:
        for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", path.read_text()):
            if target.startswith(("https:", "http:", "mailto:", "#", "/")):
                continue
            relative = target.split("#", 1)[0]
            if not (path.parent / relative).exists():
                problems.append(f"Broken link in {path.relative_to(ROOT)}: {target}")
    if problems:
        raise SystemExit("\n".join(problems))
    print("Tracking structure and relative Markdown links verified. "
          "Delivery completion is not validated by this check.")


if __name__ == "__main__":
    main()
