"""Deterministic entry point that writes the 1%-battery excuse to entry.txt."""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to /output."""
    env_output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(env_output_dir) if env_output_dir else Path("/output")


def main() -> None:
    """Copy the repository's line.txt verbatim into entry.txt."""
    # Anchor to __file__ so the script works regardless of the caller's cwd.
    source_path = Path(__file__).resolve().parent / "line.txt"
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Preserve exact UTF-8 bytes and enforce world-readable 0644 permissions.
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(source_path.read_bytes())
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
