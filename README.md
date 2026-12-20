# THAT WAS FOR KEVIN ONLY — Mom Just Learned to Text

![make.fun](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8.svg)
![rank](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/shubings/makefun-mom-text-20261220/rank.svg)
![reward](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/shubings/makefun-mom-text-20261220/reward.svg)

Competition: [the bounty page](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)

A deterministic, standard-library-only Python entry that writes the
funniest first text from a mom who just learned to text (at most 120
characters) to `entry.txt`: all caps, a formal announcement, a
do-not-reply-all warning she instantly breaks herself, and a private
remark about Kevin's rash sent to the whole family group chat.

## Run

```sh
python3 main.py
```

Writes the entry line to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
variable is set, else `/output/entry.txt` when `/output` exists, else
`./entry.txt`. No dependencies, no network, no randomness.
