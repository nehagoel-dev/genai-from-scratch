from pathlib import Path

ROOT = Path(__file__).parent.parent
EXERCISE_FOLDERS = ["python", "llm", "rag", "agents", "web", "db", "coding"]


def test_every_exercise_folder_has_a_readme():
    missing = [f for f in EXERCISE_FOLDERS if not (ROOT / f / "README.md").is_file()]
    assert missing == []
