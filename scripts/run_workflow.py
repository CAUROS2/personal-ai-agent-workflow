"""Create a local record folder for one AI agent workflow task."""

import argparse
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def normalize_task_name(name: str) -> str:
    allowed = []
    for char in name.lower().strip():
        if char.isalnum():
            allowed.append(char)
        elif char in {" ", "-", "_"}:
            allowed.append("-")
    slug = "".join(allowed).strip("-")
    return slug or "untitled-task"


def main():
    parser = argparse.ArgumentParser(description="Create an AI workflow run folder.")
    parser.add_argument("--task", required=True, help="Task name, for example: debug-python-script")
    args = parser.parse_args()

    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    slug = normalize_task_name(args.task)
    run_dir = ROOT / "runs" / f"{timestamp}-{slug}"
    run_dir.mkdir(parents=True, exist_ok=False)

    record = run_dir / "record.md"
    record.write_text(
        "\n".join(
            [
                "# AI Agent Workflow Record",
                "",
                f"- Task: {args.task}",
                f"- Created at: {timestamp}",
                "- Client:",
                "- Model:",
                "- Agent stages:",
                "- Input:",
                "- Output:",
                "- Verification:",
                "- Review:",
                "- Lessons:",
                "",
            ]
        ),
        encoding="utf-8",
    )
    print(f"Created {record}")


if __name__ == "__main__":
    main()
