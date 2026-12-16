<p align="center">
  <img src="assets/banner.png" alt="Memory Software: One request. Complete impact. Discover dependencies, fix connected flows, verify the whole change." width="100%">
</p>

<p align="center">
  <img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-36d399">
  <a href="https://github.com/buildwithbobbie/memory-software/actions/workflows/validate.yml"><img alt="CI" src="https://github.com/buildwithbobbie/memory-software/actions/workflows/validate.yml/badge.svg"></a>
  <img alt="Release: 0.1.0 candidate" src="https://img.shields.io/badge/release-0.1.0%20candidate-818cf8">
  <img alt="Standard: Agent Skills" src="https://img.shields.io/badge/Agent%20Skills-portable-818cf8">
  <img alt="Skill runtime dependencies: none" src="https://img.shields.io/badge/skill%20dependencies-none-36d399">
</p>

<p align="center">
  <a href="#quick-start">Quick start</a> ·
  <a href="docs/installation.md">Install</a> ·
  <a href="docs/use-cases.md">Examples</a> ·
  <a href="docs/benchmarks.md">Benchmarks</a> ·
  <a href="CONTRIBUTING.md">Contribute</a> ·
  <a href="docs/publishing.md">Publish</a>
</p>

# Memory Software

**You request one change. Memory Software checks the whole impact.**

An open-source, technology-independent AI coding skill for software development engineers, full-stack developers, vibe coders, QA engineers, solo builders and teams. It prompts coding agents to identify missed requirements, trace affected systems, make the necessary connected changes, and verify the intended behavior without expanding scope unnecessarily.

It is a workflow, not a separate model, paid service, or hosted memory engine.

**Try it in 30 seconds**

```bash
git clone https://github.com/buildwithbobbie/memory-software
cd memory-software
python3 scripts/install.py --agent claude --project /path/to/your/project
```

Replace `claude` with `codex`, `gemini`, `cursor` or `agents`. Then ask: *"Use Memory Software to add an optional Applying For field to the Careers page."*

## The problem

An AI agent can complete the literal request and still leave the product inconsistent.

| User asks | What a narrow fix might miss | What Memory Software instructs the agent to inspect |
|---|---|---|
| Remove a logo on login | Signup and recovery use the same layout | Auth flow, shared components and unrelated branding |
| Add a Careers field | The database never receives that value | Form, validation, API, storage, admin and exports |
| Update a product price | Checkout still charges the old amount | Pricing contract, totals, receipts and payment mapping |
| Add delivery instructions | A private field leaks into analytics | Authorized data consumers, privacy and retention |
| Update one screen only | Shared component changes all screens | Explicit scope, alternatives and regression checks |

These are examples, not hardcoded page names or technology rules.

## See the workflow

<p align="center"><img src="assets/demo.gif" width="100%" alt="Five-scene illustrative workflow, showing a new form field, missed dependencies, lifecycle tracing, impact resolution and verification."></p>

*30-second illustrated demonstration, not a recorded agent run or measured performance result.*

## Quick start

The skill itself requires no extra API key, framework, database or server. Your coding agent needs access to the systems involved.

**1. Download this repository or clone it.** From the repository page, use Code → Download ZIP, or clone its published URL.

**2. Install in your target project.** Run the included installer from the downloaded repository (Python 3.10+):

```bash
python3 scripts/install.py --agent claude --project /path/to/your/project
```

Replace `claude` with `codex`, `gemini`, `cursor` or `agents` as appropriate. The installer copies one standalone file and refuses to overwrite a different existing skill unless `--force` is supplied. Use `--dry-run` to preview.

You can also copy [SKILL.md](SKILL.md) directly into your agent's project skill directory. See [installation](docs/installation.md) for the paths, alternatives and limitations. Once the project is public, users can optionally install through the third-party Skills CLI:

```bash
npx skills add buildwithbobbie/memory-software --skill memory-software
```

This external CLI requires a supported Node.js version; review its documentation before use.

**3. Ask normally.** Explicit invocation is best when testing:

> Use Memory Software to add an optional Applying For field to the Careers page.

The agent should inspect actual linked layers, fix only required parts and report any blocked external changes.

## What it teaches an agent

| Capability | Intended behavior |
|---|---|
| Intent awareness | Recover the outcome, constraints and implied consistency |
| Dependency awareness | Trace actual incoming and outgoing references and user journeys |
| Data consistency | Follow field keys, mappings, validation, storage and authorized consumers |
| Impact resolution | Update all required owned layers without unnecessary edits |
| Regression prevention | Preserve unrelated behavior, compatibility and security |
| Project memory | Optionally maintain a concise verified project relationship map |
| Completion gate | Report complete, partial, blocked or unverified outcomes honestly |

Read [architecture](docs/architecture.md) for its operating model and boundaries. The skill discovers actual connections; it does not automatically grant access or execute deployments.

## Compatibility

| Environment | Recommended installation | Validation status |
|---|---|---|
| Claude Code | `.claude/skills/memory-software/SKILL.md` | Installed and loaded by name in Claude Code (Dec 2026); full benchmark run pending |
| Codex | `.agents/skills/memory-software/SKILL.md` | Installer tested; prior isolated skill fixtures exercised |
| Gemini CLI | `.gemini/skills/memory-software/SKILL.md` | Path documented; end-to-end agent test pending |
| Cursor | `.cursor/skills/memory-software/SKILL.md` or supported shared location | Installer tested; discovery/version check needed |
| Other coding assistants | Supply standalone skill instructions explicitly | Agent-dependent; not validated |

Compatibility details and official source links are in [installation](docs/installation.md).

## Reproducible benchmark suite

Run the local calibration and unit tests:

```bash
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
python3 benchmarks/run.py self-test
```

The five cases exercise shared UI flow, explicit page-only scope, full-stack field lifecycle, privacy boundaries and pricing consistency. They contain **28 objective checks**. The unchanged fixtures and curated correct solutions calibrate the verifier, not the coding agent.

| Benchmark case | Unchanged fixture | Reference solution |
|---|---:|---:|
| Auth branding | 2/5 | 5/5 |
| Careers field | 1/6 | 6/6 |
| Explicit scope | 4/5 | 5/5 |
| Pricing consistency | 2/6 | 6/6 |
| Privacy boundary | 3/6 | 6/6 |
| **Total** | **12/28** | **28/28** |

**These are verifier self-test results, not A/B results or claims of improvement by Memory Software.** No live AI API calls are made by the benchmark harness. Real agent runs can be prepared, scored and compared separately. See [benchmark protocol](docs/benchmarks.md) and [calibration output](benchmarks/calibration.json).

## Safety and limitations

- Prompt-based guidance is not a deterministic dependency graph or guarantee of complete coverage.
- Cross-application dependencies require access; unavailable services are reported as blocked.
- Production migrations, external writes, sensitive permissions and destructive actions require authorization.
- Project memory is optional, checked against current code and must never contain secrets or personal data.
- Actual token savings, speed, accuracy and additional agent compatibility require controlled testing. No such performance claims are made here.

## Contribute

Found a case where an agent missed a dependency? Open an issue with a reproducible synthetic example and expected behavior. See [contributing](CONTRIBUTING.md) and the [roadmap](ROADMAP.md). If the skill helps, consider starring or sharing the repository.

## License

[MIT](LICENSE). First public release candidate. Created by Dinesh Kumar.
