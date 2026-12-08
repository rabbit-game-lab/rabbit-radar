# Methodology

The AEO Score (0–100) summarizes how findable and how correctly described a site is in search results and in AI answers. It is computed at the end of every run from data the audit already collected, stored with its sub-items, and compared run over run with the same prompt set.

Band labels are kept in Spanish because they are the canonical labels used in reports.

## Pillars

| Pillar | Max | How it is computed |
|---|---|---|
| **A. Visibility in answers** | 40 | A1 = 20 × min(1, recommended ÷ discovery prompts ÷ 0.5). A2 = 10 × min(1, recommended in the *buyer-words* cohort ÷ 0.4). A3 = 10 × min(1, own share of voice ÷ share of voice of the leading competitor); 10 if the brand leads or ties the lead with a share above 0; 0 if no brand has any share of voice (every prompt is open ground). |
| **B. Third parties** | 15 | 15 × min(1, share of readable third-party pages reviewed (guides, rankings, comparisons, threads) that name the brand ÷ 0.5). Videos without a transcript don't count. |
| **C. Accuracy** | 15 | 15 − 1.5 × errors on owned surfaces (site, llms.txt, schema, store listing) − 0.5 × errors on third-party surfaces. Floor 0. Engine errors (a wrong claim in an AI summary or pasted answer with no page source) are listed as W# but weigh 0: the headline uses the search proxy series, which has no engine answers. |
| **D. Technical readability** | 20 | 5 checks × 4 pts (4 ok, 2 partial, 0 fail): (1) AI search/user bots allowed in robots.txt; (2) content and prices in server-rendered HTML; (3) clean indexing: canonical, sitemap all 200, no linked legal pages returning 404, staging not indexed, no soft-404; (4) language and metadata: `lang`, titles/descriptions in the right language, hreflang when multilingual; (5) schema and llms.txt present and consistent with the site. |
| **E. Agent-readiness** | 10 | Is Agentic score ÷ 10. Low weight on purpose. |

### Bands

| Range | Band |
|---|---|
| 0–29 | invisible |
| 30–49 | débil |
| 50–69 | en carrera |
| 70–84 | fuerte |
| 85+ | líder |

## Core counts (discovery prompts only)

Branded prompts ("what is <brand>") never enter visibility numbers; they feed accuracy.

| Term | Definition |
|---|---|
| **Mention** | The brand (or a listed alias) appears in a result title, snippet, URL, or in the body of an opened result page, and the sentence is not about a same-name entity. |
| **Citation (own domain)** | A result or a source in an answer points to a URL on the brand's own hosts. |
| **Recommendation** | The page presents the brand as an option the reader could choose (list entry, comparison row offered as an alternative, "use X for…"). Must be read by a human or a careful reader; a passing mention, a warning, or the subject of "alternatives to X" is not a recommendation. |

Derived rates: recommendation rate, mention rate, own-domain citation rate, first place, share of voice (per brand, same set), and the **no-vendor rate** (prompts where nobody is recommended — open ground, not failure). Report them split by language, by prompt type, and by category words vs. buyer words. The category/buyer gap is usually the biggest finding.

With one sample per prompt, show counts with denominators ("2 of 24"), never a headline rank.

## "Citada sin nombre" (cited without being named)

The companion headline metric. Count discovery prompts where a page of the site is among the sources of the answer, but the answer does not name the brand. Each series has its own operational rule:

- **Search proxy (headline series):** a result on the brand's own hosts appears in the results of the prompt, but neither its title nor its snippet names the brand or an alias, and the brand is not recommended in that prompt. The page is being used for the topic, not for the brand.
- **Browser second source:** the engine's AI summary lists a page on the brand's own hosts among its sources, but the summary text does not name the brand.
- **Pasted answers:** same as the browser rule, on the pasted answer and its sources.

The card and the first line use the headline series. Always report it next to the total, at the same level: number of cases, which prompts, and the total recomputed as if those cases counted as recommendations. Example format: `55.7 · citada sin nombre en 6 → 70.9`. If there are none, say `0`.

It appears in the first line of the report, on the score card, and in history (`aeo_score.cited_unnamed`).

## Missing data and ranges

- Never invent a sub-item. If a pillar couldn't be measured, mark it **no medido** and say why.
- If one or more pillars are not measured, report the score as a **range**:
  - **floor** = unmeasured pillars counted as 0;
  - **ceiling** = measured points scaled to 100 over the measured maximum (`measured_points ÷ measured_max × 100`);
  - optionally a midpoint, clearly labelled. Show the band of floor and ceiling everywhere the range appears, including the score card (e.g. `débil – en carrera`).
- Pillar C needs the live site to know the truth. If the site can't be read, mark C "no medido" too unless every claim could be verified another way.
- Third-party pages that couldn't be read count as **no verificados**: they leave the denominator, they are not zeros.
- A failed check is "unknown", never "the brand doesn't appear".

## Provisional ±5

Every score is provisional. ±5 is a **default assumption**, not a measured interval: one sample per prompt can move several prompts between runs, and each discovery prompt is worth roughly 1–2 points of pillar A.

A first run is a baseline; run the baseline twice on different days to learn the noise floor before calling any change real. Once both baselines exist, the margin becomes `± max(5, |baseline_1 − baseline_2|)`, stored as `provisional_pm`. Compare only runs with the same prompt set version and the same collection method; a move smaller than the margin is reported as noise.

## Why each lost prompt was lost

Each discovery prompt where the brand was not recommended gets exactly one outcome label and one cause.

| Label | Meaning |
|---|---|
| `open_ground` | No vendor recommended |
| `not_in_the_running` | Brand neither named nor cited |
| `cited_not_picked` | Own domain appears, others are recommended |
| `named_not_picked` | Brand named, others recommended |
| `wrong_facts` | Brand described incorrectly |

| Cause | Typical fix |
|---|---|
| `missing_info` | Add the answer to the closest existing page |
| `weak_positioning` | Rewrite the first paragraph / comparison |
| `missing_third_party` | Outreach list (proposed, never executed by the agent) |
| `wrong_facts` | Fix the source; goes first |
| `access` | Technical fix (robots, JS-only content, 404) |
| `not_a_fit` | None; drop from backlog |

Improve an existing page before proposing a new one.

## Proposals

Each proposal states **what**, **evidence** (a prompt id, URL, HTTP check or scanner result from this run), **impact** (`alto`/`medio`/`bajo`), **effort** (`alto`/`medio`/`bajo`) and **where** it gets fixed. Wrong facts that originate on the site itself go first. Rank by how many near-purchase prompts (`alternatives`, `vs`, `price`) a fix could move.

## Measurement to propose (never configure)

An "AI assistants" channel above Referral in analytics (referrers such as `chatgpt.com`, `perplexity.ai`, `gemini.google.com`, `copilot.microsoft.com`, `claude.ai`), a "ChatGPT / AI assistant" option in "how did you hear about us", tied to an existing conversion event. Treat branded search and direct traffic as soft signals only.
