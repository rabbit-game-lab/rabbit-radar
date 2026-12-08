# Building a prompt set

The prompt set is the instrument. A bad set gives a confident answer to the wrong question. Keywords are not prompts.

## Where buyer wording comes from

In this order, using only what's available without extra access:

1. Sales notes, support tickets, "how did you hear about us" answers, if the owner shares them.
2. Forum threads (Reddit, Hacker News, niche forums): `site:reddit.com <category> recommend`. Copy how people actually ask.
3. Public reviews: what people wanted to do before buying.
4. Competitors' "alternatives" and "vs" pages.

## Template (24 discovery + 5 branded, per language)

| Type | Count | Asks | `words` |
|---|---|---|---|
| `best` (category words) | 3 | "best <category> for …" | `category` |
| `best` (buyer words) | 3 | the problem, no category jargon | `buyer` |
| `persona` | 4 | a real constraint: team size, age, budget, stack | either |
| `alternatives` | 4 | "alternatives to <competitor>" | either |
| `vs` | 3 | "X vs Y for <case>" (reported separately) | either |
| `price` | 3 | "how much does … cost", "free/cheap option with …" | either |
| `howto` | 4 | "how do I …" where the product is one possible answer | either |

Keep at least 2 category-words prompts and one of each type if the total is 20–25.

Branded (`b01`–`b05`, type `branded`, never in visibility scores): what is <brand>; how much does <brand> cost; does <brand> have <real feature>; <brand> vs <main competitor>; is <brand> good for <main use case>.

## Rules

- No discovery prompt names the brand.
- **No country or city** in any prompt. Drift is a finding.
- Write like a person: short, sometimes lowercase, with context.
- One question per prompt. Every "best X" carries a real constraint.
- Buyer-words prompts: forbidden list = category vocabulary + vendor names. Situation nouns are fine ("my kids", "an app").
- Native language per market, not translated from another set. Ids per language: `p01-es`, `p01-en`.
- Each discovery prompt maps to ≥1 capability (`cap-01`…). A capability without prompts is blind.
- Freeze ids and text. Never renumber. Changing the set breaks the series: version it and compare old and new separately.

## File format (`prompt-set.md`)

```markdown
# prompt-set v1 — frozen YYYY-MM-DD

Site type: <product/SaaS | e-commerce | local service | media | portfolio>
No country in any prompt.

## Forbidden words (buyer cohort)
- <category term>, <vendor name>, …

## Capabilities
| cap id | capability or job | source page |
|---|---|---|
| cap-01 | <capability> | <url> |

## Prompts
| id | prompt | type | words | lang | caps | persona |
|---|---|---|---|---|---|---|
| p01-en | best <category> for <constraint> | best | category | en | cap-01 | <persona> |
| p04-en | <problem in buyer words> | best | buyer | en | cap-01 | <persona> |
| b01-en | what is <brand> | branded | branded | en | | |
```

Store `prompt-set-version` (e.g. `v1`) next to it. Near-purchase prompts for the browser phase are usually the `alternatives`, `vs`, `price` and `best` prompts (8–11 total).
