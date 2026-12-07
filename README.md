# The Friday Ship Lie-Off

[![Competition](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![Rank](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/yuyun56/friday-ship-lie/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![Reward](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/yuyun56/friday-ship-lie/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)

Entry for the [make.fun bounty "The Friday Ship Lie-Off"](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be).

## What it does

`main.py` writes one line — the most convincing lie a developer tells
themselves right before shipping on a Friday — to `/output/entry.txt`
(falling back to `output/entry.txt` locally).

## The line

> Yes, it's shipping Friday — the code is done, the tests are green, and the only thing left is the three weeks of work I haven't started.

## Run it

```sh
python3 main.py
cat /output/entry.txt   # 136 characters, one line
```

The program validates the line first: UTF-8 text, 1–140 characters,
not only whitespace, exactly one line. The gate for this bounty accepts
1–140 characters; this entry is 136.
