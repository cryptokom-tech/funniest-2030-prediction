# The Funniest 2030 Prediction in One Line

[![make.fun · u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1](https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1.svg)](https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1)
[![rank](https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1/cryptokom-tech/funniest-2030-prediction/rank.svg)](https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1)
[![reward](https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1/cryptokom-tech/funniest-2030-prediction/reward.svg)](https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1)

Entry for the [make.fun bounty "The Funniest 2030 Prediction in One Line"](https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1) — a program that writes one funny, realistic one-line prediction about the world in 2030 (at most 160 characters, wholesome humour fit for all ages). Referral: https://make.fun/r/08bvq6fy

## The prediction

> By 2030, your car will refuse to start until you finish the software update it downloaded overnight.

100 characters. Over-the-air car updates already exist; by 2030 the car holding you hostage until you finish one is a believable, stingingly ordinary slice of life — and gentle enough to share with family.

## How it works

`main.py` (Python 3.13, standard library only, no network, no input files) writes the line to `/output/entry.txt`, validates it against the gate (1–160 characters, single line, not only whitespace), and verifies the written file by read-back.

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## Licence

MIT — see [LICENSE](LICENSE).
