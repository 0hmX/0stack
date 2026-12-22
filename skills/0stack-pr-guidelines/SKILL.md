---
name: 0stack-pr-guidelines
description: How to structure, size, prove and describe pull requests, including stacked reproduction-then-fix PRs and what tscircuit reviewers expect. Use before starting a bug fix that will become a PR, and before opening, updating, splitting, or marking ready any PR, in any repository. Also use when asked to reproduce a bug, "make a PR", "clean up my PR", or check a PR before review, even if guidelines aren't mentioned.
---

# PR guidelines

The goal is a PR a reviewer can trust quickly: small, with visible proof that it works. The repository's own contribution rules win where they differ.

## Plan the change

- **Find the owning repository first.** Fix a bug where it originates, not in the project where it showed up.
- **Prefer removing code to adding it.** Look for something to delete, simplify or reuse before writing something new. If the PR still adds more than it removes, be able to say why. Don't cut tests or readability to improve the count.
- **Avoid `bun patch`.** It hides a fix from everyone else using the dependency. Fix it upstream, or upgrade. If a patch is the only workable option, explain why in the PR and link the upstream issue or PR.
- **Keep the diff on topic.** Leave out unrelated refactors, formatting and dependency bumps.

## Fix bugs with two stacked PRs

1. **Reproduction:** add the smallest case that shows the bug. Make it visual where possible, such as a snapshot, so the problem can be seen without running anything. Base it on the default branch.
2. **Fix:** base this branch on the reproduction branch. Its diff then shows the fix and the snapshot changing from wrong to right.

Keep CI meaningful in the first PR: capture the current wrong output in a snapshot, or use the test runner's expected-failure marker, and say clearly that it records a bug. Link the PRs to each other. After the first merges, retarget the second to the default branch.

Use one PR when splitting adds nothing, such as for a typo or when the repository doesn't accept stacks. Still include the regression test.

## Open it early and describe it honestly

Open a draft once there is a useful, tested increment, and share the link. Only publish where the user has authorized it, and leave merging to them unless they ask.

In the description, cover what was wrong, what changed, and how it was verified. For visual changes, put before and after images in the body. Claim only what was shown: "passes on a synthetic test" is different from "works on the real board", and the title should not promise more than the diff delivers.

Before marking it ready, read the whole diff as a reviewer would, run the repository's own format, type and test commands, and check that CI passes. Remove leftover debugging and comments that only narrate the code.

## tscircuit repositories

Read [references/tscircuit.md](references/tscircuit.md) before writing code for a `tscircuit/*` repository. It covers the conventions reviewers there ask for most often. If the repository uses TypeScript, also run the deterministic checks described there before opening, pushing to, or marking ready a PR.
