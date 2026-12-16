---
name: source-verification
description: >-
  Fact-checks every load-bearing claim, quote and number before it reaches a video script or screen. Uses
  lateral reading, traces claims back to primary sources, verifies quotes word for word in their original
  context, sanity-checks numbers (units, scale, base rates, dates), applies news rules (two independent
  sources, confirmed vs reported vs analysis labels, as-of timestamps), flags contradictions and writes a
  verification report with a verdict per claim. Use when someone says "fact-check this", "verify my script",
  "is this true", "check these numbers", "did they really say that", "sources disagree", "is this source
  reliable", or before publishing any news, science, history or health video.
---

# Source Verification & Fact-Check

Takes the research ledger (or a script) and returns a verdict for every claim the video depends on, with
the evidence that decided it. Its output decides what the narrator may state as fact, what must be
qualified, and what must be cut.

## When to use

- After `deep-topic-research`, before `story-architecture` locks the outline.
- Again after the script is written (new claims creep in) and before publishing.
- When a viewer, editor or creator challenges a fact.
- For news: on every claim, every time, with timestamps.

## When not to use

- No sources exist yet: run `deep-topic-research` first.
- The question is about narrative, not truth: `story-architecture` or `retention-scriptwriting`.
- Rendering or sync errors: `video-quality-review`.

## Inputs

- `research/ledger.md` and `research/sources.md`, or a script / list of claims.
- The niche (news, science, history, tech, maths) to set the bar.
- Publication date target (for freshness checks).
If only a script exists, first extract claims into a ledger (one atomic claim per row).

## Workflow

1. **Triage.** Mark each claim: `load-bearing` (the story breaks without it), `supporting`, `colour`.
   Load-bearing and every number/quote get the full check; colour claims get a quick check or a cut.
2. **Lateral reading on each source.** Leave the page. Search who publishes it, who funds it, what others
   say about it, and its corrections record. Spend ≤ 3 minutes per source. Record a one-line source verdict.
3. **Trace upstream.** For each claim follow the citation chain to the origin (paper, dataset, statement,
   document). Note every hop. If the origin cannot be found, the claim's best confidence is `medium`.
4. **Check the claim against the origin.** Does the origin say exactly this, with the same scope, units,
   population, date and certainty? Common drift: "may" → "does", "in mice" → "in people", "up to" →
   "on average", a region → the world.
5. **Quotes.** Find the original text, recording or transcript. Verify words, speaker, date, venue and
   surrounding context (does the next sentence change the meaning?). Misattributed or unverifiable →
   do not use as a quote; paraphrase with attribution only if the idea is verified elsewhere.
6. **Numbers.** Run the sanity checks in Method. Recompute any derived figure yourself and show the arithmetic.
7. **Independence.** Two sources are independent only if neither derives from the other and they do not
   share one upstream origin. Five articles quoting one press release = one source.
8. **Verdicts.** Assign each claim a verdict (Method) and a script instruction: state, qualify, attribute,
   label, or cut. Update `status` in the ledger.
9. **Report.** Write `review/verification.md` from `templates/verification-report.md`. Run
   `python3 scripts/ledger_check.py research/ledger.md` to catch structural gaps (missing URLs, dates,
   quotes, unresolved load-bearing rows).
10. **Gate.** Show the creator the cut list and qualified claims: "These N claims change or go. OK?"
    Record the decision.

## Method

### Verdict scale

| Verdict | Meaning | Script instruction |
|---|---|---|
| Verified | origin found; matches in scope, units, date | state as fact |
| Verified with qualification | true only with a scope/date/condition | state with the qualifier on screen or in VO |
| Attributed | credible source claims it, not independently confirmed | "According to <source>, ..." |
| Disputed | credible sources disagree | present both sides, or cut |
| Unverified | origin not found | cut, or label clearly as unconfirmed |
| False | origin contradicts it | cut; optionally debunk it as a misconception |

### Number sanity checks

| Check | Question |
|---|---|
| Unit | Is it kg or lb, km or miles, per year or per day, nominal or inflation-adjusted? |
| Scale | Million vs billion; per capita vs total; percent vs percentage points. |
| Base rate | "Doubles the risk": from what to what? Report absolute numbers too. |
| Denominator | Of whom? Sample size? Survey or census? |
| Date | When was it measured? Is there a newer release? |
| Plausibility | Fermi estimate: is it within 10× of a rough calculation? If not, re-check. |
| Rounding | Do parts add to the whole? Does the on-screen chart match the VO number? |
| Comparison | Same definition, method and year on both sides of a comparison? |

### Quote verification steps

1. Search the exact phrase in quotes plus the speaker's name.
2. Find the earliest appearance; compare to later ones for drift.
3. Locate the primary record (transcript, video timestamp, book page, official text).
4. Read 2 paragraphs before and after. Record context in the report.
5. Quotes attributed to famous figures with no primary record are treated as unverified.

### News rules

Full rules: `references/news-rules.md`. Core:
- Two independent credible sources for any reported fact; one primary document can stand alone.
- Label every on-screen claim: **Confirmed** (official record or multiple independent confirmations),
  **Reported** (credible outlet, not yet confirmed), **Analysis** (our interpretation or expert opinion,
  named).
- Timestamp the video: "As of <date, time, timezone>". Re-check fast-moving claims within 6 hours of upload.
- Casualty figures, attributions of blame and identities of suspects: official or multiple independent
  sources only, attributed on screen.
- Images and video: verify origin (reverse image search, earliest upload, location and date cues) before use.

### Red flags (slow down)

- Only one source, or all sources trace to one origin.
- A precise number with no method or date.
- Emotional or partisan wording in the source.
- The claim is "too good" for the story.
- A screenshot instead of a link.
- Anniversary/AI-generated imagery presented as current.

## Quality checklist

- [ ] Every load-bearing claim has a verdict and a script instruction.
- [ ] Every quote checked against a primary record with context noted.
- [ ] Every number passed the sanity table; derived numbers recomputed with arithmetic shown.
- [ ] Independence checked: no "two sources" that share one origin.
- [ ] News: every claim labelled confirmed / reported / analysis; "as of" timestamp set.
- [ ] `ledger_check.py` shows no blocking issues.
- [ ] Cut list approved by the creator.

## Common mistakes

- Counting syndicated copies as independent confirmation.
- Verifying that a source exists instead of verifying what it says.
- Checking the claim but not its scope (country, year, population).
- Fixing the ledger but not the script and the on-screen text.
- Treating "no evidence against" as "verified".

## Troubleshooting

| Symptom | Fix |
|---|---|
| Origin paywalled | Use abstract, author preprint, library copy; cap confidence at medium and say so. |
| Two primary sources disagree | Check definitions and dates first; often both are right about different things. Present the difference. |
| Quote has no primary record | Do not use as a quote. |
| Creator insists on an unverified claim | Offer attribution or a clear "unconfirmed" label; never state it as fact. |
| Story collapses after cuts | Return to `story-architecture` with the verified facts; the honest story is usually more interesting. |

## Works with

Receives from `deep-topic-research` (ledger) and `retention-scriptwriting` (script claims). Hands off to
`story-architecture` (verified facts, debunked misconceptions) and `video-quality-review` (final fact gate).
`global-news-playbook` relies on its news rules. `youtube-publishing-kit` lists sources in the description.
