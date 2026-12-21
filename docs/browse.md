# Browse available domain hacks

Every Tuesday a workflow checks about 5,000 common English and Spanish words against every
TLD domainhack can query. This page lets you search what it found: the hacks that were
**available** at the registry that day, and the registered ones that are **dropping**
(in redemption or pending delete, so they may be free soon).

<div id="hack-browser" markdown="0"
     data-source="https://raw.githubusercontent.com/PabloAlaniz/find-amazing-domains/reports/reports/available.json">
  <noscript>This page needs JavaScript. The same data is in the
  <a href="https://github.com/PabloAlaniz/find-amazing-domains/blob/reports/reports/latest.md">weekly report</a>.</noscript>
</div>

"Available" means the registry reported no registration when asked. Someone may have
registered the name since, premium and reserved names can still show as available, and
several country-code registries only accept local residents or companies. Check a name
yourself before you count on it:

```bash
uvx domainhack name plato
```

## The weekly report

Every Tuesday a [workflow](https://github.com/PabloAlaniz/find-amazing-domains/blob/main/.github/workflows/weekly-report.yml)
checks the 5,086 distinct common English and Spanish words in
[`data/wordlists/`](https://github.com/PabloAlaniz/find-amazing-domains/tree/main/data/wordlists)
against every TLD domainhack can query, and publishes
[`reports/latest.md`](https://github.com/PabloAlaniz/find-amazing-domains/blob/reports/reports/latest.md):

- the hacks that are available right now;
- the registered ones in redemption or pending delete, which may be free soon;
- the names a registry calls available while DNS still delegates them;
- a per-TLD breakdown;
- what changed since the week before: hacks that became available, were registered, or started dropping.

An [Atom feed](https://raw.githubusercontent.com/PabloAlaniz/find-amazing-domains/reports/reports/feed.xml)
has one entry per report, and dated copies stay in the
[`reports` branch](https://github.com/PabloAlaniz/find-amazing-domains/tree/reports/reports).
The run uses the default pacing (one request per registry host at a time, one second apart)
and keeps its result cache between runs, so taken names are not asked about again before they
could have expired.
