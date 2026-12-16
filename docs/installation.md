# Installation

Memory Software is a single, portable Agent Skills instruction file. No runtime package or service is necessary for the skill. Python 3.10+ is needed only for the optional installer and benchmarks.

## Local project installation

Download or clone the public repository. From its root, run one command for the desired agent:

```bash
python3 scripts/install.py --agent claude --project /absolute/path/to/project
python3 scripts/install.py --agent codex --project /absolute/path/to/project
python3 scripts/install.py --agent gemini --project /absolute/path/to/project
python3 scripts/install.py --agent cursor --project /absolute/path/to/project
```

Run only the command appropriate to your agent. On Windows, use a Python installation supporting Python 3.10+ and quote paths containing spaces. Use `python` or `py -3` if that is your Python launcher. The installer is local and does not contact the network.

| Target | Project path |
|---|---|
| Claude Code | `.claude/skills/memory-software/SKILL.md` |
| Codex / shared agents | `.agents/skills/memory-software/SKILL.md` |
| Gemini CLI | `.gemini/skills/memory-software/SKILL.md` |
| Cursor | `.cursor/skills/memory-software/SKILL.md` (or shared supported path; confirm your version) |

For a dry run add `--dry-run`. For an existing different file the installer stops; add `--force` only after reviewing the replacement. It retains a backup before replacing. Use `--global` instead of `--project` to install under your home directory, where your agent supports personal skills.

## Optional third-party Skills CLI

After this repository is published under your actual GitHub username:

```bash
npx skills add buildwithbobbie/memory-software --skill memory-software
```

The external CLI is not part of this project. Consult its current Node.js requirements and prompts. Use the actual public repository slug. Local install from a downloaded directory and manual file copy are available without npm.

## Verify and invoke

Open the agent in the target project. Check its skill listing or ask: “Can you access the memory-software skill? Read and apply its instructions to this task.”

For Claude Code you may invoke the skill via `/memory-software` if discovered. For Codex you may use `$memory-software` if listed. Other agents can explicitly receive “Use Memory Software” along with the file if needed. If discovery fails, consult the agent's current configuration and start a fresh session if required by that agent.

For a coding agent without native skill support, attach or paste [SKILL.md](../SKILL.md). Merely uploading it to GitHub does not automatically install it.

## Uninstall

Remove only the installed `memory-software` skill file or directory from your selected project or personal skill scope. Retain any backups you need. This does not remove optional repository memory or alter product source code.

## Documentation sources

- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [OpenAI skills](https://learn.chatgpt.com/docs/build-skills)
- [Gemini CLI skill management](https://geminicli.com/docs/cli/using-agent-skills/)
- [Cursor Agent Skills announcement](https://prod.cursor.com/changelog/2-4)
- [Skills CLI](https://github.com/vercel-labs/skills)

The local copier and its destination mapping have tests. Actual agent discovery and behavior can vary by version; full cross-agent testing is still pending.
