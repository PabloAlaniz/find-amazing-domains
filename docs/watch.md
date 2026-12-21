# Watch names

Some names are worth waiting for: the `.com` that expires next month, the hack that is in redemption. `watch` keeps a list of them and tells you what changed since the last time it looked.

```bash
domainhack watch add sumanda.com pla.to    # start watching (asks no registry)
domainhack watch run                       # check them all, print only the changes
domainhack watch list                      # what was last seen
domainhack watch remove pla.to
```

The first `watch run` records where each name stands. From then on a run prints one line per change, and nothing when nothing changed:

```
sumanda.com: is dropping: pending delete, expires 2026-11-12: it may be free soon
pla.to: is available now (was taken, expires 2026-11-02)
gus.to: expiry date moved: 2026-12-01 -> 2027-12-01
```

The changes it reports: a name became available, started dropping (redemption or pending delete), was registered, was restored by its holder, its expiry date moved, or its parking service changed. A name whose check fails keeps its last known state, so the change is still reported once the registry answers again.

- Every run asks the registries afresh; the result cache is not read. The pacing options of `check` apply (`--delay`, `--parallel`, `--contact`).
- `--format json` prints the changes as data (`changes`, `first_checks`, `not_checked`).
- `--exit-code` exits with status 3 when something changed, so a script can act on it:

  ```bash
  # crontab: every morning, mail me only when something changed
  0 8 * * *  domainhack watch run --exit-code --no-progress > /tmp/watch.txt; [ $? -eq 3 ] && mail -s "domain watch" you@example.com < /tmp/watch.txt
  ```

- The watchlist is a JSON file: `$XDG_DATA_HOME/domainhack/watchlist.json` (`~/.local/share/domainhack/watchlist.json`), or `$DOMAINHACK_WATCHLIST`, or `--watchlist FILE` to keep several.
- `watch add` refuses names under a TLD that cannot be checked, and says why.

