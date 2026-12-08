# Score card (1080 × 1350 PNG)

Summary image embedded in the report. Light orange palette, an orange side-view emoji-style rabbit illustration in the top-right corner, no wordmark.

## Files

- `score-card.html` — the card, with `{{PLACEHOLDERS}}`.
- `data.example.json` — example values for every placeholder (fictional `example.com`).
- `render.py` — fills the template and screenshots it with headless Chrome/Chromium.
- `rabbit-orange.png` — decorative illustration (392 × 484, transparent). Replace with your own if you prefer.

## Render

```sh
python3 templates/score-card/render.py templates/score-card/data.example.json score.png
```

Requires `python3` and a Chrome/Chromium binary on `PATH` (`google-chrome`, `chromium`, `chromium-browser`). Alternative: open the filled HTML in any headless browser and screenshot a 1080×1350 viewport at scale 1.

## Placeholders

| Placeholder | Meaning |
|---|---|
| `DOMAIN_UPPER` | Audited domain, uppercase |
| `DATE_LABEL` | Run date, e.g. `8 DIC 2026` |
| `SCORE` | Total with one decimal (`42,0`) or a range (`31,0–58,0`) |
| `IS_RANGE` | `true` if `SCORE` is a range: the number shrinks and moves above the band row |
| `BAND` | invisible · débil · en carrera · fuerte · líder. For ranges, both bands: `Débil – En carrera` (same band twice → write it once) |
| `STATUS_LINE` | e.g. `provisorio ±5 · primera corrida` (use the measured margin once two baselines exist) |
| `CITED_UNNAMED` | e.g. `0 casos`, `2 casos → 47,3 si contaran` |
| `A_PTS`…`E_PTS` | Pillar points, or `no medido` |
| `A_PCT`…`E_PCT` | Bar width 0–100 = points ÷ max × 100 |
| `A_MEASURED`…`E_MEASURED` | `false` shows "no medido" styling (hatched bar) |
| `A_NOTE`…`E_NOTE` | One short evidence line per pillar |
| `WIN1_TITLE`, `WIN1_TEXT` | Usually "Lo que más suma" |
| `WIN2_TITLE`, `WIN2_TEXT` | Usually "Lo más rápido" |

Keep notes to one or two lines per card so nothing overflows. Values are HTML-escaped, except `IS_RANGE` and `*_MEASURED`.

Always show on the card: total, band, "citada sin nombre", and the provisional margin.
