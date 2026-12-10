#!/usr/bin/env python3
"""Persist a single expired-session notice."""

from pathlib import Path
import os

NOTICE = "Your session expired, please log in again: the only thing autosaved was our decision to log you out."
MAX_CHARS = 199


def render_notice():
    if not NOTICE or len(NOTICE) > MAX_CHARS:
        raise ValueError("notice length is not allowed")
    if NOTICE.strip() != NOTICE:
        raise ValueError("notice has surrounding whitespace")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in NOTICE):
        raise ValueError("notice contains a control character")
    return NOTICE.encode("utf-8") + b"\n"


def target_path():
    folder = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(folder).expanduser() / "entry.txt"


def store(payload):
    destination = target_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    staging = destination.with_name(destination.name + ".staging")
    with staging.open("wb") as handle:
        handle.write(payload)
        handle.flush()
        os.fsync(handle.fileno())
    os.chmod(staging, 0o644)
    staging.replace(destination)
    if destination.read_bytes() != payload:
        raise OSError("stored notice failed verification")


def run():
    store(render_notice())
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
