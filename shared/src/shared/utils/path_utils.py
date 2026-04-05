from pathlib import Path

_PROJECT_ROOT = Path(__file__).resolve().parents[4]


def resolve_project_path(relative_path: str) -> Path:
    """Convert a relative path (from project root) to an absolute path."""
    path = Path(relative_path)
    if path.is_absolute():
        return path
    return (_PROJECT_ROOT / path).resolve()


if __name__ == "__main__":
    print(resolve_project_path("shared"))
    print(_PROJECT_ROOT)
