# Audit flow

An audit runs in three phases. Each new site gets a fresh working context; later phases of the same audit continue that context. Phases can be run by one agent or split between agents, but the prompt set and raw results always live on disk, never only in memory.

## Phase 0 — Profile (part of phase 1)

- Read the home, pricing, docs and legal pages. Fill the brand profile: brand, aliases, domain and hosts, what it sells, buyers, category, market, languages, seed competitors (3–8), and `not_confused_with` (same-name entities).
- Decide the site type: product/SaaS, e-commerce, local service, media, or personal/portfolio. Portfolio sites get prompts about their projects, not product pricing.

## Phase 1 — Proxy search and technical checks

1. **Freeze the prompt set first** (see `prompts/README.md`): write the exact text of every prompt to disk before running anything.
2. **Web search proxy.** Run every discovery and branded prompt verbatim through a web search API. Never add a country or city. Append each raw result to `raw-results.jsonl` / `branded-results.jsonl` as you go.
3. **Open pages.** For the ~10 prompts closest to purchase (`alternatives`, `vs`, `price`, then `best`), open the top 5–8 pages and record who is named, recommended, priced, and dated.
4. **Third parties.** Lists, comparisons, forums (Reddit), videos (YouTube), social posts. Record which competitors they name and whether the brand is there. Unreadable ones are marked for phase 2.
5. **Accuracy (W# errors).** Number every wrong claim `W1`, `W2`… with the claim, the truth (with the live URL proving it), the source URL of the error, and whether the surface is owned or third-party.
6. **Technical.** robots.txt on every relevant host (AI search/user bots vs. training bots), raw server HTML of key pages, canonical, sitemap status codes and `lastmod`, soft-404, legal pages, `lang`/hreflang, JSON-LD, `llms.txt`, http→https and www redirects (see lessons learned before reporting any http failure).
7. **Performance.** A local Lighthouse run (mobile) if a hosted API quota is unavailable.
8. **Is Agentic.** Fetch the stored report (or run the public CLI); record score, `report_url`, `scanned_at`, failed essential checks.
9. Compute a provisional score.

## Phase 2 — Real browser searches (second source)

With a headless browser and **no sign-in**:

1. Run the near-purchase prompts (8–11) verbatim in at least two public engines, e.g. DuckDuckGo and Google with interface language set to the market language (`hl=es`). Record for each: top results, brand position, whether an AI summary appears and which brands/sources it names, and whether the site is cited without being named.
2. If an engine shows a captcha or a partial page, record **no medido** for that engine and move on. Never solve captchas or sign in.
3. Open third-party pages that phase 1 could not read (403, bot challenge, JS-only). Exclude from pillar B only if the browser can't load them either, and say which.
4. Run the branded queries to check name collisions.
5. Write everything to `browser-results-YYYY-MM-DD.json` (schema: `schemas/browser-results.schema.json`).

Only accept cookies; never accept anything else, never fill forms.

## Phase 3 — Merge, report, close

1. Merge the browser series as a **second source**. The headline score stays on the proxy series; report agreement between sources (e.g. "0 of 3 sources").
2. Finalize findings `F01…`, lost-prompt labels and causes, proposals.
3. Render the score card (`templates/score-card/`).
4. Write the report (`templates/report.md`) and embed the score card in it.
5. Run the closing checklist (`skills/aeo-audit/closing-checklist.md`).
6. Update history: `YYYY-MM-DD.json`, `YYYY-MM-DD.md`, `latest.json`, `shipped.md` (schema: `schemas/history.schema.json`). Dates use the auditor's local timezone, stated in the file.

## Re-audits

A re-audit updates the same report and adds a **"Qué cambió"** section: side-by-side scoreboards (same prompts, same method), movement from weakest to strongest (own page starts appearing → mention → recommendation → first place), and which shipped fixes explain which changes. Weekly mode proposes at most 5 *new* actions; if nothing changed, say so and don't pad.
