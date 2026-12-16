# Contributing

Memory Software welcomes software engineers, product builders, QA engineers, and vibe coders.

1. Reproduce a missed-dependency or scope-expansion problem using a synthetic minimal project.
2. Open a benchmark-case or bug issue. Describe the request, expected connected changes, unrelated behavior to preserve, and observed result.
3. For a pull request, update the smallest relevant instructions or benchmark fixture and run:
   ```bash
   python3 scripts/validate.py
   python3 -m unittest discover -s tests -v
   python3 benchmarks/run.py self-test
   ```
4. Add or improve objective checks. If reporting model performance, include the paired-run protocol and raw anonymized results; no invented metrics.
5. Explain any change to the skill's scope, security behavior or installation paths.

Keep the standalone skill concise, framework-independent and practical. Do not submit credentials, personal information, private source code or real production data. Respect the MIT license and disclose third-party assets.
