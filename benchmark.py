"""Replay the Job Desk ranking comparison with anonymized observations."""
import json
from itertools import combinations
from pathlib import Path
from statistics import median

LEVEL = {"weak": -1, "possible": 0, "strong": 1}
DATA = Path(__file__).with_name("results.json")


def pairs(postings, predictions):
    """Compare only different reference levels in the same search group."""
    ranked = []
    for (group, score, date, label), fit in zip(postings, predictions, strict=True):
        adjustment = 0 if fit is None else 12 * LEVEL[fit]
        ranked.append((group, LEVEL[label], (score + adjustment, date)))

    correct = total = 0
    for (group_a, a, rank_a), (group_b, b, rank_b) in combinations(ranked, 2):
        if group_a != group_b or a == b:
            continue
        total += 1
        if rank_a == rank_b:
            correct += 0.5
        elif (rank_a > rank_b) == (a > b):
            correct += 1
    return correct, total


def summarize(postings, run):
    fits, times, valid = run["fit"], run["seconds"], run["valid"]
    if not times or len(times) != len(valid) or len(times) * 2 != len(postings):
        raise ValueError("Expected one timing and validity flag per two postings")
    correct, total = pairs(postings, fits)
    exact = sum(row[3] == fit for row, fit in zip(postings, fits, strict=True))
    return correct, total, exact, sum(valid), median(times), max(times)


def cutoff(baseline):
    return min(45, 2 * baseline)


if __name__ == "__main__":
    data = json.loads(DATA.read_text(encoding="utf-8"))
    jobs = data["postings"]
    for name in ("baseline", "candidate"):
        run = data[name]
        hits, total, exact, valid, typical, slowest = summarize(jobs, run)
        print(f"{name}: {hits}/{total} pairs, {exact}/{len(jobs)} labels, "
              f"{valid}/{len(run['valid'])} valid batches, "
              f"median {typical:.1f}s, max {slowest:.1f}s")
    limit = cutoff(median(data["baseline"]["seconds"]))
    passed = median(data["candidate"]["seconds"]) <= limit
    print(f"Candidate latency limit {limit:.1f}s: {'PASS' if passed else 'FAIL'}")
