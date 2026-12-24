#!/usr/bin/env python3
"""Step 7: merge batch results into the deliverable files.

Usage:
    python3 assemble_outputs.py <EpisodeDir> [--partial] [--pause-style break|keep|strip] [--break-seconds 0.8]

Reads:  localization_output/input_manifest.csv, localization_output/work/batch_*.result.json,
        the episode's original dialogue file and glossary.csv
Writes (full run)   -> localization_output/
Writes (--partial)  -> localization_output/trial/   (trial output never overwrites the final files)
    narration_en.csv         original columns + shot_id, line_id, target_en_us
    narration_en.txt         one line per line_id, plain narration for TTS (no notes)
    localization_review.csv  draft/final/scores/reasons/status per line
    glossary.csv             episode glossary + status column
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loc_common import (OUTPUT_DIRNAME, est_en_seconds, load_dialogue, load_json,  # noqa: E402
                        read_csv, write_csv)

REVIEW_FIELDS = ["seq", "shot_id", "line_id", "speaker", "source_zh", "draft_en", "target_en_us",
                 "visual_checked", "image_reasoning",
                 "fidelity", "naturalness", "humor", "visual_fit", "structure", "speakability", "consistency",
                 "intent_pass", "register_pass", "terminology_status", "status", "rounds", "review_comments",
                 "change_reason", "delivery_notes", "notes", "alternatives",
                 "est_zh_seconds", "est_en_seconds", "duration_seconds_actual", "duration_status", "batch_id"]
SCORE_KEYS = ["fidelity", "naturalness", "humor", "visual_fit", "structure", "speakability", "consistency",
              "intent_pass", "register_pass", "terminology_status", "status", "rounds"]


def tts_text(s: str, style: str, secs: float) -> str:
    if style == "keep":
        return s
    repl = f'<break time="{secs:g}s" />' if style == "break" else ""
    out = re.sub(r"\s*\(pause\)\s*", f" {repl} " if repl else " ", s, flags=re.I)
    return re.sub(r"\s{2,}", " ", out).strip()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("episode", type=Path)
    ap.add_argument("--partial", action="store_true", help="allow missing lines; write to localization_output/trial/")
    ap.add_argument("--pause-style", choices=["break", "keep", "strip"], default="break",
                    help="how (pause) appears in narration_en.txt (default: ElevenLabs <break>)")
    ap.add_argument("--break-seconds", type=float, default=0.8)
    a = ap.parse_args()

    ep = a.episode.resolve()
    out = ep / OUTPUT_DIRNAME
    manifest = read_csv(out / "input_manifest.csv")
    orig_rows, _ = load_dialogue(ep)
    orig_cols = list(orig_rows[0].keys()) if orig_rows else ["image", "speaker", "source_zh"]

    results: dict[str, dict] = {}
    dup: list[str] = []
    for f in sorted((out / "work").glob("batch_*.result.json")):
        data = load_json(f)
        for ln in data.get("lines", []):
            lid = ln.get("line_id", "")
            if lid in results:
                dup.append(f"{lid} ({f.name})")
            ln["_batch"] = data.get("batch_id", f.stem)
            results[lid] = ln
    if dup:
        print("ERROR: duplicate line_id across result files: " + ", ".join(dup), file=sys.stderr)
        return 1

    known = {m["line_id"] for m in manifest}
    extra = sorted(set(results) - known)
    if extra:
        print("ERROR: result line_ids not in manifest: " + ", ".join(extra), file=sys.stderr)
        return 1
    missing = [m["line_id"] for m in manifest if m["line_id"] not in results]
    if missing and not a.partial:
        print(f"ERROR: {len(missing)} lines not translated yet (first: {', '.join(missing[:10])}). "
              "Use --partial for a trial assembly.", file=sys.stderr)
        return 1

    dest = out / "trial" if a.partial else out
    narr, review, txt = [], [], []
    for m, orig in zip(manifest, orig_rows):
        r = results.get(m["line_id"])
        if r is None:
            continue
        tgt = (r.get("target_en_us") or "").strip()
        row = {c: orig.get(c, "") for c in orig_cols}
        row.update({"shot_id": m["shot_id"], "line_id": m["line_id"], "target_en_us": tgt})
        narr.append(row)
        txt.append(tts_text(tgt, a.pause_style, a.break_seconds))
        rv = r.get("review") or {}
        rrow = {k: m.get(k, "") for k in ("seq", "shot_id", "line_id", "speaker", "source_zh", "est_zh_seconds")}
        rrow.update({
            "draft_en": r.get("draft_en", ""), "target_en_us": tgt,
            "visual_checked": str(bool(r.get("visual_checked", False))).lower(),
            "image_reasoning": r.get("image_reasoning", ""),
            "review_comments": rv.get("comments", ""),
            "change_reason": r.get("change_reason", ""), "delivery_notes": r.get("delivery_notes", ""),
            "notes": r.get("notes", ""), "alternatives": " | ".join(r.get("alternatives") or []),
            "est_en_seconds": str(est_en_seconds(tgt)) if tgt else "0",
            "duration_seconds_actual": r.get("duration_seconds_actual", ""),
            "duration_status": r.get("duration_status", "NOT_MEASURED"),
            "batch_id": r["_batch"],
        })
        for k in SCORE_KEYS:
            rrow[k] = str(rv.get(k, ""))
        if not rv:
            rrow["status"] = "NOT_REVIEWED"
        elif not r.get("visual_checked", False) and rrow["status"] == "PASS":
            rrow["status"] = "TEXT_ONLY_PENDING_VISUAL_REVIEW"
        review.append(rrow)

    write_csv(dest / "narration_en.csv", narr, orig_cols + ["shot_id", "line_id", "target_en_us"])
    (dest / "narration_en.txt").write_text("\n".join(txt) + "\n", encoding="utf-8")
    write_csv(dest / "localization_review.csv", review, REVIEW_FIELDS)
    if (ep / "glossary.csv").exists():
        g = read_csv(ep / "glossary.csv")
        for row in g:
            row["status"] = "confirmed" if (row.get("en") or "").strip() else "pending"
        write_csv(dest / "glossary.csv", g, list(g[0].keys()) if g else ["zh", "en", "note", "status"])

    print(f"Assembled {len(narr)}/{len(manifest)} lines -> {dest.relative_to(ep)}/")
    print(f"TTS pause style: {a.pause_style}")
    if missing:
        print(f"Not yet translated: {len(missing)} lines")
    return 0


if __name__ == "__main__":
    sys.exit(main())
