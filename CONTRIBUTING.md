# Contributing

Thanks for helping improve rabbit-radar. This repository holds the knowledge layer of the audit: methodology, agent skill, templates and schemas.

## What fits

- Fixes to the methodology, with the reasoning and, if possible, a public example that shows the problem.
- New measurement traps for `docs/lessons-learned.md`, each with a rule an agent can follow.
- Schema fixes that keep existing run files valid, or a `schema_version` bump that explains the migration.
- Template and score card improvements.

## What doesn't

- **No audit data.** Don't commit runs, raw results, prompt sets, reports or score cards of real sites, yours or anyone else's. Use `example.com` and fictional brands in examples. `.gitignore` blocks the usual file names; it is not a guarantee.
- No personal data, credentials or internal URLs.
- No changes that make an audit write, sign in, contact anyone or pay for something (see `docs/security.md`).

## Changing the score

The AEO Score is compared run over run. A change to weights, bands or a sub-item formula breaks that comparison, so a pull request that changes the score must:

1. say which pillars and sub-items move and why;
2. update `docs/methodology.md`, `skills/aeo-audit/SKILL.md`, the schemas and the score card together;
3. state that runs before and after the change are not comparable.

## Pull requests

Keep them small and focused. Describe what changed and how you checked it (for example, schema files still parse, the score card renders at 1080×1350 without overflow).

By contributing you agree that your contribution is licensed under the MIT License in `LICENSE`.
