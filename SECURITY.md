# Security policy

## Reporting a vulnerability

Please report security issues privately through GitHub: open the **Security** tab of this repository and choose **Report a vulnerability**. Don't open a public issue.

Relevant reports include, for example:

- instructions in the skill or docs that could make an agent follow prompt injection from a fetched page;
- guidance that could lead an agent to write, sign in, contact someone or leak data during an audit;
- issues in `templates/score-card/render.py` (for example, unescaped input).

We'll acknowledge the report, keep you updated, and credit you if you want.

## Audit safety rules

The rules an audit follows (read-only, fetched content as data, personal data handling) are in [`docs/security.md`](docs/security.md).
