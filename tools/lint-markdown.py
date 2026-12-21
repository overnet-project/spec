"""Run Spec's Markdown lint rules on the tracked documents in one checkout."""

import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def main(source):
    policy = Path(__file__).resolve().parents[1] / ".markdownlint-cli2.yaml"
    tracked = subprocess.check_output(["git", "-C", source, "ls-files", "-z", "--", "*.md"])
    with tempfile.TemporaryDirectory() as work:
        # Only stage documents: never load npm settings or executable linter
        # configuration from the repository being checked.
        shutil.copyfile(policy, Path(work) / policy.name)
        files = []
        for name in os.fsdecode(tracked).split("\0"):
            path = Path(name)
            if not name or {"node_modules", "vendor"}.intersection(path.parts[:-1]):
                continue
            source_file = source / path
            if source_file.is_symlink() or not source_file.is_file():
                continue
            target = Path(work) / path
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source_file, target)
            files.append(":" + name)  # markdownlint-cli2 literal path, not a glob
        if not files:
            print("No maintained Markdown files to lint.")
            return 0
        return subprocess.run(
            ["npx", "--yes", "markdownlint-cli2@0.24.1", "--no-globs", *files],
            cwd=work,
        ).returncode


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1] if len(sys.argv) > 1 else ".")))
