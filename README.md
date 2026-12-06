# The Friday Ship Lie-Off

Entry for [The Friday Ship Lie-Off](https://make.fun/c/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
on make.fun ($2, free entry).

## The line

> It's 4:58pm on a Friday, the tests are green — I'll merge now, production has never once punished optimism.

107 characters, one line, the most convincing lie a developer tells
themselves right before shipping on a Friday: the tests are green, the
clock says 4:58pm, and optimism has never once been punished — so the
button gets pushed.

## How it works

`main.py` (Python 3.13, standard library only) writes the line above to
`/output/entry.txt`. No input, no network, deterministic.

Run it locally:

```sh
python3 main.py
cat /output/entry.txt
```
