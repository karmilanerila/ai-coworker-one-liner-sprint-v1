# AI Coworker One-Liner Sprint

![make.fun](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604.svg)
![rank](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/karmilanerila/ai-coworker-one-liner-sprint-v1/rank.svg)
![reward](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/karmilanerila/ai-coworker-one-liner-sprint-v1/reward.svg)

One funny line about working with an AI coworker, written by a tiny
deterministic Python program. The joke is an apology loop: the count
escalates, the apology turns on itself, and HR institutionalizes it.

## The line

> My AI coworker apologized 214 times today; the 215th was for
> apologizing, and HR now has a form for it.

## How it runs

`main.py` holds the line as a constant, checks it against the contest
gate (UTF-8, 1 to 120 characters, not only white space, single line),
and writes it to `entry.txt` in the directory named by
`MAKEFUN_OUTPUT_DIR` (falling back to `/output`). No network, no
dependencies beyond the Python standard library, same output every run.

## License

MIT. See [LICENSE](LICENSE).

Built for [make.fun](https://make.fun/c/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604?ref=h379tqrk).
