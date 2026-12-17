import contextlib
from pathlib import Path


def main() -> None:
    git_dir = Path(".git")
    if not git_dir.exists():
        print("Run this script from the repository root after git init.")
        raise SystemExit(1)
    hooks_dir = git_dir / "hooks"
    hooks_dir.mkdir(exist_ok=True)
    hook = hooks_dir / "pre-commit"
    hook.write_text(
        "#!/bin/sh\n"
        "echo 'Running Ruff...'\n"
        "py -m ruff check . || exit 1\n"
        "py -m ruff format --check . || exit 1\n"
        "echo 'Running pytest...'\n"
        "py -m pytest || exit 1\n",
        encoding="utf-8",
    )
    with contextlib.suppress(OSError):
        hook.chmod(0o755)
    print("Installed .git/hooks/pre-commit")


if __name__ == "__main__":
    main()
