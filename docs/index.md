# domainhack

[![PyPI](https://img.shields.io/pypi/v/domainhack)](https://pypi.org/project/domainhack/)
[![Python](https://img.shields.io/pypi/pyversions/domainhack)](https://pypi.org/project/domainhack/)
[![CI](https://github.com/PabloAlaniz/find-amazing-domains/actions/workflows/lint-typecheck-test.yml/badge.svg)](https://github.com/PabloAlaniz/find-amazing-domains/actions/workflows/lint-typecheck-test.yml)
[![Coverage](https://codecov.io/gh/PabloAlaniz/find-amazing-domains/graph/badge.svg)](https://codecov.io/gh/PabloAlaniz/find-amazing-domains)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](https://github.com/PabloAlaniz/find-amazing-domains/blob/main/LICENSE)

**Find domain hacks hiding in real words, and check them live against the registries.**

Some words have a secret: they end in a top-level domain. The Spanish word *plato* (plate) becomes `pla.to`. *Abasto* (supply) becomes `abas.to`. *Grato* (pleasant) becomes `gra.to`. domainhack finds those words, asks the registry whether each domain is really free, and tells you what to register.

![domainhack demo: filter a word list for .to hacks, then find a domain for a name](demo.gif)

## Install

```bash
pipx install domainhack                   # or: pip install domainhack
uvx domainhack name myname                # run without installing
brew install pabloalaniz/tap/domainhack   # Homebrew (macOS, Linux)
```

Python 3.10 or newer. No API keys, no accounts, no captchas: domainhack talks to the registries directly.

## What you can do with it

| You want to... | Run | Guide |
|---|---|---|
| Find a domain for a name you already have | `domainhack name sumanda` | [Find a domain for a name](name.md) |
| Find the words in a list that form a domain hack | `domainhack --tld to filter words.txt` | [Search word lists and patterns](search.md) |
| Check which of them are free | `domainhack --tld to check --file words.txt` | [Search word lists and patterns](search.md) |
| Find short, pronounceable names | `domainhack --tld to check --pattern CVCV --limit 500` | [Patterns](search.md#patterns-short-names-you-can-pronounce) |
| Hear when a taken name frees up | `domainhack watch add pla.to && domainhack watch run` | [Watch names](watch.md) |
| See which TLDs can be checked | `domainhack tlds` | [Supported TLDs](tlds.md) |
| Let an AI agent look for a domain | `domainhack-mcp` | [Use it from an AI agent](mcp.md) |
| See what is free this week, no install needed | | [Browse available hacks](browse.md) |

"Available" means *not registered*. Premium or reserved names can still show as available, so confirm with a registrar before you buy.

## Why domainhack

- **It asks the registry, not a reseller.** Every generic TLD is checked over RDAP through the IANA bootstrap, and 170 of the 248 country-code TLDs over RDAP or port-43 WHOIS, each verified live with a registered and a random name. Requests are [paced per host](etiquette.md), back off on 429/503 as RFC 7480 asks, and a circuit breaker skips a host that stops answering.
- **It knows when "available" lies.** A [public-DNS cross-check](checking.md#dns-confirmation) flags names the registry calls free but that already have nameservers.
- **It tells you about taken names.** Their registration date, expiry date, registrar, the parking or aftermarket service behind them, whether their holder lists them for sale (the `_for-sale` DNS record), and whether they are about to drop (redemption or pending delete). `domainhack watch` reports when any of that changes.
- **It handles the hard cases.** Second-level suffixes (`com.ar`, `co.uk`), IDNs (`ñandú.de`), per-TLD label rules, a SQLite cache with TTLs that match how fast each kind of result goes stale, and CSV, JSON Lines, markdown and JSON output.

## Examples

| Word | Language | Domain | Meaning |
|------|----------|--------|---------|
| plato | Spanish | `pla.to` | plate / dish |
| grato | Spanish | `gra.to` | pleasant |
| abasto | Spanish | `abas.to` | supply |
| veto | English | `ve.to` | veto |
| gusto | English | `gus.to` | gusto |
| pinto | English | `pin.to` | pinto |

Why so many `.to`? `.to` is the country-code TLD of Tonga, and plenty of Spanish words end in *-to* (English has a few too: veto, photo, gusto, motto). The tool itself works with [any TLD it can check](tlds.md).
