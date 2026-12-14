"""Create a structured practice folder for any day (1-180) in the AI/ML course."""

from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

PHASE_MAP = [
    (1, 30, "01-python-data-science", [
        (1, 7, "week-01-python-basics"),
        (8, 14, "week-02-intermediate-python"),
        (15, 21, "week-03-numpy-pandas"),
        (22, 30, "week-04-visualization-stats"),
    ]),
    (31, 60, "02-machine-learning", [
        (31, 37, "week-05-math-for-ml"),
        (38, 44, "week-06-ml-intro"),
        (45, 52, "week-07-ml-algorithms"),
        (53, 60, "week-08-model-evaluation"),
    ]),
    (61, 90, "03-deep-learning", [
        (61, 67, "week-09-neural-networks"),
        (68, 74, "week-10-pytorch"),
        (75, 82, "week-11-dl-concepts"),
        (83, 90, "week-12-practical-dl"),
    ]),
    (91, 120, "04-genai-llm-rag", [
        (91, 97, "week-13-llm-fundamentals"),
        (98, 104, "week-14-llm-apis"),
        (105, 112, "week-15-embeddings-vectordb"),
        (113, 120, "week-16-rag-pipeline"),
    ]),
    (121, 150, "05-ai-agents-mcp", [
        (121, 127, "week-17-ai-agents"),
        (128, 134, "week-18-langchain-langgraph"),
        (135, 142, "week-19-mcp-tools"),
        (143, 150, "week-20-evals-guardrails"),
    ]),
    (151, 180, "06-production-portfolio", [
        (151, 157, "week-21-fastapi-advanced"),
        (158, 164, "week-22-docker-cicd"),
        (165, 172, "week-23-aws-deployment"),
        (173, 180, "week-24-final-portfolio"),
    ]),
]


def resolve_day_dir(day: int) -> Path:
    """Return the target directory path for the given course day (1-180)."""
    if not 1 <= day <= 180:
        raise ValueError("Day must be between 1 and 180.")
    for start_d, end_d, phase_dir, weeks in PHASE_MAP:
        if start_d <= day <= end_d:
            for w_start, w_end, week_dir in weeks:
                if w_start <= day <= w_end:
                    return ROOT / phase_dir / week_dir / f"day-{day:02d}"
    raise ValueError(f"Could not map day {day}.")


def create_day(day: int, topic: str) -> Path:
    """Scaffold README, practice, exercises, notes, and quiz files for a day."""
    day_dir = resolve_day_dir(day)
    day_dir.mkdir(parents=True, exist_ok=True)
    today = date.today().isoformat()
    is_revision = day % 7 == 0

    readme = day_dir / "README.md"
    if not readme.exists():
        kind = "Revision & Weekly Assessment" if is_revision else "Daily Lesson"
        readme.write_text(
            f"# Day {day:02d} — {topic}\n\n"
            f"- **Date:** {today}\n"
            f"- **Type:** {kind}\n\n"
            "## ⏱️ 4-Hour Study Checklist\n"
            "- [ ] 60 min — Theory & concepts (30%)\n"
            "- [ ] 60 min — Type & run code examples (`practice.py`)\n"
            "- [ ] 60 min — Mini project / hands-on build\n"
            "- [ ] 30 min — Exercises (`exercises.py`)\n"
            "- [ ] 30 min — Quiz (`quiz.md`), `notes.md`, & English tech vocab\n\n"
            "## 🔄 Git Save Command\n"
            "```bash\n"
            "git add .\n"
            f'git commit -m "Day {day:02d}: {topic}"\n'
            "git push origin main\n"
            "```\n",
            encoding="utf-8",
        )

    templates = {
        "practice.py": (
            f'"""Day {day:02d} — {topic}: Concept practice."""\n\n'
            "# Write and experiment with today's lesson examples here.\n"
        ),
        "exercises.py": (
            f'"""Day {day:02d} — {topic}: Practice exercises."""\n\n'
            "# Solve today's exercises without copy-pasting solutions.\n"
        ),
        "notes.md": (
            f"# Day {day:02d} Revision Notes — {topic}\n\n"
            "## Key Concepts Learned\n- \n\n"
            "## Mistakes / Bugs Fixed Today\n- \n\n"
            "## New English Technical Terms (add to root notes/tech-vocabulary.md too)\n- \n"
        ),
        "quiz.md": (
            f"# Day {day:02d} Progress Test — {topic}\n\n"
            "**Score:** ` / `\n\n"
            "## Answers\n1. \n"
        ),
    }

    for filename, content in templates.items():
        path = day_dir / filename
        if not path.exists():
            path.write_text(content, encoding="utf-8")

    return day_dir


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a new daily practice folder.")
    parser.add_argument("day", type=int, help="Day number (1 to 180)")
    parser.add_argument("topic", nargs="?", default="Daily Practice", help="Topic title")
    args = parser.parse_args()

    day_dir = create_day(args.day, args.topic)
    print(f"Ready: {day_dir.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
