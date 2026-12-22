---
name: 0stack-mac-disk-cleanup
description: Find what is using disk space on a Mac, propose specific deletions, and reclaim a measured number of GB. Use for storage audits, large cleanup requests, old chats and workspaces, videos, or developer caches.
---

# Mac disk cleanup

## Establish the target

Run `python3 scripts/space.py` from this skill's directory before deleting anything. Save the printed baseline in the conversation. Use decimal GB unless the user specifies GiB. “Free up 100 GB” means increase available space by 100 GB. “Have 100 GB free” means reach that total. If the goal changes, keep the original baseline and apply the latest goal. Measure each volume separately.

For an audit, stop after reporting candidates. For cleanup, start authorized work while measuring other categories. Prior approvals from other cleanup sessions do not carry over.

## Find enough space early

- Run `python3 scripts/space.py --scan` for a first pass. For a deeper breakdown pass specific directories after `--scan`. Add `--exclude-modules` to estimate what remains after dependency cleanup. Results are local estimates. Avoid adding parents to children or summing overlapping scans. APFS clones, hard links, snapshots and active writes can make the actual gain much smaller.
- Inspect the largest entries first. Include hidden package stores, browser downloads, application caches, T3 scratch and worktrees, Documents, Movies, Downloads, developer outputs and user-owned temporary files. Spotlight can miss recordings. Check actual files and distinguish exports from tracked assets and Photos libraries.
- As soon as the authorized inventory looks insufficient, present a short ranked set of choices with sizes, what will be lost, and whether recovery needs downloads. Ask about concrete groups in one round and continue independent work. An aggressive target alone grants no permission to discard unique files, commits, credentials, app state, cloud copies or other users' data. Honor explicit approvals without asking twice.

## Preserve what matters

- Treat chat text, workspace files, project entries and provider history separately. For a retention window, capture the cutoff once using local time and compare last activity in UTC. Include archived chats, nested conversations and shared folders. Protect parent chats when deletion would cascade. Verify retained counts and paths. If the user approves removing files while keeping chats, explain which chats will lose their working directories.
- Use the app's supported deletion interface. Archiving can leave data on disk. Removing a T3 project can leave its folder behind. Never edit live databases or remove a shared scratch root. Check active processes and keep the current working directory, the skill installation and any running cleanup scripts outside deletion targets.
- Verify dependency folders have manifests and no local edits or nested repositories worth keeping. Prefer disposable package downloads and build outputs first. Check for unpushed branches, untracked work, local-only packages, virtual environments and linked worktrees before treating a folder as replaceable.

## Execute and verify

Use a reviewed list of exact paths. Recheck identity, ownership, symlinks, mount boundaries, active use and exclusions immediately before deletion. Avoid overlapping jobs. Use a few workers for independent folders. Batch enough to make progress and remeasure before expanding scope. Stop discretionary deletion at the target and finish any explicit “delete all” groups.

Run `python3 scripts/space.py --baseline BYTES --reclaim-gb 100` with the original byte count and requested amount, or use `--free-gb 100` for a total-free target. For long jobs report actual GB gained, remaining gap, what is running and meaningful blockers. Wait for jobs to exit, check errors and rescan leftovers. Report initial and final free space, net gain, preserved exceptions, and any reinstall or restore consequences. Keep private file lists and chat content out of public artifacts.
