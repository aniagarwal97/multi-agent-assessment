"""Validate relative links in the shipped documentation."""

from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]


def main():
    problems = []
    for path in [ROOT / "README.md", *(ROOT / "docs").rglob("*.md")]:
        for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", path.read_text()):
            if target.startswith(("https:", "http:", "mailto:", "#", "/")):
                continue
            relative = target.split("#", 1)[0]
            if not (path.parent / relative).exists():
                problems.append(f"Broken link in {path.relative_to(ROOT)}: {target}")
    if problems:
        raise SystemExit("\n".join(problems))
    print("Relative Markdown links verified.")


if __name__ == "__main__":
    main()
