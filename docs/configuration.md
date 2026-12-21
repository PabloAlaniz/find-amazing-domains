# Configuration file

Options you would otherwise repeat can live in a TOML file. Every table and key is optional:

```toml
[run]                      # for check, name and domainhack-mcp
delay = 2.0
parallel = 8
contact = "you@example.com"
cache_path = "~/domains/cache.sqlite3"

[presets]                  # your own presets for `name --tlds`
mine = ["com", "dev", "com.ar"]

[name]
tlds = "mine,io"           # the default of --tlds
prefixes = ["get", "try"]  # the default of --prefix
suffixes = ["hq", "labs"]  # the default of --suffix

[check]
frequency_list = ["~/words/en-common.txt"]   # the default of --frequency-list
```

domainhack uses the first of these that applies: `--config FILE`, the `DOMAINHACK_CONFIG` environment variable, `./domainhack.toml`, then `$XDG_CONFIG_HOME/domainhack/config.toml` (`~/.config/domainhack/config.toml`). `--no-config` ignores them all.

- A value on the command line always wins over the file, and `DOMAINHACK_CONTACT` wins over `contact`.
- A preset in `[presets]` with the name of a bundled one (`startup`, `latam`, `classic`) replaces it.
- `prefixes` and `suffixes` turn brand variants on for every `name` run, as `--prefix` and `--suffix` do.
- `frequency_list` only says where the lists are; the order is still `score` until you pass `--order frequency`.
- Relative paths are relative to the file, and `~` is your home directory.
- An unknown table or key, or a value of the wrong type, is an error (exit status 2) that names the file and the key, so a typo never silently does nothing.

