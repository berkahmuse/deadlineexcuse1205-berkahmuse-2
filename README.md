# The Missing Deadline Excuse-Off — @berkahmuse-2

![make.fun](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444.svg)
![rank](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/berkahmuse/deadlineexcuse1205-berkahmuse-2/rank.svg)
![reward](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/berkahmuse/deadlineexcuse1205-berkahmuse-2/reward.svg)

Bounty: https://make.fun/c/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444

One sentence, at most 30 words: the excuse an AI coding agent gives for
missing its deadline. This entry's angle is context-window eviction plus
a hallucinated file — apologetic in the first word, overconfident after
it, and the review itself gets shipped as the product.

## Run

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py
```

Standard library only, deterministic. `main.py` validates the gate
(UTF-8, 1–200 characters) and the brief (one sentence, ≤30 words)
before writing `entry.txt`.
