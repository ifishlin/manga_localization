#!/usr/bin/env python3
"""Step 6: mechanical validation of the localization deliverables.

Usage:
    python3 validate_localization.py <EpisodeDir> [--partial] [--ratio 1.3]

Checks the files written by assemble_outputs.py against the ORIGINAL dialogue file
(never against a copy) and writes validation_report.md next to them.
--partial validates the trial output (localization_output/trial/), where only a
contiguous-in-order subset of lines is expected.

Only structural/mechanical properties can be checked here. Meaning, tone and humor
are checked by the review pass (prompts/02_review_batch.md in the narration-localization skill).
Exit code: 0 = no errors, 1 = errors found.
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loc_common import (CJK_RE, OUTPUT_DIRNAME, count_pause_en, count_pause_zh, est_en_seconds,  # noqa: E402
                        est_zh_seconds, load_dialogue, load_json, read_csv)

# AI-writing tells adapted from the humanizer skill (see TRANSLATION_RULES.md 5.7). Warnings only:
# a tell is acceptable when the Chinese source has the same structure.
AI_WORDS_RE = re.compile(r"\b(crucial|delve\w*|pivotal|testament|showcas\w*|vibrant|robust|tapestry|"
                         r"intricate|interplay|meticulous\w*|underscor\w*|garner\w*|bolster\w*|"
                         r"additionally|landscape|enhanc\w*|align with|deep dive)\b", re.I)
CHATBOT_RE = re.compile(r"\b(I hope this helps|let me know|great question|certainly!|as an AI)\b", re.I)
STATUS_OK = {"PASS", "REVIEW_REQUIRED", "TEXT_ONLY_PENDING_VISUAL_REVIEW", "NOT_REVIEWED"}
BRACKET_RE = re.compile(r"[\[\]{}【】（）<>]|\((?!pause\))")


def norm(s: str) -> str:
    s = re.sub(r"<break[^>]*/>", " ", s)
    s = re.sub(r"\(pause\)", " ", s, flags=re.I)
    return re.sub(r"\s+", " ", s).strip()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("episode", type=Path)
    ap.add_argument("--partial", action="store_true", help="validate localization_output/trial/")
    ap.add_argument("--ratio", type=float, default=1.3, help="warn when est. EN/ZH duration exceeds this; 0 = off (timing follows the English audio)")
    a = ap.parse_args()

    ep = a.episode.resolve()
    out = ep / OUTPUT_DIRNAME
    d = out / "trial" if a.partial else out
    errors: list[str] = []
    warns: list[str] = []
    E, W = errors.append, warns.append

    orig, orig_path = load_dialogue(ep)
    manifest = read_csv(out / "input_manifest.csv")
    narr_path = d / "narration_en.csv"
    if not narr_path.exists():
        print(f"ERROR: {narr_path} not found. Run assemble_outputs.py first.", file=sys.stderr)
        return 1

    # --- manifest vs original -------------------------------------------------
    if len(manifest) != len(orig):
        E(f"manifest has {len(manifest)} rows but {orig_path.name} has {len(orig)}")
    for m, o in zip(manifest, orig):
        if m["source_zh"] != o.get("source_zh", "") or m["shot_id"] != o.get("image", ""):
            E(f"manifest row {m['seq']} ({m['line_id']}) no longer matches {orig_path.name}; re-run prepare_episode.py --force")
            break
    ids = [m["line_id"] for m in manifest]
    if len(ids) != len(set(ids)):
        E("duplicate line_id in manifest: " + ", ".join(k for k, v in Counter(ids).items() if v > 1))
    by_id = {m["line_id"]: (k, m, o) for k, (m, o) in enumerate(zip(manifest, orig))}

    # --- narration_en.csv -----------------------------------------------------
    try:
        narr = read_csv(narr_path)
    except Exception as e:  # malformed CSV
        print(f"ERROR: cannot parse {narr_path}: {e}", file=sys.stderr)
        return 1
    need = list(orig[0].keys()) + ["shot_id", "line_id", "target_en_us"]
    if narr and [c for c in need if c not in narr[0]]:
        E(f"narration_en.csv missing columns: {[c for c in need if c not in narr[0]]}")
    if not a.partial and len(narr) != len(manifest):
        E(f"row count: narration_en.csv has {len(narr)}, source has {len(manifest)}")

    positions = []
    seen = Counter()
    for i, r in enumerate(narr, 2):
        lid = r.get("line_id", "")
        seen[lid] += 1
        if lid not in by_id:
            E(f"narration_en.csv line {i}: unknown line_id '{lid}'")
            continue
        k, m, o = by_id[lid]
        positions.append(k)
        if r.get("shot_id") != m["shot_id"]:
            E(f"{lid}: shot_id '{r.get('shot_id')}' != '{m['shot_id']}' (leading zeros lost?)")
        for c, v in o.items():
            if r.get(c, "") != v:
                E(f"{lid}: original column '{c}' changed")
        src, tgt = o.get("source_zh", ""), r.get("target_en_us", "")
        if src.strip() and not tgt.strip():
            E(f"{lid}: source has narration but target_en_us is empty")
        if not src.strip() and tgt.strip():
            E(f"{lid}: source is silent but target_en_us has text")
        if count_pause_zh(src) != count_pause_en(tgt):
            E(f"{lid}: （停） x{count_pause_zh(src)} but (pause) x{count_pause_en(tgt)}")
        if CJK_RE.search(tgt):
            E(f"{lid}: Chinese characters left in target_en_us")
        if BRACKET_RE.search(tgt):
            E(f"{lid}: brackets/notes inside narration (only '(pause)' allowed): {tgt!r}")
        if CHATBOT_RE.search(tgt):
            E(f"{lid}: chatbot residue in narration: {CHATBOT_RE.search(tgt).group(0)!r}")
        if "—" in tgt or "–" in tgt or " -- " in tgt:
            W(f"{lid}: dash in narration (TTS adds an unmarked pause; use , . : or (pause)) [humanizer §8]")
        for w in sorted({m.group(0).lower() for m in AI_WORDS_RE.finditer(tgt)}):
            W(f"{lid}: AI-writing word '{w}' — keep only if the source motivates it [humanizer §12]")
        if "  " in tgt or tgt != tgt.strip():
            W(f"{lid}: extra whitespace")
        if a.ratio > 0 and src.strip() and tgt.strip():
            zs, es = est_zh_seconds(src), est_en_seconds(tgt)
            if zs > 0 and es / zs > a.ratio and es - zs > 0.8:
                W(f"{lid}: est. EN {es}s vs ZH {zs}s (x{es / zs:.2f}) — estimate only, not measured")
    for lid, n in seen.items():
        if n > 1:
            E(f"line_id {lid} appears {n} times")
    if positions != sorted(positions):
        E("line order differs from the source order")
    if a.partial and positions and positions != list(range(positions[0], positions[0] + len(positions))):
        W("trial lines are not one contiguous block (allowed, but check that nothing was skipped by mistake)")

    # identical source lines should share one translation (e.g. replayed cold open)
    groups: dict[str, set[str]] = {}
    for r in narr:
        if r.get("source_zh", "").strip():
            groups.setdefault(r["source_zh"], set()).add(r.get("target_en_us", ""))
    for src, tg in groups.items():
        if len(tg) > 1:
            W(f"same Chinese line translated {len(tg)} different ways: {src[:30]}…")

    # --- glossary -------------------------------------------------------------
    gpath = ep / "glossary.csv"
    if gpath.exists():
        for g in read_csv(gpath):
            zh, en = g.get("zh", "").strip(), g.get("en", "").strip()
            if not zh or not en:
                continue
            for r in narr:
                if zh in r.get("source_zh", "") and en.lower() not in r.get("target_en_us", "").lower():
                    W(f"{r['line_id']}: glossary '{zh}' → '{en}' not found in target")

    # --- narration_en.txt -----------------------------------------------------
    txt_path = d / "narration_en.txt"
    if not txt_path.exists():
        E("narration_en.txt missing")
    else:
        lines = txt_path.read_text(encoding="utf-8").rstrip("\n").split("\n")
        if len(lines) != len(narr):
            E(f"narration_en.txt has {len(lines)} lines, narration_en.csv has {len(narr)} "
              "(line-by-line comparison skipped; re-run assemble_outputs.py)")
        for t, r in (zip(lines, narr) if len(lines) == len(narr) else []):
            if norm(t) != norm(r.get("target_en_us", "")):
                E(f"narration_en.txt differs from csv at {r['line_id']}")
            if CJK_RE.search(t) or re.search(r"[\[\]{}【】（）]", t):
                E(f"narration_en.txt {r['line_id']}: notes/brackets/Chinese in TTS text")

    # --- localization_review.csv ----------------------------------------------
    rev_path = d / "localization_review.csv"
    review_needed, not_visual = [], []
    status_count = Counter()
    if not rev_path.exists():
        E("localization_review.csv missing")
    else:
        rev = read_csv(rev_path)
        if [r["line_id"] for r in rev] != [r["line_id"] for r in narr]:
            E("localization_review.csv line_ids differ from narration_en.csv")
        for r in rev:
            st = r.get("status", "")
            status_count[st] += 1
            if st not in STATUS_OK:
                E(f"{r['line_id']}: unknown status '{st}'")
            if st != "PASS":
                review_needed.append(r)
            if r.get("visual_checked") != "true":
                not_visual.append(r["line_id"])
            if st == "PASS":
                for key in ("fidelity", "visual_fit", "structure"):
                    try:
                        if int(r.get(key) or 0) < 4:
                            E(f"{r['line_id']}: status PASS but {key}={r.get(key)} (< 4)")
                    except ValueError:
                        E(f"{r['line_id']}: {key} is not a number: {r.get(key)!r}")
                for key in ("intent_pass", "register_pass"):
                    if r.get(key) != "PASS":
                        E(f"{r['line_id']}: status PASS but {key}={r.get(key)}")

    # --- method info from result files ---------------------------------------
    translators = sorted({str(load_json(f).get("translator", "?")) for f in (out / "work").glob("batch_*.result.json")})

    # --- report ---------------------------------------------------------------
    ok = not errors
    rep = [f"# Validation report: {ep.name}{' (TRIAL)' if a.partial else ''}", "",
           f"- Date: {date.today().isoformat()}",
           f"- Result: **{'PASS' if ok else 'FAIL'}** — {len(errors)} errors, {len(warns)} warnings",
           f"- Lines checked: {len(narr)} / {len(manifest)}",
           f"- Translator/reviewer: {', '.join(translators) or 'unknown'} (Claude, PBP-VIS-NUM adaptation; see the narration-localization skill, references/SOURCES.md)",
           f"- Images actually viewed: {len(narr) - len(not_visual)} / {len(narr)} lines",
           f"- Review status: " + ", ".join(f"{k} {v}" for k, v in sorted(status_count.items())),
           "- Durations: estimates only (no audio measured)", "",
           "> This program checks structure only. Meaning, tone and humor come from the review pass;",
           "> AI self-review is not native-speaker validation.", "",
           "## Errors", ""] + ([f"- {e}" for e in errors] or ["- none"])
    rep += ["", "## Warnings", ""] + ([f"- {w}" for w in warns] or ["- none"])
    rep += ["", "## Lines needing human review", ""]
    if review_needed:
        rep += ["| line_id | status | 中文 | English | notes |", "|---|---|---|---|---|"]
        for r in review_needed:
            cell = lambda s: (s or "").replace("|", "\\|").replace("\n", " ")  # noqa: E731
            rep.append(f"| {r['line_id']} | {r['status']} | {cell(r['source_zh'])} | {cell(r['target_en_us'])} | "
                       f"{cell(r.get('notes') or r.get('review_comments'))} |")
    else:
        rep.append("- none")
    (d / "validation_report.md").write_text("\n".join(rep) + "\n", encoding="utf-8")

    print("\n".join(rep[:9]))
    for e in errors[:30]:
        print("  ERROR", e)
    if len(errors) > 30:
        print(f"  … {len(errors) - 30} more errors in validation_report.md")
    print(f"Report: {(d / 'validation_report.md').relative_to(ep)}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
