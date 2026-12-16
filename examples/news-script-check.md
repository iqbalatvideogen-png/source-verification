# Worked example: fact-checking a news explainer script

All names, numbers and outlets below are fictional, invented to show the method.

## User request

> Here's my script for a 7-minute news explainer on the port strike in Elmhaven. Fact-check it before I
> record. It goes up tomorrow.

## Script excerpt (as submitted)

> [B01] Elmhaven's port handles a third of the country's container traffic. [B02] On Monday, 12,000 dock
> workers walked out. [B03] The port authority's chief said, "We will never negotiate under threat."
> [B04] Shipping costs have already doubled. [B05] Experts say the strike could cost the economy billions.

## Extracted claims and verdicts

| id | Claim | Weight | Origin traced | Independent sources | Verdict | Script instruction | News label |
|---|---|---|---|---|---|---|---|
| C01 | Port handles one third of national container traffic | load-bearing | 3 articles → all cite one trade-group report → report's table shows 31 % for an earlier year | 1 (one origin) | Verified with qualification | "about 31 % of container traffic in <year of the report>" | Confirmed (report) |
| C02 | 12,000 workers walked out on Monday | load-bearing | union statement says 12,000; port authority says "about 8,000"; wire report quotes both | 2 parties, conflicting | Disputed | "The union says 12,000; the port authority puts it at about 8,000." | Claimed |
| C03 | Chief: "We will never negotiate under threat." | supporting | social posts only; press-conference recording found: actual words "We won't negotiate while the gates are blocked." | 1 primary record | False (as quoted) | use the recorded wording with timestamp | Confirmed (recording) |
| C04 | Shipping costs have doubled | load-bearing | one blog chart, no method; freight index shows +38 % week on week on one route | 1 primary index | False (as stated) | "On the <route> index, spot rates rose 38 % in a week." | Confirmed (index, as of date) |
| C05 | Could cost the economy billions | supporting | an op-ed; no model or method cited | 0 | Unverified | cut, or attribute to a named economist with method | Analysis |

## Number checks shown in the report

- C01: report value 31 % for an earlier year. Script said "a third" (33 %). Acceptable rounding only if the
  year is stated; the newer year is not published yet. Qualify with the year.
- C04: "doubled" = +100 %. Source shows +38 % on one route. Scope (one route) and size both drift. Rewrite.

## ledger_check.py output (excerpt)

```
[BLOCK] C04: verified on a tier-4 (context-only) source   <- the blog-chart row had been marked verified
[BLOCK] C02: news: verified without a tier-1 source or 2 independent domains
```

## Gate message to the creator

> 5 claims checked: 1 verified with qualification, 1 disputed, 2 false as written, 1 unverified.
> Changes: B01 add the year, B02 show both counts, B03 use the recorded quote, B04 use the index figure,
> B05 cut or attribute. Add "As of <date time timezone>" in the opening lower third. OK to apply?
