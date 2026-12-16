# Publish and launch on GitHub

## Create the repository

1. Create a new public GitHub repository named `memory-software`. If uploading this complete project, avoid generating a separate README or license in the empty repository.
2. Upload the contents of the `memory-software` folder, including hidden `.github` and `.gitignore` files. The root must directly contain `README.md`, `SKILL.md`, `LICENSE`, `assets/`, and other project folders.
3. Set the short description: **An open-source, intent-aware AI coding skill that traces dependencies, fixes missed changes, and verifies complete user flows.**
4. Suggested topics: `agent-skills`, `ai-coding`, `claude-code`, `codex`, `vibe-coding`, `software-engineering`, `dependency-analysis`, `testing`, `open-source`.
5. In repository settings, upload `assets/social-preview.png` as the social image. Enable private vulnerability reporting if available. Review the copyright holder in LICENSE.
6. Installation examples use the published GitHub username `buildwithbobbie`. Verify the Skills CLI command in a disposable project before promoting it.
7. Check the Actions tab and ensure the validation workflow passes. Only after success, add a real CI badge to the README:

   ```markdown
   ![GitHub Actions](https://github.com/buildwithbobbie/memory-software/actions/workflows/validate.yml/badge.svg)
   ![GitHub stars](https://img.shields.io/github/stars/buildwithbobbie/memory-software)
   ```

   These badges reflect actual live repository information; do not add fabricated star counts or results.
8. Publish a `v0.1.0` release after testing and reviewing the release candidate.

## Release notes

**Memory Software v0.1.0 — first public release**

A portable, intent-aware coding skill for software engineers and AI-assisted builders. It traces affected flows, checks end-to-end field consistency, respects local scope, and reports verification.

Includes a local installer, five benchmark fixtures, 28 objective checks, and full documentation. Initial verifier calibration passed; cross-agent performance testing remains open.

## Announcement draft

Have you ever asked an AI coding agent to make a small change, only to discover it missed related screens or backend logic?

I built Memory Software after encountering exactly this problem: changes to authentication branding and form fields that did not reach the connected workflow.

Memory Software is a lightweight, open-source AI coding skill that helps agents trace dependencies, complete necessary changes, and verify the entire affected flow before claiming success.

It's designed for SDEs, vibe coders, QA engineers, and founders using AI-assisted development.

No additional API key or server is required by the skill. The benchmark suite is open and reproducible; real model comparisons are still being collected.

Try it on your own project and share an anonymized scenario, a bug report, or an improvement.

GitHub: [Insert published repository link]

#OpenSource #VibeCoding #SoftwareEngineering #AICoding #ClaudeCode #Codex
