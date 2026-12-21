# domainhack

[![PyPI](https://img.shields.io/pypi/v/domainhack)](https://pypi.org/project/domainhack/)
[![Python](https://img.shields.io/pypi/pyversions/domainhack)](https://pypi.org/project/domainhack/)
[![CI](https://github.com/PabloAlaniz/find-amazing-domains/actions/workflows/lint-typecheck-test.yml/badge.svg)](https://github.com/PabloAlaniz/find-amazing-domains/actions/workflows/lint-typecheck-test.yml)
[![Coverage](https://codecov.io/gh/PabloAlaniz/find-amazing-domains/graph/badge.svg)](https://codecov.io/gh/PabloAlaniz/find-amazing-domains)
[![Docs](https://img.shields.io/badge/docs-pabloalaniz.github.io-teal)](https://pabloalaniz.github.io/find-amazing-domains/)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](https://github.com/PabloAlaniz/find-amazing-domains/blob/main/LICENSE)

**Find domain hacks hiding in real words, and check them live against the registries.**

Some words have a secret: they end in a top-level domain. The Spanish word *plato* (plate) becomes `pla.to`. *Grato* (pleasant) becomes `gra.to`. *Gusto* becomes `gus.to`. domainhack finds those words, asks the registry whether each domain is really free, and tells you what to register.

![domainhack demo: filter a word list for .to hacks, then find a domain for a name](https://raw.githubusercontent.com/PabloAlaniz/find-amazing-domains/main/docs/demo.gif)

**[Documentation](https://pabloalaniz.github.io/find-amazing-domains/)** · **[Browse this week's available hacks](https://pabloalaniz.github.io/find-amazing-domains/browse/)** · **[Changelog](https://github.com/PabloAlaniz/find-amazing-domains/blob/main/CHANGELOG.md)**

## Install

```bash
pipx install domainhack                   # or: pip install domainhack
uvx domainhack name myname                # run without installing
brew install pabloalaniz/tap/domainhack   # Homebrew (macOS, Linux)
```

Python 3.13 or newer. No API keys, no accounts, no captchas: domainhack talks to the registries directly.

## Quick start

```bash
# Find a domain for a name: exact matches, hacks that spell it, a ranked recommendation
domainhack name sumanda

# Which words in a list form .to or .io hacks? (offline, no queries)
domainhack --tld to,io filter words.txt

# ...and which of those are free right now
domainhack --tld to,io check --file words.txt --limit 50

# Short pronounceable names: baba.to, babe.to, ...
domainhack --tld to check --pattern CVCV --limit 500

# Follow names you care about and hear only when something changes
domainhack watch add sumanda.com pla.to && domainhack watch run

# Which TLDs can be checked, and how (offline)
domainhack tlds
```

```
$ domainhack name sumanda
Exact name
  sumanda.com  taken      since 2015-11-12, expires 2026-11-12, registrar Nikko Reg LLP, parked: domainrecover
  sumanda.io   available  DNS: not delegated
Domain hacks
  sumandastud.io     available    sumanda studio: a creative or production studio
Recommendation
  1.  sumanda.ai   exact name, strong TLD .ai
  - sumanda.com is taken (expires 2026-11-12); parked at domainrecover: may be purchasable from the owner
```

"Available" means *not registered*. Premium or reserved names can still show as available, so confirm with a registrar before you buy.

## Why domainhack

- **It asks the registry, not a reseller.** Every generic TLD over RDAP, and 170 of the 248 country-code TLDs over RDAP or WHOIS, each verified live. [Supported TLDs](https://pabloalaniz.github.io/find-amazing-domains/tlds/)
- **It knows when "available" lies.** A public-DNS cross-check flags names the registry calls free that already have nameservers.
- **It tells you about taken names.** Registration and expiry dates, registrar, parking or aftermarket service, a `_for-sale` DNS record, and whether the name is about to drop.
- **It handles the hard cases.** Second-level suffixes (`com.ar`, `co.uk`), IDNs (`ñandú.de`), per-TLD label rules, a cache that knows how fast each result goes stale, and CSV, JSON Lines, markdown and JSON output.
- **It is polite to registries.** One request at a time per registry host, adaptive backoff, `Retry-After`, and a circuit breaker for hosts that stop answering. [Rate limits and etiquette](https://pabloalaniz.github.io/find-amazing-domains/etiquette/)
- **It works from an AI agent.** An MCP server gives Claude, Cursor and other clients the same checks.

How it compares with domaingrep, tldx, DomainHacks.info, domain-check and domh: [comparison](https://pabloalaniz.github.io/find-amazing-domains/compare/).

## Use it from an AI agent (MCP)

```bash
claude mcp add domainhack -- uvx --from "domainhack[mcp]" domainhack-mcp   # Claude Code
```

For Claude Desktop, Cursor and other clients, and for the six tools the server exposes, see the [MCP guide](https://pabloalaniz.github.io/find-amazing-domains/mcp/). There is also a [Claude Code skill](https://github.com/PabloAlaniz/find-amazing-domains/tree/main/skills/domainhack) that drives the CLI.

## Documentation

| | |
|---|---|
| [Find a domain for a name](https://pabloalaniz.github.io/find-amazing-domains/name/) | `domainhack name`: exact names, hacks, brand variants, prices, handles, the recommendation |
| [Search word lists and patterns](https://pabloalaniz.github.io/find-amazing-domains/search/) | `filter` and `check`: word lists, brute force, patterns, ordering and limits |
| [Watch names](https://pabloalaniz.github.io/find-amazing-domains/watch/) | `domainhack watch`: get told when a name becomes available or starts dropping |
| [How checks work](https://pabloalaniz.github.io/find-amazing-domains/checking/) | DNS confirmation, parallel checks, caching, zone snapshots, IDNs |
| [Output and exit codes](https://pabloalaniz.github.io/find-amazing-domains/output/) | CSV and JSON Lines columns, exit statuses |
| [Configuration file](https://pabloalaniz.github.io/find-amazing-domains/configuration/) | `domainhack.toml`: run options, your own presets and defaults |
| [Weekly report](https://pabloalaniz.github.io/find-amazing-domains/browse/) | Every Tuesday, ~5,000 common English and Spanish words checked against every supported TLD |

## Contributing

Bug reports, new TLDs and WHOIS pattern fixes are welcome. [CONTRIBUTING.md](https://github.com/PabloAlaniz/find-amazing-domains/blob/main/CONTRIBUTING.md) covers the setup and a step-by-step guide to adding a TLD. To report a vulnerability privately, see [SECURITY.md](https://github.com/PabloAlaniz/find-amazing-domains/blob/main/SECURITY.md). Everyone taking part is expected to follow the [Code of Conduct](https://github.com/PabloAlaniz/find-amazing-domains/blob/main/CODE_OF_CONDUCT.md).

## License

[MIT](https://github.com/PabloAlaniz/find-amazing-domains/blob/main/LICENSE)
