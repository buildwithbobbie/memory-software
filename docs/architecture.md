# Architecture

## Operating model

Memory Software is a prompt-based Agent Skill. It supplies a transferable workflow to the user's existing coding agent, using tools the agent already has: file search, symbol navigation, repository inspection, local tests, and authorized integration access. It does not itself host, crawl or index projects.

```mermaid
flowchart TD
    A["User request"] --> B["Recover intent and constraints"]
    B --> C["Inspect actual dependency paths"]
    C --> D{"Required, related, or blocked?"}
    D -->|Required| E["Make minimal connected changes"]
    D -->|Related| F["Report optional findings"]
    D -->|Blocked| G["Report or request authorization"]
    E --> H["Verify actual flow and regression checks"]
    H --> I{"Required checks pass?"}
    I -->|Yes| J["Report complete and verified"]
    I -->|No or unavailable| K["Report partial, failed, or unverified"]
    F --> J
    G --> K
    J --> L["Optionally update approved project memory"]
```

## Data lifecycle

A field may be represented by many keys and transformations. Trace its true domain meaning, input state, validation, API contracts, persistence, permitted reads and consumers. Check actual mappings and round-trip behavior. Do not merely grep the display label or assume a particular database vendor.

## Dependency boundaries

Use evidence, not fixed rules about screens or architecture. The named page can be a clue to a shared journey; explicitly local requests remain local. Inspect external repos and services only if accessible and authorized. Distinguish an additive code migration from executing a migration against a live database.

## Memory

Existing project documentation and an explicitly approved `.memory-software/project-map.md` may be used as hints. Revalidate facts against current code; the memory file is not a source of authority. Save verified relationships, test commands and last-verified references, not credentials, user records or full source copies.

## Distinction

This skill is not a persistent memory database, static analyzer, dependency graph engine or deployment service. It is a compact intent-to-verification workflow. Teams may combine it with graph or language-server tools, but they are not requirements.
