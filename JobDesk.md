# Job Desk | Why I kept the existing model

On November 19, 2026, I tested whether switching models would put more relevant jobs near the top of my personal search queue. I wanted to improve ranking without more than doubling the time it took to process a batch.

| Metric | Qwen3 4B Instruct 2507 · GPU offload | Qwen3.5 4B · CPU only |
| --- | ---: | ---: |
| Correctly ordered pairs | 96 / 136 | 98 / 136 |
| Exact matches to my labels | 11 / 24 | 13 / 24 |
| Valid two-posting batches | 10 / 12 | 12 / 12 |
| Median warm batch | 18.3 s | 39.1 s |
| Slowest warm batch | 24.2 s | 43.8 s |

**Decision.** I kept Qwen3. The candidate produced more complete results and correctly pushed a specialist database job lower in the queue. It also downgraded a Tier 3 production support role that matched my experience. Its median time exceeded my limit of 36.5 seconds, calculated before rounding as the lower of 45 seconds or twice the baseline median.

## Reproduce the analysis

Download [this repository](https://github.com/chrisjonessr127/chrisjonessr127) and run these commands from its root with Python 3.10 or newer. Both commands work offline with the standard library.

```sh
python benchmark.py
python -m unittest -v
```

This is a Python adaptation of my original JavaScript scoring logic. It replays the scoring from anonymized observations. It does not run inference. The original prompts, résumé, listings and model explanations stay private.

## How the comparison worked

1. I labeled 24 postings as strong, possible or weak matches before inference. These are my judgments about my own search.
2. Each configuration received the same excerpts, prompt and two-posting batches. I excluded one warm-up per configuration and timed 12 batches each.
3. I adjusted each keyword score by +12 for strong, zero for possible or missing, and −12 for weak. Newer listings win ties. I compared pairs within the same search group that had different reference labels. A tied final rank earns half credit.
4. I counted a batch as valid if it returned two rows with explanations, two distinct IDs and no reported error. The replay preserves the original validity flags. Available predictions still count toward ranking even when a batch is incomplete.

In [results.json](results.json), each posting contains a group flag, keyword score, relative date order and reference label. Each model’s fit array follows the same posting order. A null entry means the prediction was missing. Seconds and validity flags follow batch order.

## What I would test next

I stopped an earlier candidate GPU run because of thermal throttling. The completed runs compare two deployment configurations on one server. The hardware difference prevents attributing the delay to the model alone. I would repeat both runs with identical hardware settings, alternate the run order and track how often a strong match lands in the first five results on a fresh sample.
