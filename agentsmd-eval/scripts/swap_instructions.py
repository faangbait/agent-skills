#!/usr/bin/env python3
"""Swap the content of an instructions file (AGENTS.md, CLAUDE.md, ...) for A/B tests.

Claude only reads instructions from their real path, so two versions can't be
live at once. The versions are kept in files beside the real one:

    AGENTS.md           what Claude reads; its content is swapped during runs
    AGENTS.md-control   the version the user started with (empty = no file existed)
    AGENTS.md-eval      the draft being tested; make edits here

Content is written in place, never renamed over, so symlinks such as
CLAUDE.md -> AGENTS.md keep working. Git is not used.

Usage:
    python -m scripts.swap_instructions init    <instructions-file>
    python -m scripts.swap_instructions status  <instructions-file>
    python -m scripts.swap_instructions restore <instructions-file>
    python -m scripts.swap_instructions finish  <instructions-file> --keep eval|control [--discard]
"""

import argparse
import fcntl
import signal
import sys
import time
from contextlib import contextmanager
from pathlib import Path


class SwapError(Exception):
    """The files are in a state that is not safe to change automatically."""


def control_path(instructions_file: Path) -> Path:
    path = instructions_file.resolve()
    return path.with_name(path.name + "-control")


def eval_path(instructions_file: Path) -> Path:
    path = instructions_file.resolve()
    return path.with_name(path.name + "-eval")


def read(path: Path) -> bytes:
    """Return a file's content, treating a missing file as empty."""
    return path.read_bytes() if path.exists() else b""


def install(instructions_file: Path, content: bytes) -> None:
    """Make content live. Empty content means "no instructions file"."""
    path = instructions_file.resolve()
    if content:
        path.write_bytes(content)
    else:
        path.unlink(missing_ok=True)


def _save_aside(instructions_file: Path) -> None:
    """Keep a copy of live content that is about to be replaced."""
    path = instructions_file.resolve()
    saved = path.with_name(f"{path.name}-unsaved-{time.strftime('%Y%m%d-%H%M%S')}")
    saved.write_bytes(read(path))
    print(f"Warning: {path} had unexpected changes; copy saved to {saved}", file=sys.stderr)


def init(instructions_file: Path) -> None:
    """Create the control and eval files, or check that existing ones are usable."""
    control, draft = control_path(instructions_file), eval_path(instructions_file)
    live = read(instructions_file)
    if control.exists():
        if live == read(control):
            pass
        elif draft.exists() and live == read(draft):
            # An earlier run was killed while the draft was live
            install(instructions_file, read(control))
        else:
            raise SwapError(
                f"{instructions_file} matches neither {control.name} nor {draft.name}.\n"
                f"If a benchmark was killed part-way, run `restore`. If the file was edited\n"
                f"since {control.name} was made, delete {control.name} and run `init` again."
            )
    else:
        control.write_bytes(live)
    if not draft.exists():
        draft.write_bytes(read(control))


def restore(instructions_file: Path) -> None:
    """Put the control version back after an interrupted run."""
    control, draft = control_path(instructions_file), eval_path(instructions_file)
    if not control.exists():
        raise SwapError(f"{control} does not exist; nothing to restore")
    if read(instructions_file) not in (read(control), read(draft)):
        _save_aside(instructions_file)
    install(instructions_file, read(control))


def finish(instructions_file: Path, keep: str, discard: bool = False) -> None:
    """Install the chosen version and remove its side file (and the other's, if discard)."""
    paths = {"control": control_path(instructions_file), "eval": eval_path(instructions_file)}
    for path in paths.values():
        if not path.exists():
            raise SwapError(f"{path} does not exist; run `init` first")
    if read(instructions_file) not in [read(p) for p in paths.values()]:
        _save_aside(instructions_file)
    install(instructions_file, read(paths[keep]))
    paths.pop(keep).unlink()
    other = next(iter(paths.values()))
    if discard or not read(other):
        other.unlink()
    else:
        print(f"Left the other version at {other}")


@contextmanager
def exclusive(instructions_file: Path):
    """Allow one benchmark at a time per file, and unwind cleanly when terminated.

    The lock is released by the OS if the process dies, so it can't go stale.
    """
    def _terminate(signum, frame):
        raise SystemExit(128 + signum)

    with open(control_path(instructions_file), "rb") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise SwapError(f"Another benchmark is already using {instructions_file}") from None
        previous = {s: signal.signal(s, _terminate) for s in (signal.SIGTERM, signal.SIGHUP)}
        try:
            yield
        finally:
            for signum, handler in previous.items():
                signal.signal(signum, handler)


@contextmanager
def swapped(instructions_file: Path, content: bytes):
    """Make content live for the duration of the block, then put the original back."""
    original = read(instructions_file)
    try:
        install(instructions_file, content)
        yield
    finally:
        if read(instructions_file) not in (content, original):
            # A run (or the user) edited the file while it was swapped
            _save_aside(instructions_file)
        install(instructions_file, original)


def status(instructions_file: Path) -> str:
    control, draft = control_path(instructions_file), eval_path(instructions_file)
    if not control.exists():
        return "not initialized"
    live = read(instructions_file)
    if live == read(control):
        same = " (eval is identical)" if live == read(draft) else ""
        return "control is live" + same
    if draft.exists() and live == read(draft):
        return "eval is live"
    return "live content matches neither control nor eval"


def main():
    parser = argparse.ArgumentParser(description="Manage control/eval versions of an instructions file")
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("init", "status", "restore", "finish"):
        p = sub.add_parser(name)
        p.add_argument("instructions_file", type=Path)
        if name == "finish":
            p.add_argument("--keep", choices=["control", "eval"], required=True, help="Version to install")
            p.add_argument("--discard", action="store_true", help="Also delete the version not kept")
    args = parser.parse_args()

    try:
        if args.command == "init":
            init(args.instructions_file)
        elif args.command != "status":
            if not control_path(args.instructions_file).exists():
                raise SwapError(f"{control_path(args.instructions_file)} does not exist; run `init` first")
            with exclusive(args.instructions_file):
                if args.command == "restore":
                    restore(args.instructions_file)
                else:
                    finish(args.instructions_file, args.keep, args.discard)
    except SwapError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    print(f"{args.instructions_file}: {status(args.instructions_file)}")


if __name__ == "__main__":
    main()
