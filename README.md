# 0stack

0hmX’s skills use the name `0stack-<skill-name>`. For example, install the PR guidelines for Claude Code with these commands.

```sh
gh repo clone 0hmX/0stack ~/0hmx/skill
mkdir -p ~/.claude/skills
ln -sfn ~/0hmx/skill/skills/0stack-pr-guidelines ~/.claude/skills/0stack-pr-guidelines
```

## Skills

- [`0stack-mac-disk-cleanup`](skills/0stack-mac-disk-cleanup/SKILL.md)
- [`0stack-order-pcb-jlc`](skills/0stack-order-pcb-jlc/SKILL.md)
- [`0stack-pcb-design-review`](skills/0stack-pcb-design-review/SKILL.md)
- [`0stack-pr-guidelines`](skills/0stack-pr-guidelines/SKILL.md)
- [`0stack-talking-head-video-edit`](skills/0stack-talking-head-video-edit/SKILL.md)

Each skill’s own license takes precedence over the repository’s MIT license. See [AGENTS.md](AGENTS.md) for details.
