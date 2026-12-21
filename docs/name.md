# Find a domain for a name

You have a name and want a domain for it. One command checks the exact name under a set of TLDs, looks for domain hacks that spell it, optionally tries brand variants, and recommends what to register:

```bash
domainhack name sumanda
domainhack name sumanda --tlds startup,latam --variants --format markdown --output sumanda.csv
```

```
Domains for 'sumanda'
TLDs: com, app, io, ai, co, dev, so, xyz

Exact name
  sumanda.com  taken      since 2015-11-12, expires 2026-11-12, registrar Nikko Reg LLP, parked: domainrecover
  sumanda.app  available  DNS: not delegated
  sumanda.io   available  DNS: not delegated
  ...

Domain hacks
  no TLD is a suffix of 'sumanda'
  sumanda.studio     available    sumanda studio: a creative or production studio -- DNS: not delegated
  sumandastud.io     available    sumanda studio: a creative or production studio -- DNS: not delegated
  sumandarad.io      available    sumanda radio: a radio show or podcast -- DNS: not delegated
  sumandagam.es      unsupported  sumanda games: games -- no registrar supports .es (restricted: ...)
  ...

Recommendation
  1.  sumanda.ai   exact name, strong TLD .ai
  ...
  - sumanda.com is taken (expires 2026-11-12); parked at domainrecover: may be purchasable from the owner
```

## What it checks

- **Exact name** under every TLD of `--tlds`. It takes presets and TLDs, mixed: `--tlds startup,com.ar,la`. The presets are `startup` (the default: com, app, io, ai, co, dev, so, xyz), `latam` (com.ar, ar, com.mx, mx, com.co, co, com.br, cl, pe), `classic` (com, net, org) and `all-supported` (every TLD the tool can [check](tlds.md)). A TLD the tool cannot check (e.g. `.es`, whose registry only serves accredited users) is reported as unsupported, with the reason.
- **Domain hacks**: the name split at a TLD it ends with (`plato` -> `pla.to`), and the name plus a curated word ending in a TLD (`sumanda` + studio -> `sumandastud.io`, or `sumanda.studio` where the word is itself a TLD). The words and their meanings live in `src/domainhack/data/hack_words.json`. When the name ends in no TLD, the report says so. When it does, hacks that move part of the name to a subdomain are checked too: `delicious` -> `del.icio.us`, where the name to register is `icio.us`. `--no-subdomain-hacks` leaves them out.
- **Brand variants** (`--variants`): `get`/`use`/`try`/`hola`/`my` + name and name + `hq`/`app`/`labs`/`studio`. They are checked under `.com` and the first 3 other requested TLDs only, so there are at most 36 of them. `--prefix get,try` and `--suffix hq,labs` use your own words instead (at most 10 of each). On their own they add only the words you give; with `--variants` the side you did not name keeps its default list.
- **Reference prices**: available names show what their TLD costs a year (`$28.12/yr, renews $51.50`) when the bundled price list has it. The list is a dated snapshot of one registrar's public prices for an ordinary name, not a quote: premium and reserved names cost more. The report names its source and date. `--no-prices` hides them.
- **Handles** (`--handles`): whether the name is taken as a GitHub user or organization, an npm package and a PyPI project, with one request to each. "Not found" means nothing answers to that name today; services also reserve names and refuse look-alikes. Anything a service does not answer clearly is reported as "could not check".

## The report

The report lists the exact names by TLD, the hacks, the available variants and the taken names. Taken names come with their details (registration and expiry dates, parking service, dropping status). It also names everything it could not verify (registry error or unreachable, no registrar for the TLD) and every DNS conflict (the registry says available, but DNS has nameservers). `--format` picks `text` (default), `markdown` (to share) or `json`. `--output FILE` also saves the raw results as CSV or JSON Lines, like `check`.

## The recommendation

The recommendation ranks available names only:

- an exact name under `.com`;
- then an exact name under `.app`/`.io`/`.ai`/`.co`;
- then an exact name under another TLD;
- then a `.com` variant;
- then a hack that spells the name;
- then other variants;
- then hacks with an extra word or with a subdomain.

Shorter names win within a tier, and between two names of the same tier and length the one with the cheaper TLD comes first. Handles never change the ranking. Taken, dropping, DNS-conflict and unverifiable names are never recommended.

## Options shared with `check`

`--confirm-dns` / `--no-confirm-dns` turns the [DNS cross-check](checking.md#dns-confirmation) on or off (on by default when a resolver is available). The registry check uses the same options as `check`: `--delay`, `--parallel`, `--no-cache`, `--cache-*`, `--contact` and `--no-progress`. The exit status follows `check`: it is 1 when some check ended in an error, and the report is still printed.

Your own presets and defaults for `--tlds`, `--prefix` and `--suffix` can live in the
[configuration file](configuration.md).
