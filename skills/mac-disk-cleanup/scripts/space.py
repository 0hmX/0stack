#!/usr/bin/env python3
"""Read-only macOS disk measurements. All sizes are decimal GB."""
import argparse
import math
import shutil
import stat
import subprocess
from pathlib import Path

GB = 10**9
HOME = Path.home()


def measure(path, baseline, reclaim, free):
    available = shutil.disk_usage(path).free
    print(f"Available {available / GB:.2f} GB ({available} bytes)", flush=True)
    if baseline is not None:
        print(f"Net gain {(available - baseline) / GB:.2f} GB")
    if reclaim is not None or free is not None:
        target = baseline + reclaim * GB if reclaim is not None else free * GB
        print(f"Remaining {max(0, target - available) / GB:.2f} GB", flush=True)


def scan(root, exclude_modules, limit):
    if root.is_symlink() or not root.is_dir():
        print(f"Skipped {root}")
        return
    cmd = ["du", "-k", "-x", "-d", "1"]
    if exclude_modules:
        cmd.extend(["-I", "node_modules"])
    # Keep paths with spaces and tabs intact. du reports allocated KiB.
    result = subprocess.run(cmd + [str(root.absolute())], stdout=subprocess.PIPE,
                            text=True, errors="replace")
    # BSD du -d lists directories only and cannot be combined with -a.
    entries = set()
    try:
        for child in root.absolute().iterdir():
            info = child.lstat()
            if stat.S_ISREG(info.st_mode):
                entries.add((info.st_blocks / 2, str(child)))
    except OSError as error:
        print(f"Partial file listing for {root} ({error})")
    for line in result.stdout.splitlines():
        size, _, name = line.partition("\t")
        if size.isdigit() and name and Path(name) != root.absolute():
            entries.add((int(size), name))
    print(f"\n{root}" + (" (partial scan)" if result.returncode else ""))
    for size, name in sorted(entries, reverse=True)[:limit]:
        print(f"{size * 1024 / GB:9.3f} GB  {name}")
    print(flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--volume", type=Path, default=HOME)
    parser.add_argument("--baseline", type=int, help="initial available bytes")
    goals = parser.add_mutually_exclusive_group()
    goals.add_argument("--reclaim-gb", type=float)
    goals.add_argument("--free-gb", type=float)
    parser.add_argument("--scan", nargs="*", type=Path, metavar="DIR")
    parser.add_argument("--limit", type=int, default=12)
    parser.add_argument("--exclude-modules", action="store_true")
    args = parser.parse_args()
    if args.reclaim_gb is not None and args.baseline is None:
        parser.error("--reclaim-gb requires --baseline")
    if args.limit < 1 or any(v is not None and (v < 0 or not math.isfinite(v))
                             for v in [args.baseline, args.reclaim_gb, args.free_gb]):
        parser.error("use nonnegative finite sizes and a positive limit")
    measure(args.volume.expanduser(), args.baseline, args.reclaim_gb, args.free_gb)
    if args.scan is not None:
        roots = args.scan or [HOME / name for name in (
            "Movies", "Downloads", "Library/Caches", ".bun", ".npm", ".cache",
            "Library/pnpm", ".t3", "Documents", "Library/Application Support",
            ".claude", ".codex")] + [Path("/private/tmp")]
        for root in roots:
            scan(root.expanduser(), args.exclude_modules, args.limit)


if __name__ == "__main__":
    main()
