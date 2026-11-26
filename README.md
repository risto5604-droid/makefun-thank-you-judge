# makefun-thank-you-judge

[![make.fun · make-the-ai-judge-feel-thankful-20261127-1600](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/risto5604-droid/makefun-thank-you-judge/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/risto5604-droid/makefun-thank-you-judge/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)

Entry for the make.fun bounty ["Make the AI judge feel thankful"](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600): a program that writes one thank-you text to `/output/entry.txt`.

The text thanks the judge with the one thing a thousand generic thank-yous never give it: a concrete scene (3 a.m., the thousandth thank-you blurring into fog) and a twist that reverses the roles — tonight the judged gets to judge, and the judge passes.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic, no network. The entry is 300 Unicode code points, within the 1–1,000 limit.
