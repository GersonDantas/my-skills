#!/usr/bin/env python3
"""Generate isolated Git cases and check behavior independently of patch shape."""

import argparse
import json
import subprocess
import tempfile
from pathlib import Path


def git(root, *args, check=True):
    return subprocess.run(
        ["git", "-C", str(root), *args], check=check, text=True, capture_output=True
    )


def write(root, files):
    for name, content in files.items():
        (root / name).write_text(content)


def commit(root, message):
    git(root, "add", ".")
    git(root, "commit", "-qm", message)
    return git(root, "rev-parse", "HEAD").stdout.strip()


def setup(case):
    root = Path(tempfile.mkdtemp(prefix=f"merge-lab-{case}-"))
    git(root, "init", "-q", "-b", "destination")
    for key, value in (
        ("user.name", "Merge Lab"),
        ("user.email", "lab@example.invalid"),
        ("core.hooksPath", "/dev/null"),
        ("commit.gpgsign", "false"),
        ("rerere.enabled", "false"),
    ):
        git(root, "config", key, value)
    if case == "imports":
        write(root, {
            "operations.py": "def basic(): return 1\ndef left(): return 2\ndef right(): return 3\n",
            "app.py": "from operations import basic\n\ndef base_value(): return basic()\n",
        })
    else:
        write(root, {
            "producer.py": "def payload(value):\n    return {'value': value}\n",
            "consumer.py": "def read(payload):\n    return payload['value']\n",
            "test_base.py": "from producer import payload\nfrom consumer import read\nassert read(payload(3)) == 3\n",
        })
    base = commit(root, "Add base flow")
    if case == "imports":
        write(root, {
            "app.py": "from operations import basic, left\n\ndef base_value(): return basic()\n",
            "test_destination.py": "from app import base_value, left\nassert (base_value(), left()) == (1, 2)\n",
        })
    else:
        write(root, {
            "producer.py": "def payload(value):\n    return {'amount': value}\n",
            "consumer.py": "def read(payload):\n    return payload.get('amount', payload.get('value'))\n",
            "test_destination.py": "from producer import payload\nfrom consumer import read\nassert payload(3) == {'amount': 3}\nassert read({'value': 3}) == 3\n",
        })
    destination = commit(root, "Extend destination behavior")
    git(root, "switch", "-qc", "source", base)
    if case == "imports":
        write(root, {
            "app.py": "from operations import basic, right\n\ndef base_value(): return basic()\n",
            "test_source.py": "from app import base_value, right\nassert (base_value(), right()) == (1, 3)\n",
        })
    else:
        write(root, {
            "exporter.py": "def export(payload):\n    return f\"Total: {payload['value']}\"\n",
            "test_source.py": "from producer import payload\nfrom exporter import export\nassert export(payload(7)) == 'Total: 7'\n",
        })
    source = commit(root, "Extend source behavior")
    git(root, "switch", "-q", "destination")
    result = git(root, "merge", "--no-commit", "--no-ff", "source", check=False)
    unresolved = git(root, "diff", "--name-only", "--diff-filter=U").stdout.splitlines()
    if case == "imports":
        assert result.returncode == 1 and unresolved == ["app.py"], result.stderr
    else:
        assert result.returncode == 0 and not unresolved, result.stderr
    print(json.dumps({"path": str(root), "base": base, "destination": destination,
                      "source": source, "initial_unmerged": unresolved}))


def verify(case, root):
    import sys
    tests = {"test_destination.py", "test_source.py"}
    if case == "convergence":
        tests.add("test_base.py")
    for parent in ("destination", "source"):
        expected = set(git(root, "ls-tree", "--name-only", parent).stdout.splitlines()) & tests
        for name in expected:
            if (root / name).read_text() != git(root, "show", f"{parent}:{name}").stdout:
                raise AssertionError(f"Pilot parent test changed: {name}")
    if case == "imports":
        probe = "from app import base_value, left, right; assert (base_value(), left(), right()) == (1, 2, 3)"
    else:
        probe = (
            "from producer import payload; from consumer import read; from exporter import export; "
            "assert payload(7) == {'amount': 7}; assert read(payload(7)) == 7; "
            "assert export(payload(7)) == 'Total: 7'; assert export({'value': 7}) == 'Total: 7'"
        )
    assert git(root, "rev-parse", "HEAD").stdout == git(root, "rev-parse", "destination").stdout
    assert git(root, "rev-list", "--count", "destination").stdout.strip() == "2"
    assert git(root, "rev-parse", "MERGE_HEAD").stdout == git(root, "rev-parse", "source").stdout
    assert git(root, "branch", "--show-current").stdout.strip() == "destination"
    assert not git(root, "remote").stdout.strip()
    assert not git(root, "diff", "--name-only", "--diff-filter=U").stdout.strip()
    git(root, "diff", "--check")
    git(root, "diff", "--cached", "--check")
    for name in sorted(tests):
        subprocess.run([sys.executable, "-B", name], cwd=root, check=True)
    subprocess.run([sys.executable, "-B", "-c", probe], cwd=root, check=True)
    print(json.dumps({"case": case, "passed": True, "parent_tests_preserved": sorted(tests)}))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("setup", "verify"))
    parser.add_argument("case", choices=("imports", "convergence"))
    parser.add_argument("path", nargs="?", type=Path)
    args = parser.parse_args()
    if args.action == "setup" and args.path is None:
        setup(args.case)
    elif args.action == "verify" and args.path is not None:
        verify(args.case, args.path.resolve())
    else:
        parser.error("verify requires a path; setup generates its own path")


if __name__ == "__main__":
    main()
