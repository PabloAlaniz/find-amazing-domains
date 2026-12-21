# Architecture

domainhack follows **Clean Architecture**: the rules about domains and hacks know nothing
about HTTP, files or the terminal, and everything that talks to the outside world sits
behind an interface.

```
domain/       Pure entities: TLD, DomainHack, Availability
ports/        Abstract interfaces: WordSource, RegistrarClient, ResultWriter,
              ResultCache, DnsLookup, KnownTlds
usecases/     Business logic: FilterWords, RangeCandidates, RankCandidates,
              EstimateRun, CheckDomains (sequential, or parallel lanes
              per registry host), ConfirmWithDns,
              BrandCandidates + BrandReport (`name`)
adapters/     Implementations: FileWordSource, RDAP/WHOIS registrars,
              RegistrarRouter, CachedRegistrar, Console/CSV/JSON writers, tqdm progress,
              DnsPythonLookup (dnspython), IanaTldList
cli/          Composition root: argparse + dependency injection
```

A new registrar, cache or output format is a new adapter that implements one interface;
existing code does not change. A new registry source is registered in
`adapters/registrar_catalog.py`, and most new TLDs need no code at all: see "Adding or fixing
a TLD" in the [contributing guide](contributing.md).

## Bundled data

Registries missing from the IANA RDAP bootstrap live in `data/registry_sources.json`: RDAP
endpoints, WHOIS servers with their "not found" patterns and pacing, and the TLDs that cannot
be checked, with the reason and a link to check by hand where there is one. Each supported
entry was verified live with a registered and a random name, and `tests/fixtures/whois/` keeps
the real replies so a wrong pattern (which would mean false "available" results) fails the
tests. A weekly CI job re-checks a rotating sample against the live registries.

The package also ships snapshots, so results are the same online and offline:

- the IANA RDAP bootstrap;
- IANA's list of every TLD (`data/iana_tlds.txt`, with its `# Version` line);
- a curated list of common registrable second-level suffixes, Latin America first
  (`data/second_level.json`, checked against the [Public Suffix List](https://publicsuffix.org/)).
  `adapters/iana_tlds.IanaTldList` answers "is this a public suffix?" and "which suffixes does
  this name end with?" (`plato` -> `to`, `fotocomar` -> `com.ar`, `ar`).

Refresh them by replacing the files.

## Design decisions

- **One request in flight per registry host.** Parallelism only goes across hosts. That is
  what registries ask of clients, and it is why async HTTP (`httpx.AsyncClient`) was
  dropped: each host already gets one request at a time over a kept-alive connection, so
  async would change the thread count, not the speed.
- **The registry decides, DNS only advises.** A name with no nameservers can still be
  registered, so DNS never makes a name available; it only flags a registry answer that
  looks wrong.
- **Errors are never cached**, so a re-run checks exactly the names that failed.

## Roadmap

Planned: re-verify the registries that did not answer during verification (`.pt`, `.uy`)
and the `.my` RDAP service. Ideas and requests are tracked in
[GitHub issues](https://github.com/PabloAlaniz/find-amazing-domains/issues). What has
shipped is in the [changelog](changelog.md).
