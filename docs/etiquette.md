# Rate limits and etiquette

Registries are shared infrastructure, and their terms of use limit automated lookups.
domainhack is built to ask as little as it can, as slowly as it has to:

- Requests identify the tool: `User-Agent: domainhack/<version> (+repo URL)`. Add `--contact you@example.com` (or `DOMAINHACK_CONTACT`) to include a `From` header.
- Each registry host gets at most one request at a time from domainhack, however high `--parallel` is. Parallelism only goes across hosts (RFC 9112 §9.4 asks clients to limit simultaneous connections per server).
- Requests to each host are spaced (`--delay`, with stricter per-server minimums, e.g. 4 s for `whois.nic.it`). Each wait gets ±20% random jitter.
- The spacing adapts to each host (RFC 7480 §5.5). A 429, a 503, a timeout or WHOIS rate-limit text doubles that host's interval, up to 60 s. Each real answer shrinks it by 10%, back down to `--delay`.
- RDAP retries a 429, a 5xx, a timeout or a dropped connection at most twice. It waits for `Retry-After` when the server sends one (a 429 asking for more than 30 s is not retried, but the host is still held back, for up to 60 s). Otherwise it waits a "full jitter" exponential backoff, `random(0, min(30, 2 × 2^n))` seconds. WHOIS retries a timeout or a rate-limited reply only once.
- A check counts once, however many retries it takes: it slows its host down at most once and counts as at most one failure for the circuit breaker below.
- Checks go best-first, `--limit` caps them per TLD, and large range or pattern runs need `--yes` (see [Search word lists and patterns](search.md#patterns-short-names-you-can-pronounce)).
- Once a host is slowed down to an interval of at least `--timeout` (10 s by default), a failed check is not retried: the retry would first wait that long while other hosts could use the worker.
- If a host stops responding or refuses us (3 consecutive failures; an RDAP 403 counts as one, without a retry), its domains are skipped for 60 s instead of waiting on timeouts. Then one domain is tried with a single request; if that fails, the host is skipped for another 60 s. After 3 failed tries in a row the host is given up on for the rest of the run (`skipped: <host> unresponsive (gave up for this run)`). Skipped checks are reported as errors and re-checked on the next run.
- So a host that never answers costs one worker about its first 3 checks (up to 3 requests each, with timeouts and backoff) plus 3 single requests, not the whole run.


When a registry does not answer anyway, the run says so and the failed names are checked
again next time: see [Unreachable registries](checking.md#unreachable-registries).
