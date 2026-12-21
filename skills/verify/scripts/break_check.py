#!/usr/bin/env python3
"""Break rules one at a time in a scratch copy and report whether the tests notice.

    break_check.py --test "npm test" < breaks.json

breaks.json is a list of {"rule", "file", "old", "new"}. `old` must appear exactly
once in `file`. Your files stay as they are. Exits 1 unless every break is caught.
Needs git and macOS or Linux.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import signal
import subprocess
import sys
import tempfile
from pathlib import Path

INSTALLED = {"node_modules", ".venv", "venv"}


def copy_repo(root: Path, scratch: Path) -> None:
    """Copies tracked files, new files and installed dependencies."""
    listed = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"], cwd=root, check=True, capture_output=True
    ).stdout
    for name in filter(None, os.fsdecode(listed).split("\0")):
        source, target = root / name, scratch / name
        if source.is_file() or source.is_symlink():
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target, follow_symlinks=False)
    for folder, names, _ in os.walk(root):
        for name in INSTALLED.intersection(names):
            target = scratch / Path(folder, name).relative_to(root)
            if not target.exists():
                target.parent.mkdir(parents=True, exist_ok=True)
                # A link would lead workspace packages back to the unbroken source, so clone instead.
                clone = ["-cRP"] if sys.platform == "darwin" else ["-RP", "--reflink=auto"]
                if subprocess.run(["cp", *clone, Path(folder, name), target], capture_output=True).returncode:
                    shutil.rmtree(target, ignore_errors=True)
                    subprocess.run(["cp", "-RP", Path(folder, name), target], check=True)
        names[:] = [name for name in names if name not in INSTALLED and name != ".git"]


def run(command: str, scratch: Path, timeout: int) -> tuple[int | None, str]:
    """The exit code, or None when the command hung, and what it printed."""
    # Python would otherwise reuse bytecode from before a same-size edit.
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
    process = subprocess.Popen(
        command, shell=True, cwd=scratch, env=env, text=True, errors="replace", start_new_session=True,
        stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
    )
    try:
        output, _ = process.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        os.killpg(process.pid, signal.SIGKILL)
        process.communicate()
        return None, ""
    return process.returncode, output


def reason(output: str, healthy: str = "") -> str:
    """The first line that looks like the failure and was not there when the tests passed."""
    usual = {line.strip() for line in healthy.splitlines()}
    lines = [line.strip() for line in output.splitlines() if line.strip() and line.strip() not in usual]
    telling = [line for line in lines if "error" in line.lower()]
    return (telling or lines or ["no output"])[0][:160]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--test", required=True, help="command that exits 0 when the tests pass")
    parser.add_argument("--timeout", type=int, default=300, help="seconds allowed per run")
    args = parser.parse_args()
    breaks = json.load(sys.stdin)
    if not breaks:
        parser.error("no breaks given")

    root = Path(subprocess.run(["git", "rev-parse", "--show-toplevel"], check=True, capture_output=True, text=True).stdout.strip())
    with tempfile.TemporaryDirectory(prefix="break-check-") as folder:
        scratch = Path(folder).resolve()
        copy_repo(root, scratch)
        code, healthy = run(args.test, scratch, args.timeout)
        if code != 0:
            print(f"The tests fail or hang before any break: {reason(healthy)}")
            return 2
        caught = 0
        for item in breaks:
            path = (scratch / item["file"]).resolve()
            if not path.is_relative_to(scratch):
                print(f"INVALID  {item['rule']}: {item['file']} is outside the repo")
                continue
            original = path.read_text() if path.is_file() else ""
            found = original.count(item["old"])
            if found != 1 or item["old"] == item["new"]:
                print(f"INVALID  {item['rule']}: `old` appears {found} times in {item['file']}, or equals `new`")
                continue
            path.write_text(original.replace(item["old"], item["new"]))
            code, output = run(args.test, scratch, args.timeout)
            path.write_text(original)
            if code is None:
                print(f"HUNG     {item['rule']}: no result after {args.timeout}s, try another break")
            elif code == 0:
                print(f"MISSED   {item['rule']}: tests still pass")
            else:
                caught += 1
                print(f"CAUGHT   {item['rule']}: {reason(output, healthy)}")
    print(f"{caught} of {len(breaks)} caught")
    if not caught:
        print("If even an obvious break is missed, the tests may be loading an installed copy of the code.")
    return 0 if caught == len(breaks) else 1


if __name__ == "__main__":
    sys.exit(main())
