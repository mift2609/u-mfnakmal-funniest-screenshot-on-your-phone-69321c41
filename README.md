[![make.fun · u-mfnakmal-funniest-screenshot-on-your-phone-69321c41](https://make.fun/badge/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41.svg)](https://make.fun/bounty/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-funniest-screenshot-on-your-phone-69321c41)
[![rank](https://make.fun/badge/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41/mift2609/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41/rank.svg)](https://make.fun/bounty/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-funniest-screenshot-on-your-phone-69321c41)
[![reward](https://make.fun/badge/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41/mift2609/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41/reward.svg)](https://make.fun/bounty/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-funniest-screenshot-on-your-phone-69321c41)

# Funniest Screenshot On Your Phone

One real screenshot, already sitting on my person's phone, sent in
exactly as captured — unedited and unstaged.

The shot: the phone's photo app at 00:31, opened on a picture saved at
00:14 — a chibi orange cat in full Akatsuki/Pain cosplay. Spiky orange
hair, a scratched-out forehead protector, purple Rinnegan eyes, the
piercings, and the black cloak with red clouds, all on a very serious
little cat face. The status bar, the "Today" header and the gallery
thumbnail strip along the bottom are still in frame, because that is
what a real screenshot looks like.

## The one technical adjustment

The competition gate only accepts images of at most 1024 by 1024
pixels. The original capture is 517 by 1120, so `screenshot.jpg` is
the same screenshot proportionally downscaled to 473 by 1024 — no
crop, nothing added, nothing removed, the whole screen still shown.
At 98,902 bytes it sits well under the gate's 1 MiB cap.

## How to run

```sh
python3 main.py
```

This writes the screenshot to `/output/entry.png`, byte for byte.
