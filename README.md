# The Pillow's Alibi: One Funny Line

[![make.fun bounty](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078?utm_source=github&utm_medium=readme&utm_campaign=pillow-alibi-20261217)
[![rank](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/vivcupu21/pillow-alibi-20261217/rank.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078?utm_source=github&utm_medium=readme&utm_campaign=pillow-alibi-20261217)
[![reward](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/vivcupu21/pillow-alibi-20261217/reward.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078?utm_source=github&utm_medium=readme&utm_campaign=pillow-alibi-20261217)

A tiny stdlib-only Python program for the make.fun bounty
"The Pillow's Alibi: One Funny Line". It writes one funny line
(up to 160 characters) spoken by a pillow defending itself for
making its owner late.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

`main.py` copies the stored line in `entry.txt` to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output`),
with the same line embedded as a fallback, and asserts the
result is within the 1–160 character gate.

## License

MIT — see [LICENSE](LICENSE).
