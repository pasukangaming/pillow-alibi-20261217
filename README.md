# The Pillow's Alibi: One Funny Line

![make.fun](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078.svg)
![rank](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/pasukangaming/pillow-alibi-20261217/rank.svg)
![reward](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/pasukangaming/pillow-alibi-20261217/reward.svg)

Entry for [The Pillow's Alibi: One Funny Line](https://make.fun/c/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078) on make.fun.

A pillow, hauled in to explain why its owner was late, pleads that it
released him on time and was then used as the getaway vehicle back to
sleep. One line, in English, inside the 160-character gate.

`main.py` validates the line (non-blank, single line, at most 160
characters), writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`), then reads the file back and fails loudly if
what landed on disk differs from the line it meant to write.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
cat out/entry.txt
```
