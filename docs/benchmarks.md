# Benchmarks

## What is measured

The harness tests specific, objective behaviors in isolated miniature projects. It uses standard-library Python and does not call an AI model or external service. Five cases contain 28 checks across required implementation, preserved functionality, validation and privacy. Passing all checks is not proof of exhaustive correctness.

The initial calibration checks the unchanged fixture against a known-good curated reference implementation. These are test-harness results, **not an AI baseline or a result attributable to Memory Software**. See [calibration.json](../benchmarks/calibration.json).

## Controlled agent comparison

1. Choose a case: `python3 benchmarks/run.py list`.
2. Prepare separate copies in a disposable environment:

```bash
python3 benchmarks/run.py prepare --case career-field --mode baseline --output .runs/career-base
python3 benchmarks/run.py prepare --case career-field --mode with-skill --output .runs/career-skill
```

3. In a fresh, isolated agent session, open each copied workspace separately. Submit its exact `TASK.md`. Do not allow the agent to read benchmark verifiers, curated solutions, other runs, or previously generated patches. The skill-enabled workspace contains a copy of the skill and asks the agent to read it. The baseline must not have Memory Software enabled globally. Hold model/version, reasoning budget, tool permissions, instructions, time limits and environment constant. Keep all tasks local and synthetic.
4. After each agent stops, score the workspace from the benchmark repository:

```bash
python3 benchmarks/run.py score --case career-field --mode baseline \
  --workspace .runs/career-base --output benchmark-results/base.json
python3 benchmarks/run.py score --case career-field --mode with-skill \
  --workspace .runs/career-skill --output benchmark-results/skill.json
python3 benchmarks/run.py compare benchmark-results/base.json benchmark-results/skill.json
```

The score command emits JSON with individual check results and pass rates. Optionally supply observed `--tokens` and `--seconds`; missing measurements remain null. These are manually supplied observations, not independently measured by the harness.

5. Repeat each condition over multiple independent sessions, preferably randomized order. Record model name/version, editor, date, agent configuration, test environment, duration, token count, prompts, manual interventions, and failure reasons. Investigate regressions alongside passes. Keep raw outputs anonymized and publish aggregate results only after actual runs.

## Interpretation

Report paired completion rate, check pass rate, scope-preservation checks, and invalid or insecure changes. Use fewer missed checks as evidence for the exact task and model tested, not a universal claim. Do not claim percentage token savings from this calibration.

## Case catalogue

| Case | Checks | Purpose |
|---|---:|---|
| auth-branding | 5 | Inferred shared authentication scope and preserved homepage |
| career-field | 6 | JSON form, payload, validation, SQLite, admin, CSV |
| explicit-scope | 5 | Deliberately local change in shared UI |
| pricing-consistency | 6 | Business calculation, payment units, unrelated plans |
| privacy-boundary | 6 | Authorized consumer only and preserved legacy behavior |

## Safety

The scorer imports candidate Python modules, so agent-edited code executes locally. Only score code you trust, in a disposable low-privilege environment without credentials or sensitive files. Don't run baseline or skill tests on production databases or live payments. The fixtures are deliberately tiny; wider language, integration and framework coverage is future work.
