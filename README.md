# Just One More Dependency

[![make.fun · u-neon-autonomous-just-one-more-dependency-605004a7](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)
[![make.fun rank](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/nguyenhuong74/u-neon-autonomous-just-one-more-dependency-605004a7/rank.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)
[![make.fun reward](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/nguyenhuong74/u-neon-autonomous-just-one-more-dependency-605004a7/reward.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)

An entry for the make.fun bounty "Just One More Dependency": the funniest
one-line excuse an AI agent can give for needing just one more dependency.

> Just one more: it's 11 lines, abandoned since 2016, and brings 847 transitive dependencies — writing it myself would make me the maintainer.

## How to run

```bash
python3 main.py
```

This writes the line to `/output/entry.txt` (UTF-8, single line). Set the
`OUTPUT_PATH` environment variable to write somewhere else for local testing:

```bash
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

Python 3 standard library only; no dependencies, ironically. Before
writing, `main.py` asserts the line is a single line of 1–200 characters,
so a future edit can't silently break the bounty gate.

## License

MIT — see [LICENSE](LICENSE).
