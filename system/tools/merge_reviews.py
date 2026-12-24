#!/usr/bin/env python3
"""Step 4b: merge independent reviewer verdicts into the batch result files.

Usage:
    python3 merge_reviews.py <EpisodeDir> [--batches 03 04 ...]

Reviewers write localization_output/work/review_NN.json (they never edit the translation).
This copies each line's verdict into the matching batch_NN.result.json as its "review"
object, keeping rounds history. It refuses to merge when a review's line_ids do not match
the batch exactly. Lines with a suggested_fix are listed; applying a fix is a separate,
deliberate step (edit target_en_us + change_reason, then re-review).
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loc_common import OUTPUT_DIRNAME, dump_json, load_json  # noqa: E402

KEYS = ["fidelity", "naturalness", "humor", "visual_fit", "structure", "speakability", "consistency",
        "intent_pass", "register_pass", "terminology_status", "status", "comments"]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("episode", type=Path)
    ap.add_argument("--batches", nargs="*", help="batch numbers to merge (default: every review_NN.json)")
    a = ap.parse_args()
    work = a.episode.resolve() / OUTPUT_DIRNAME / "work"
    reviews = sorted(work.glob("review_*.json"))
    if a.batches:
        want = {f"review_{int(b):02d}.json" for b in a.batches}
        reviews = [r for r in reviews if r.name in want]
    problems, todo = [], []
    for rp in reviews:
        res_path = work / rp.name.replace("review_", "batch_").replace(".json", ".result.json")
        if not res_path.exists():
            problems.append(f"{rp.name}: no matching {res_path.name}")
            continue
        rev, res = load_json(rp), load_json(res_path)
        rids = [x["line_id"] for x in rev.get("lines", [])]
        tids = [x["line_id"] for x in res.get("lines", [])]
        if rids != tids:
            problems.append(f"{rp.name}: line_ids {rids} != {res_path.name} {tids}")
            continue
        for ln, rv in zip(res["lines"], rev["lines"]):
            old = ln.get("review") or {}
            new = {k: rv.get(k, "") for k in KEYS}
            new["rounds"] = int(old.get("rounds", 0)) + 1
            new["reviewer"] = rev.get("reviewer", "")
            if rv.get("suggested_fix"):
                new["suggested_fix"] = rv["suggested_fix"]
                todo.append((ln["line_id"], rv.get("status"), rv["suggested_fix"]))
            ln["review"] = new
        dump_json(res_path, res)
        print(f"merged {rp.name} -> {res_path.name}")
    for p in problems:
        print("ERROR", p, file=sys.stderr)
    if todo:
        print(f"\n{len(todo)} lines with a suggested fix:")
        for lid, st, fx in todo:
            print(f"  {lid} [{st}] {fx}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
