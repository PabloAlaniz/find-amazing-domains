# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- .dk (whois.punktum.dk) and .do (whois.nic.do) can be checked over WHOIS;
  both were unavailable before.
- `domainhack zones import|list|remove`: zone snapshots. Names in a registry's
  imported zone file are reported as taken without a query; names that are
  not in it are still checked live. Used for 7 days; `--no-zones` turns them
  off.
- MCP tools `check_pattern` (names fitting a pattern, at most 100 per call)
  and `watch_domains` (add, remove, list, run on the CLI's watchlist).
- A Claude Code skill, `skills/domainhack/SKILL.md`.
- Documentation site: a "Browse available hacks" page that searches the
  latest weekly report by word, TLD, language and length, from the new
  `reports/available.json`.
- `domainhack watch add|remove|list|run`: keep a watchlist and report what
  changed since the last run (became available, dropping, registered,
  restored, expiry date moved, parking changed). `--format json`, and
  `--exit-code` to exit 3 on a change. The watchlist is a JSON file under
  `$XDG_DATA_HOME/domainhack/` (`--watchlist`, `$DOMAINHACK_WATCHLIST`).
- Reference prices in the `name` report and the MCP tool: available names
  show their TLD's yearly registration and renewal price from a bundled, dated
  snapshot of a public registrar price list (`data/tld_prices.json`, refreshed
  with `tools/refresh_prices.py`), and the cheaper of two equally good names
  is recommended first. `--no-prices` hides them.
- `name --handles` (MCP: `handles: true`): whether the name is taken on
  GitHub, npm and PyPI. Information only.
- The DNS cross-check reads the `_for-sale` TXT record of delegated names:
  `check --show-taken` and the `name` report say when a holder lists a name
  for sale, and CSV and JSON Lines gain a `for_sale` column, appended at the end.
- Weekly report: a "Changes since" section (newly available, registered by
  someone, newly dropping) and an Atom feed, `reports/feed.xml`, on the
  `reports` branch.
- Pattern mode: `check --pattern CVCV` checks the names a pattern matches
  (`C` consonant, `V` vowel, `L` letter, `D` digit; lowercase letters, digits
  and hyphens are literal), with the same estimate, `--limit`, `--dry-run`
  and `--yes` threshold as range mode.
- `check --order frequency` with `--frequency-list FILE` (repeatable): the
  most common words are checked first; words in no list follow in `score`
  order. Passing `--frequency-list` alone picks this order.
- `name --prefix get,try` and `--suffix hq,labs`: your own words for brand
  variants (at most 10 of each) instead of the default lists. The MCP tool
  `find_domain_for_name` takes them as `prefixes` and `suffixes`.
- Subdomain hacks in `name`: when the name ends in a TLD, hacks that move
  part of it to a subdomain are checked too (`delicious` -> `del.icio.us`,
  registering `icio.us`). On by default; `--no-subdomain-hacks` (MCP:
  `subdomain_hacks: false`) leaves them out.
- Configuration file (`--config FILE`, `$DOMAINHACK_CONFIG`,
  `./domainhack.toml` or `$XDG_CONFIG_HOME/domainhack/config.toml`;
  `--no-config` ignores it): `[run]` defaults (`delay`, `parallel`,
  `contact`, `cache_path`), your own `[presets]` for `name --tlds`, `[name]`
  defaults (`tlds`, `prefixes`, `suffixes`) and `[check] frequency_list`.
  `domainhack-mcp` reads it too. Python 3.10 gains a dependency on `tomli`.
- Homebrew formula: `brew install pabloalaniz/tap/domainhack`
  (https://github.com/PabloAlaniz/homebrew-tap).
- MCP server (`domainhack-mcp`, extra `mcp`): `find_domain_for_name`,
  `check_domains`, `find_hacks_for_words` and `list_tlds` as Model Context
  Protocol tools over stdio, so Claude, Cursor or any MCP client can find a
  domain while naming a project. It takes the run options the CLI shares
  (`--delay`, `--parallel`, `--no-cache`, `--cache-path`, `--contact`).
- `name_cmd.find_name` returns the brand report as data; `cmd_name` renders it.
  `brand_report_render.report_to_dict` and `json_writer.result_record` expose
  the JSON shapes the CLI prints.
- Documentation site at https://pabloalaniz.github.io/find-amazing-domains/.
- Weekly report: a workflow checks the bundled common-word lists
  (`data/wordlists/`, 5,086 distinct English and Spanish words derived from wordfreq)
  against every checkable TLD and publishes the available, dropping and
  DNS-conflicting hacks in `reports/latest.md` on the `reports` branch. `tools/weekly_report.py`
  renders it from `check --format json` output.

### Changed
- Python 3.13 or newer is required (it was 3.10). CI tests 3.13, 3.14 and
  3.15, and, without blocking, the 3.16 pre-release and the free-threaded
  3.14 build.
- An RDAP 403 now counts as a failure for the per-host circuit breaker
  (still without a retry or a slow-down), so a registry that refuses every
  request is skipped like one that does not answer, instead of being queried
  for each of its domains.

### Fixed
- A registry host that stopped answering could hold a worker for the whole
  run (#18). After a failed half-open trial the circuit breaker now waits a
  full cooldown counted from the failure (it used to count from the start of
  the trial, which a slow trial outlasted, so every later domain probed the
  host again with the full retry schedule). The trial is now a single
  request; after 3 failed trials in a row the host is skipped for the rest of
  the run; and a check is no longer retried once its host is slowed down to
  an interval of at least `--timeout`.

### Removed
- Support for Python 3.10, 3.11 and 3.12. 3.10 is past end of life;
  on 3.11 or 3.12, domainhack 0.2.x keeps working.

## [0.2.0] - 2026-10-31

First release on PyPI: `pipx install domainhack`.

### Added
- 76 more country-code TLDs can be checked (ccTLD coverage 94 -> 170 of 248):
  RDAP for af, ag, aw, ci, ga, gi, ki, kn, kz, mr, mz, pr, sb, sc, sy, td,
  tl, us, vc, vu and WHOIS for ax, bf, bg, bi, bj, by, cl, cn, dz, ee, eu,
  ge, gf, gh, gl, gn, hk, hr, hu, ie, ir, je, jp, kw, ls, lt, lu, lv, mc, md,
  mk, mm, mn, mo, mq, my, nc, nz, pk, qa, rs, ru, sa, se, sk, sl, sm, su, sx,
  tc, tg, tm, tn, tr, ug, ve. Each was verified live with domainhack's own
  clients (a registered and a random name), and the real WHOIS replies are
  kept as test fixtures.
- `domainhack tlds`: which TLDs can be checked, how (RDAP/WHOIS, host,
  verification date) and why not; `--unsupported`, `--all`, `--json`. Offline.
- TLDs that cannot be checked now say why and where to check them by hand
  (e.g. `.es`: automated lookups are for accredited users; `.ro`: the
  registry's terms of use do not cover automated lookups), in warnings and in
  the `name` report.

### Changed
- RDAP overrides, the RDAP denylist and the WHOIS server tables moved from
  code to `data/registry_sources.json`, validated on load.

- `domainhack name NAME`: find a domain for a name in one command. It checks
  the exact name under a set of TLDs (`--tlds` mixes presets `startup`,
  `latam`, `classic`, `all-supported` and raw suffixes; default `startup`).
  It also checks domain hacks: the name split at a TLD it ends with
  (`pla.to`), or the name plus a curated word (`sumandastud.io`). With
  `--variants` it checks brand variants (get-/use-/try-/hola-/my-,
  -hq/-app/-labs/-studio) under `.com` and the top 3 other TLDs.
- The `name` report has sections for exact names, hacks, available variants,
  taken names with details, names it could not verify (each with its reason)
  and DNS conflicts. It ends with a ranked recommendation. `--format
  text|markdown|json`; `--output` saves the raw results as CSV/JSON Lines;
  `--confirm-dns/--no-confirm-dns` controls the DNS cross-check.
- Details for taken names: RDAP registration date, sponsoring registrar (vCard
  `fn`, else the entity handle) and nameservers; WHOIS creation dates in ISO
  form and `Name Server:`/`nserver:` hosts (best effort). Malformed parts are
  ignored and never turn a taken name into an error.
- Parking detection: `domain/parking.py` maps nameservers to the parking or
  aftermarket service behind them (`domainrecover`, `sedo`, `parkingcrew`,
  `bodis`, `afternic`, `dan.com`, `hugedomains`, `godaddy-parked`,
  `namebright`...). `--show-taken` prints
  `TAKEN: sumanda.com (since 2015-11-12, expires 2026-11-12, parked: domainrecover)`,
  showing only the known parts.
- CSV and JSON Lines gain `registered_at`, `registrar`, `nameservers`,
  `parked_hint`, `dns_nameservers` and `dns_conflict`, appended at the end.
- The result cache stores registration date, registrar, nameservers and parking
  hint (schema version 2; older cache files are upgraded in place). DNS
  evidence is never cached.
- Second-level suffixes such as `com.ar`, `com.mx`, `com.br`, `co.uk`, `com.co`
  and `com.pe`: `--tld com.ar` works, and every label is validated. Words match
  by plain concatenation (`fotocomar` -> `foto.com.ar`). Each suffix is routed
  to the registry of its top-level domain (`com.ar` -> `rdap.nic.ar`,
  `com.mx` -> `whois.mx`), and the query names the whole domain. `.com.ar`/
  `.net.ar`/`.org.ar` follow NIC Argentina's rules: at most 50 characters,
  with `ñ` and accents accepted.
- Bundled TLD knowledge: a snapshot of IANA's TLD list
  (`data/iana_tlds.txt`) and a curated list of common second-level suffixes,
  Latin America first (`data/second_level.json`, checked against the Public
  Suffix List). `IanaTldList` answers `is_known()` and `suffixes_of()`
  (`plato` -> `to`). The lists are snapshot-only and need no network.
- `check --confirm-dns` looks up each available or taken name in public DNS
  (NS and A/AAAA, with dnspython) as results stream in. A name the registry
  calls available but that has NS records prints as `AVAILABLE? x.io --
  registry says free but DNS has NS records`, and the summary counts these
  names. DNS failures never stop the run. New dependency: `dnspython`.
- The final summary names every registry that failed, e.g. `warning: registry
  for .com.ar did not respond (3 errors); re-run later`, so an unreachable
  registry is never silent.

- Parallel checks across registry hosts: `check --parallel N` (default 4)
  checks up to N hosts at once, never more than one request in flight per
  host. TLDs that share a host (`.io`/`.sh`/`.ac`/`.me`) share its lane, so
  per-host pacing, adaptive slow-down and the circuit breaker work as before.
  A slow or hung host no longer stalls the other TLDs. `--parallel 1` keeps
  the old one-at-a-time behaviour.
- `--keep-order` prints and saves parallel results in check order.

- Registration details for taken names: RDAP `status` values and the
  `expiration` event (WHOIS: EPP status codes and ISO expiry dates, best
  effort). Malformed parts are ignored and never turn a taken name into an error.
- "Dropping" names (redemption period or pending delete) print as
  `TAKEN (dropping: pending delete, expires 2026-11-02): x.to` with
  `--show-taken`, or alone with the new `--show-dropping`. The summary counts them.
- CSV and JSON Lines output gain `statuses` and `expires_at` columns, appended
  at the end so existing column positions are unchanged.
- `--cache-ttl-available HOURS` (default 24).

- `check --output FILE` with `--format {csv,json}` (CSV or JSON Lines), inferred
  from the `.csv` / `.json` / `.jsonl` extension. Results also go to the console.
- Multi-TLD support: `--tld` accepts a comma-separated list (`to,io,in`). A TLD
  router sends each domain to the registrar for its TLD and skips unsupported
  TLDs with a warning.
- tqdm progress bar for `check` on stderr, hidden automatically when stderr is not
  a TTY. `--no-progress` turns it off.
- SQLite result cache for AVAILABLE/TAKEN results, on by default. ERROR results are
  never cached. Options: `--no-cache`, `--cache-ttl HOURS`, `--cache-ttl-available
  HOURS` and `--cache-path`.
- RDAP and WHOIS registrar adapters with a per-TLD catalog. Lookups try RDAP first
  (IANA bootstrap plus overrides), then fall back to port-43 WHOIS with per-TLD
  "not found" patterns. Requests are paced per host.
- The IANA RDAP bootstrap ships as package data, so routing works offline and
  gives the same result as a live lookup. A failed refresh falls back to the
  bundled snapshot.
- Per-host circuit breaker. After 3 consecutive failures, domains for that host
  are skipped until a 60 s cooldown passes. WHOIS servers can set a minimum query
  interval (whois.nic.it: 4 s).
- Domain label validation: LDH syntax, length, hyphen rules and per-TLD rules.
  IDN support converts names with IDNA2008, and the console shows both the
  Unicode and the A-label form. Invalid candidates are skipped and counted.
- Documented exit codes: 0 ok, 1 some checks errored or the run failed, 2 usage
  error, 130 interrupted. Ctrl-C keeps partial output.
- Errors print as one line without a traceback. Results go to stdout; warnings,
  errors and the summary go to stderr.
- `--encoding` for word lists, and `--contact EMAIL` (or `$DOMAINHACK_CONTACT`) to
  send a `From` header with RDAP requests.
- `domainhack --version` and `python -m domainhack`.
- PEP 561 `py.typed` marker, full project metadata, and this changelog.
- CI runs on Python 3.10 to 3.14, with pre-commit lint and type-check, a coverage
  floor, a wheel build smoke test, a weekly live-registry check and Dependabot.
- Best candidates are checked first. `check --order {score,alpha,input}` sets the
  order; the default in word-list mode is `score`: shortest SLD, then shortest full
  word, then alphabetical (deterministic). Range mode keeps its lazy shortest-first
  generation. A `Scorer` hook in `RankCandidatesUseCase` leaves room for
  frequency-based ranking.
- `check --limit N` checks at most N domains per TLD, after ordering. The progress
  total and `--dry-run` reflect it. Sorted word lists now get an exact progress
  total.
- Brute-force guardrail. A `--range-max` run first prints its estimated query count
  and minimum duration per host. Runs over 10,000 queries exit with status 2 unless
  `--yes` is given. `--dry-run` is exempt.
- Adaptive per-host throttling (RFC 7480 §5.5). A 429, 503, timeout or WHOIS
  rate-limit reply doubles the host's interval (cap 60 s); each real answer shrinks
  it by 10% back toward `--delay`. Every wait gets ±20% jitter.

### Changed

- With the default `--parallel 4`, results print and are saved in completion
  order rather than check order (pass `--keep-order` or `--parallel 1` for
  the old order). Cache lookups and writes happen on the main thread, before
  dispatch, so cache hits never wait behind a slow host. An unexpected
  exception inside one check is reported as an ERROR for that domain instead
  of ending the run. The brute-force estimate notes how many hosts run in
  parallel.
- Split cache TTLs instead of one 7-day TTL: available names 24 h, dropping names
  24 h, taken names until their expiration date (at most 90 days; 30 days when
  unknown). `--cache-ttl HOURS` now caps all of them and has no default. The
  cache stores statuses and expiration; older cache files are migrated in place
  (`ALTER TABLE ADD COLUMN`, `PRAGMA user_version = 1`).
- The cache commits in batches (every 25 rows or 10 s, and on close) instead of
  once per row.
- Honest User-Agent:
  `domainhack/<version> (+https://github.com/PabloAlaniz/find-amazing-domains)`.
  It is built from `domainhack.__version__`, which is the single source of the
  version.
- `.to` domains are checked through the official Tonic RDAP endpoint.
- The ruff and mypy versions are pinned in the `dev` extra and match
  `.pre-commit-config.yaml`.
- RDAP retries a 429 (with or without `Retry-After`), a 5xx, a timeout or a dropped
  connection up to 2 times. Without `Retry-After` it waits a full-jitter
  exponential backoff (`random(0, min(30, 2·2^n))` s). `Retry-After` defers the
  whole host, including other TLDs that share it. WHOIS retries a timeout or a
  rate-limited reply once at most.
- A check counts once for the circuit breaker and slows its host down at most once,
  however many retries it makes.

### Removed

- `TonicRegistrarClient`, which used the tonic.to web form with a browser-like
  User-Agent (replaced by Tonic's official RDAP service), and the unused
  `beautifulsoup4` dependency.

## [0.1.0]

The version in the initial commit. It was never tagged or published.

### Added

- Initial release: `filter` finds words that end in a TLD, and `check` tests
  domain availability from a word list or a generated letter range.

[Unreleased]: https://github.com/PabloAlaniz/find-amazing-domains/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/PabloAlaniz/find-amazing-domains/compare/4af9a40...v0.2.0
[0.1.0]: https://github.com/PabloAlaniz/find-amazing-domains/commit/4af9a40
