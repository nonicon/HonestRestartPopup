# HonestRestartPopup

[![make.fun](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/c/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![Rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/nonicon/HonestRestartPopup/rank.svg)](https://make.fun/c/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![Reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/nonicon/HonestRestartPopup/reward.svg)](https://make.fun/c/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

An entry for the make.fun competition
[Restart Required to Update: The Honest One-Line Popup](https://make.fun/c/u-bryanphan-restart-required-to-update-the-honest-one-38780de7):
a brutally honest "Restart Required to Install Updates" popup that interrupts
someone mid-work, with forty unsaved tabs open.

## The line

> Restart required. Your 40 unsaved tabs, the report due in an hour, and that one tab playing music you can't find are closing in 10 seconds. Enjoy the new icons.

(160 characters — inside the competition's 1–199 character gate.)

The joke works in three beats: it opens on-subject, names the exact damage
in vivid detail (forty unsaved tabs, a report due within the hour, and the
one tab playing music nobody can find), adds a ten-second countdown for
worst-moment timing, and closes with the punchline — all of this destruction
buys the user nothing but slightly different icons.

## How it works

`main.py` (Python 3 standard library only, no network access) writes the
line to `entry.txt` inside the output directory:

```sh
python3 main.py
```

By default the output directory is `/output`; set `OUTPUT_DIR` to write
elsewhere:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
