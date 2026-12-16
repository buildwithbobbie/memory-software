# Security policy

## Reporting

Please use the repository's **Security → Report a vulnerability** private channel if it is enabled. If unavailable, open a minimal public issue asking the maintainer for a private reporting channel, without posting exploit details, credentials or affected private data.

## Boundaries

- The skill does not grant tool access or change an agent's security policy.
- Do not apply live migrations, destructive changes or external writes beyond authorized scope.
- The installer copies a local skill file and does not use the network. Existing different files require explicit replacement.
- The benchmark executes local candidate code: run it only in a disposable trusted environment without secrets.
- The optional project map must not retain credentials, personal records or chat transcripts.
- No bundled telemetry, hosted service or mandatory external API calls.

This is an early release candidate; no formal security audit has been completed.
