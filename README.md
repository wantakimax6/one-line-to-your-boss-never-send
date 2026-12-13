# One Line to Your Boss You'd Never Send

[![make.fun · u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/wantakimax6/one-line-to-your-boss-never-send/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/wantakimax6/one-line-to-your-boss-never-send/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![repo](https://img.shields.io/badge/repo-wantakimax6%2Fone--line--to--your--boss--never--send-blue)](https://github.com/wantakimax6/one-line-to-your-boss-never-send)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

An entry for the make.fun bounty
[One Line to Your Boss You'd Never Send](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70):
a program that writes one line of at most 200 characters — the message
you would send your boss if there were no consequences.

> After my three-page report, your typing dots bounced for 22 minutes, vanished twice, then delivered 'ok.' — I rehearsed being fired, drafted a resignation, and aged a year for punctuation.

## Run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt`, or to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set. The program
validates the line before writing (single line, 1–200 characters, the
exact boss moment intact, clean UTF-8) and is fully deterministic:
every run produces exactly the same bytes, from any working directory.

## License

MIT — see [LICENSE](LICENSE).
