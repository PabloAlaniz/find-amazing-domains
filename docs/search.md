# Search word lists and patterns

`domainhack name` starts from a name you already have. `filter` and `check` go the other
way: they start from many candidates and find the ones that form a domain and are free.

## Three ways to generate candidates

There are three ways to generate candidate domains. Each one is then checked against the registry.

### 1. Word list -- find domains that are real words

Feed a dictionary file. The tool finds words ending in a TLD suffix, splits them, and checks the resulting domain.

```
plato  -->  ends in "to"  -->  pla.to  -->  AVAILABLE / TAKEN
grato  -->  ends in "to"  -->  gra.to  -->  AVAILABLE / TAKEN
hello  -->  no TLD match  -->  (skipped)
```

This mode produces **memorable, meaningful domains** because every candidate is a real word.

### 2. Brute-force -- try all letter combinations

Generate all combinations from `a` to `zzzzzz` (max length 6) and check each one as a domain. No dictionary needed.

```
a.to, b.to, ..., z.to, aa.to, ab.to, ..., zz.to, aaa.to, ...
```

This mode is useful for finding **short, available domains** regardless of whether they form real words.

### 3. Pattern -- short names you can pronounce

Describe the shape of the name (`C` consonant, `V` vowel, `L` letter, `D` digit) and check only the names that fit.

```
CVCV  -->  baba.to, babe.to, babi.to, ..., zuzu.to
```

This mode finds **short, brandable domains** without wading through combinations like `qxzk`.

## Filter only (no availability check)

List which words from a file would form domain hacks, without querying the registrar. Useful to preview candidates before a long check run.

```bash
# Spanish words ending in "to", at least 5 letters
domainhack --tld to filter data/words_es.txt --min-length 5

# English words ending in "in"
domainhack --tld in filter data/words_en.txt --min-length 4
```

## Check a word list

Filter a word list **and** check each domain against the registrar in one step.

```bash
# Check Spanish .to domains with 1s delay between requests
domainhack --tld to check --file data/words_es.txt --delay 1.0

# Preview which domains would be checked (no HTTP requests)
domainhack --tld to check --file data/words_es.txt --dry-run

# Also show taken domains in the output
domainhack --tld to check --file data/words_es.txt --show-taken

# Show taken domains that are about to drop (redemption or pending delete)
domainhack --tld to check --file data/words_es.txt --show-dropping

# Only the 50 best candidates per TLD (shortest names first)
domainhack --tld to,it check --file data/words_es.txt --limit 50

# Check in word-list order instead
domainhack --tld to check --file data/words_es.txt --order input

# Most common words first: common words make the best hacks
domainhack --tld to check --file data/words_es.txt --frequency-list data/wordlists/es-common.txt
```

Available names print as they are found. With `--show-taken`, taken names print with what the registry says about them (dates, registrar, parking service), and names about to drop are marked: see [what a result looks like](output.md#what-a-result-looks-like).

## Ordering and limits

Registries rightly limit how many automated lookups a client may make, so the best candidates are checked first. `--order` picks the order:

- `score` (default): shortest SLD first, then shortest full word, then alphabetical. The order is deterministic.
- `frequency`: most common words first. It needs `--frequency-list FILE`, a word list sorted most common first (the lists in [`data/wordlists/`](https://github.com/PabloAlaniz/find-amazing-domains/tree/main/data/wordlists) are); giving that option is enough to pick this order. Repeat it for several languages: a word takes its best rank. Words in no list are checked last, in `score` order.
- `alpha`: alphabetical by domain name.
- `input`: the order of the word list.

`--limit N` checks at most N domains per TLD, taken in that order. `--dry-run` lists exactly what a run with the same options would check, and the progress bar total accounts for the limit.

## Brute force: every combination

Generate all letter combinations up to a given length (max 6) and check each one.

```bash
# Try all 1-2 letter .to domains (26 + 676 = 702 combinations)
domainhack --tld to check --range-max 2

# Try up to 3 letters, but stop at "ba"
domainhack --tld to check --range-max 3 --range-end "ba"

# Preview combinations without checking
domainhack --tld to check --range-max 2 --dry-run

# Only the first 500 combinations per TLD
domainhack --tld to,io check --range-max 3 --limit 500
```

Combinations are generated shortest first, lazily (`--range-max 6` is over 300 million names), so range mode is never sorted and `--order` only accepts `input` there.

## Patterns: short names you can pronounce

Most letter combinations are unpronounceable. A pattern keeps the ones that read like a name: `CVCV` is 11,025 names where four free letters are 456,976.

```bash
# Consonant-vowel-consonant-vowel: baba.to, babe.to, ..., zuzu.to
domainhack --tld to check --pattern CVCV --limit 500

# Fixed letters with free positions: goba.io, gobe.io, ...
domainhack --tld io check --pattern goCV

# Preview without checking
domainhack --tld to check --pattern CVC --dry-run
```

A pattern has one character per position of the name:

| Character | Stands for |
|-----------|------------|
| `C` | a consonant (`y` counts as one) |
| `V` | a vowel (`a e i o u`) |
| `L` | any letter |
| `D` | a digit |
| lowercase letter, digit or `-` | itself |

Names come out in order, the first position changing slowest, and are never sorted (`--order` only accepts `input`). `--limit`, `--dry-run`, the estimate and the `--yes` threshold described below work as in range mode.

Before a range or pattern run, domainhack prints the estimated number of queries and the minimum run time. The estimate accounts for TLDs that share a host and for each host's pacing:

```
Estimated 36,556 queries to 2 hosts (rdap.tonicregistry.to, rdap.identitydigital.services): at least 5 h 4 min at the current pacing.
```

Runs over 10,000 queries are refused with exit status 2 unless you pass `--yes`. Narrow the run with `--limit`, `--range-end` or a tighter pattern instead where you can: registry terms of use forbid bulk querying. `--dry-run` never queries anything, so it is exempt.

## Multiple TLDs

Pass a comma-separated list to `--tld`. Each TLD is routed to a registrar that supports it; unsupported TLDs are skipped with a warning.

```bash
# Words that form .to, .io or .it hacks (prints "word -> sld.tld")
domainhack --tld to,io,it filter data/words_en.txt

# Check all of them
domainhack --tld to,io,it check --file data/words_en.txt
```

Second-level suffixes work too: `--tld com.ar,com.mx,co.uk`. A word matches by plain concatenation, ignoring the suffix's dots (`fotocomar` -> `foto.com.ar`). Each one is checked against the registry of its top-level domain (`com.ar` -> `rdap.nic.ar`, `com.mx` -> `whois.mx`), with the whole name in the query.

## Word lists

The sample files in `data/samples/` hold about 20 words each, for quick testing.
[`data/wordlists/`](https://github.com/PabloAlaniz/find-amazing-domains/tree/main/data/wordlists)
has the 2,400 to 2,800 most common English and Spanish words, sorted most common first (the
input of the [weekly report](browse.md)). For serious hunting you need a full dictionary:

- **English**: `/usr/share/dict/words` on macOS and Linux, or any open word list.
- **Spanish**: any comprehensive word list (600,000 words or more).

`data/words_es.txt` and `data/words_en.txt` are gitignored, so you can keep them there.
Word lists are read as UTF-8; use `--encoding latin-1` for older lists.
