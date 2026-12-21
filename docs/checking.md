# How checks work

What happens between a candidate name and its verdict: the DNS cross-check, how hosts are
checked in parallel, what is cached and for how long, and how zone files save queries. How
domainhack paces itself against each registry is in [Rate limits and etiquette](etiquette.md).

## DNS confirmation

```bash
domainhack --tld io,com.ar check --file words.txt --confirm-dns
```

`--confirm-dns` looks up every available or taken name in public DNS (NS, then A/AAAA, 3 s timeout, system resolver) as results come in. DNS is a second opinion, never the verdict. If the registry says a name is available but it has NS records, it prints as

```
  AVAILABLE? x.io -- registry says free but DNS has NS records
```

and the summary counts these names. Treat them as taken until a registrar confirms otherwise.

For a taken name that is delegated, the same lookup asks for a `_for-sale` TXT record: the way a holder says "this name can be bought" in DNS (an IETF draft, in use on `.nl` among others). When there is one, the name prints as `TAKEN: x.io (expires 2027-03-01, for sale: fval=EUR999)`, with whatever the record says after its version tag, or `for sale: listed` when it says nothing more. NXDOMAIN means "not in DNS". It is not an error, because many registered names are not delegated. Timeouts and SERVFAIL are recorded as DNS errors and never stop the run.

## Unreachable registries

When a registry does not answer (timeouts, rate limits, an open circuit breaker), the summary names it, e.g. `warning: registry for .com.ar did not respond (3 errors); re-run later`. A TLD with only some failed checks gets `registry for .io failed 2 of 10 checks`. Errors are never cached, so the re-run checks only those names again.

## Parallel checks

Different registry hosts are checked in parallel, each with one request in flight at a time. TLDs served by the same host share it: `.io`, `.sh`, `.ac` and `.me` (Identity Digital) are checked one after another, while `.to` and `.it` go ahead independently. One slow or unresponsive host (e.g. `whois.nic.it` at one query per 4 s) no longer holds up the others.

```bash
# Up to 8 hosts at once (default: 4)
domainhack --tld to,io,it,co,de check --file data/words_en.txt --parallel 8

# Strictly one domain at a time, in check order
domainhack --tld to,io,it check --file data/words_en.txt --parallel 1

# Parallel, but print and save results in check order
domainhack --tld to,io,it check --file data/words_en.txt --keep-order
```

- **Output order is completion order.** With `--parallel` above 1, results print (and are saved) as they come back, so domains from a fast host come out ahead of a slow one. Within one host they keep the check order. `--keep-order` holds results back to restore the check order (a slow host then delays the output, not the checks). `--parallel 1` checks in order, so output is in order too.
- **What gets checked does not change.** `--order` and `--limit` pick the domains before they are dispatched, and each host gets its share in that order.
- **Cache hits skip the queue.** Cached results are answered before dispatch and never wait for a host.
- **Memory stays bounded in range and pattern modes.** Candidates are generated lazily. Each host has a queue of at most 16 waiting domains; when it is full, generation pauses until that host catches up. At most `hosts x 16` candidates (plus their results) are in memory, however large `--range-max` is.
- **Ctrl-C** stops dispatching at once, gives checks in flight up to a second to finish (their results are kept) and exits with status 130.

## Name validation and international names

Candidates are validated before any query: letters, digits and hyphens only, 1-63 characters, plus per-TLD rules (e.g. `.it` requires at least 3 characters; `.com.ar` allows at most 50 and accepts `ñ` and accents, per NIC Argentina's rules). Names with accents or `ñ` are converted to their IDN form (`ñandú.de` -> `xn--and-6ma2c.de`) only for TLDs that accept IDNs; elsewhere they are skipped. Skipped candidates are counted on stderr.

## Caching and progress

- A progress bar is shown on stderr when running in a terminal. Disable it with `--no-progress`.
- Results are cached in SQLite (`$XDG_CACHE_HOME/domainhack/results.sqlite3`), so re-runs skip domains already checked. How long a result is reused depends on what it says:

  | Result | Reused for |
  |--------|------------|
  | Available | 24 hours (`--cache-ttl-available HOURS`): someone else can register it at any moment |
  | Taken, dropping (redemption / pending delete) | 24 hours |
  | Taken, expiration date known | until that date, at least 24 hours and at most 90 days |
  | Taken, no expiration date | 30 days |
  | Error | never cached |

  `--cache-ttl HOURS` caps all of these (e.g. `--cache-ttl 1` rechecks anything older than an hour). Use `--no-cache` to skip the cache and `--cache-path PATH` to move it. Cache files from older versions are upgraded in place. The cache keeps registration details (statuses, dates, registrar, nameservers, parking hint) but never DNS evidence, which is looked up fresh.

## Zone snapshots

Some registries publish their whole zone: every name that has nameservers. A name in the zone is certainly registered, so there is nothing to ask. Import the zone file once and domainhack answers those names offline:

```bash
dig @ZONE-SERVER nu AXFR > nu.zone      # the server and any key are in the registry's instructions
domainhack zones import nu nu.zone
domainhack zones list
domainhack zones remove nu
```

From then on `check`, `name` and the MCP tools report every name in the snapshot as taken without a query, and say how many they answered that way. For a word list most of whose hacks are taken, that is most of the run.

- **A snapshot can only save queries.** A name that is *not* in the zone may still be registered (without nameservers, on hold, in redemption), so it is checked at the registry as always. Nothing is ever reported available from a zone file.
- **Names answered from a snapshot have no details**: no expiry date, registrar or parking hint, and they are never shown as dropping. `watch` ignores snapshots for that reason. Pass `--no-zones` when you want the registry's full answer.
- **Snapshots are used for 7 days**, then ignored with a warning until you import the zone again: a zone file goes stale as names are registered and deleted.
- `import` reads `dig AXFR` output or any master-format zone file, gzip or not, and keeps the names exactly one label below the TLD that have NS records. A plain list of names, one per line, works too.
- Where to get zone files: SWITCH publishes `.ch` and `.li` and Internetstiftelsen `.se` and `.nu`, both by zone transfer, and ICANN's [Centralized Zone Data Service](https://czds.icann.org/) gives access to the generic TLDs on request. Follow each registry's own instructions and terms.
- Snapshots live in `$XDG_DATA_HOME/domainhack/zones` (`~/.local/share/domainhack/zones`), or `$DOMAINHACK_ZONES`, or `--zone-dir`. Lookups are a binary search over the file, so a zone of millions of names costs no memory at check time.

