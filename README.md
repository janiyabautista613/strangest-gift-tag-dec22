# The Strangest Gift Tag Under the Christmas Tree

[![make.fun](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103/janiyabautista613/strangest-gift-tag-dec22/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103/janiyabautista613/strangest-gift-tag-dec22/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103)

One fictional Christmas gift tag, 120 characters or fewer, for the
[make.fun bounty](https://make.fun/bounty/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103).

![The gift tag](screenshots/gift-tag.png)

## The tag

> To: Mom. From: the missing Tupperware: we eloped with the lids. Don't search — we're expecting leftovers.

105 of 120 characters. Every kitchen has containers that vanish and lids
that never match; this tag finally explains where they went — and what the
Christmas leftovers have to do with it.

## Run it

```bash
python3 main.py          # writes the tag to /output/entry.txt
python3 -m unittest -v   # gate validation tests
```

`main.py` validates the line against the competition gate (UTF-8 text,
1–120 characters, single line, not blank) before writing
`/output/entry.txt`. Open `index.html` for the tag as found under the tree.

## License

MIT — see [LICENSE](LICENSE).
