# News verification rules

Rules for news and current-affairs videos. Stricter than evergreen rules because facts change during
production and errors spread fast.

## 1. Source independence

- Independent = different reporting, different origin. Wire copy republished by 20 outlets is one source.
- Check bylines and "according to" lines: if every story cites the same agency or official, you have one source.
- A primary document (court filing, official statement, dataset, recorded speech) counts as one strong
  source; it still needs context from a second source for interpretation.

## 2. Labels (on screen and in narration)

| Label | When | Narration pattern |
|---|---|---|
| Confirmed | official record, or ≥ 2 independent credible confirmations | state plainly, cite source on screen |
| Reported | 1 credible outlet with named sourcing, not yet confirmed | "<Outlet> reports that..." |
| Claimed | a party to the event asserts it | "<Party> says..., which <other party> denies" |
| Analysis | interpretation by us or a named expert | "One reading is...", "<Expert> argues..." |
| Unknown | not established | "It is not yet known whether..." |

Use one consistent visual treatment per label for the whole channel (e.g. a small tag in the lower-left safe
area: Confirmed = solid ink, Reported = outlined, Analysis = italic).

## 3. Timestamps and updates

- Put "As of <date> <time> <timezone>" in the first 30 s or the opening lower third, and in the description.
- Re-check fast-moving facts within 6 hours of publishing. If a fact changed, update the description,
  pin a correction comment, and fix the video if the platform allows.
- Keep a `review/news-log.md`: time checked, claim id, status change.

## 4. Sensitive categories

| Category | Rule |
|---|---|
| Casualties, damage figures | official or multiple independent sources; give range and source; update |
| Blame and attribution of attacks | attribute explicitly; never state as fact before official confirmation |
| Names of suspects or victims | official release only; consider omitting private individuals |
| Elections and polls | name pollster, sample, field dates, margin of error |
| Health emergencies | public-health authorities and peer-reviewed sources only |
| Contested territory | use neutral naming; show disputed borders as disputed (dashed) |

## 5. Visual verification (images, footage, maps)

1. Find the earliest upload (reverse image search, platform search by keywords and date).
2. Check location cues (signs, terrain, buildings, sun angle) and date cues (weather, events).
3. Confirm the uploader's identity and rights; license or link; record in `review/credits.md`.
4. Label reconstructions, illustrations and AI-generated imagery on screen as such.
5. Never use footage from a different event as "illustrative" without a label.

## 6. Corrections policy (publish it)

State in the channel description: how to report errors, how corrections are shown (pinned comment +
description note + on-screen fix when possible), and that labels distinguish confirmed facts from analysis.

## 7. Lateral reading checklist for a new outlet

- Who owns and funds it?
- Does it publish corrections?
- Do established outlets cite it?
- Does it name reporters and sources?
- Is it known for a particular slant? Account for it; do not rely on it alone.
