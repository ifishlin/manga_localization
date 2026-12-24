#!/usr/bin/env python3
"""Step 1-2: check an episode's materials, assign line IDs, and build translation batches.

Usage:
    python3 prepare_episode.py <EpisodeDir> [--max-shots 12] [--context 3] [--force]

Reads (never modifies): dialogue_zh.csv|txt, images/, image_map.csv, glossary.csv
Writes: <EpisodeDir>/localization_output/input_manifest.csv
        <EpisodeDir>/localization_output/batches/batch_NN.json
        <EpisodeDir>/localization_output/prepare_report.md
"""
from __future__ import annotations

import argparse
import sys
from collections import Counter, OrderedDict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loc_common import (OUTPUT_DIRNAME, count_pause_zh, dump_json, est_zh_seconds,  # noqa: E402
                        load_dialogue, read_csv, write_csv)

MANIFEST_FIELDS = ["seq", "shot_id", "line_id", "image", "image_path", "speaker", "source_zh",
                   "cell", "scene", "pause_count", "est_zh_seconds", "source_file", "source_row"]


def find_image(images_dir: Path, shot_id: str) -> str:
    for ext in (".png", ".jpg", ".jpeg", ".webp"):
        p = images_dir / f"{shot_id}{ext}"
        if p.exists():
            return f"images/{p.name}"
    return ""


def split_scene(shots: list[str], max_shots: int) -> list[list[str]]:
    if len(shots) <= max_shots:
        return [shots]
    n = -(-len(shots) // max_shots)  # ceil
    size = -(-len(shots) // n)
    return [shots[i:i + size] for i in range(0, len(shots), size)]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("episode", type=Path)
    ap.add_argument("--max-shots", type=int, default=12, help="max shots per batch (default 12)")
    ap.add_argument("--context", type=int, default=3, help="reference lines before/after each batch")
    ap.add_argument("--force", action="store_true", help="overwrite an existing manifest/batches")
    a = ap.parse_args()

    ep = a.episode.resolve()
    out = ep / OUTPUT_DIRNAME
    manifest_path = out / "input_manifest.csv"
    if manifest_path.exists() and not a.force:
        print(f"{manifest_path} already exists; use --force to rebuild it.", file=sys.stderr)
        return 2

    rows, src_path = load_dialogue(ep)
    problems: list[str] = []
    warnings: list[str] = []

    image_map = {}
    if (ep / "image_map.csv").exists():
        for r in read_csv(ep / "image_map.csv"):
            image_map[r["image"]] = r

    # Assign line IDs: <shot_id>-<NN>, in original order.
    per_shot = Counter()
    manifest = []
    prev_shot = None
    seen_order = []
    for i, r in enumerate(rows, 1):
        shot = (r.get("image") or "").strip()
        if not shot.isdigit():
            problems.append(f"row {i}: image/shot id '{shot}' is not numeric")
        if shot != prev_shot:
            if shot in seen_order:
                problems.append(f"row {i}: shot {shot} appears again after other shots (non-contiguous)")
            seen_order.append(shot)
            prev_shot = shot
        per_shot[shot] += 1
        src = r.get("source_zh", "")
        m = image_map.get(shot, {})
        manifest.append({
            "seq": str(i),
            "shot_id": shot,
            "line_id": f"{shot}-{per_shot[shot]:02d}",
            "image": shot,
            "image_path": find_image(ep / "images", shot),
            "speaker": r.get("speaker", ""),
            "source_zh": src,
            "cell": m.get("cell", ""),
            "scene": m.get("scene", ""),
            "pause_count": str(count_pause_zh(src)),
            "est_zh_seconds": str(est_zh_seconds(src)) if src.strip() else "0",
            "source_file": src_path.name,
            "source_row": str(i + 1 if src_path.suffix == ".csv" else i),
        })

    if seen_order != sorted(seen_order, key=lambda s: int(s) if s.isdigit() else 0):
        warnings.append("shot ids are not in ascending numeric order; original order is kept as-is")
    missing_img = [m["shot_id"] for m in manifest if not m["image_path"]]
    if missing_img:
        problems.append(f"missing image for shots: {', '.join(sorted(set(missing_img)))}")
    if image_map:
        unmapped = sorted({m['shot_id'] for m in manifest} - set(image_map))
        if unmapped:
            warnings.append(f"shots not in image_map.csv: {', '.join(unmapped)}")
    if (ep / "images").exists():
        all_imgs = {p.stem for p in (ep / "images").iterdir() if p.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp")}
        orphan = sorted(all_imgs - set(seen_order))
        if orphan:
            warnings.append(f"images with no dialogue row (add an empty row if they are silent shots): {', '.join(orphan)}")

    glossary = read_csv(ep / "glossary.csv") if (ep / "glossary.csv").exists() else []
    pending_terms = [g["zh"] for g in glossary if not (g.get("en") or "").strip()]

    # Batches: group consecutive shots by scene, split long scenes.
    scenes: "OrderedDict[str, list[str]]" = OrderedDict()
    for shot in seen_order:
        key = image_map.get(shot, {}).get("scene") or "ALL"
        scenes.setdefault(key, [])
        if not scenes[key] or scenes[key][-1] != shot:
            scenes[key].append(shot)
    groups: list[tuple[str, list[str]]] = []
    for scene, shots in scenes.items():
        for chunk in split_scene(shots, a.max_shots):
            groups.append((scene, chunk))

    batches_dir = out / "batches"
    batches_dir.mkdir(parents=True, exist_ok=True)
    if a.force:
        for old in batches_dir.glob("batch_*.json"):
            old.unlink()
    idx_by_line = {m["line_id"]: k for k, m in enumerate(manifest)}
    batch_index = []
    for b, (scene, shots) in enumerate(groups, 1):
        shot_set = set(shots)
        focus = [m for m in manifest if m["shot_id"] in shot_set]
        first, last = idx_by_line[focus[0]["line_id"]], idx_by_line[focus[-1]["line_id"]]
        ref = lambda m: {"line_id": m["line_id"], "source_zh": m["source_zh"]}  # noqa: E731
        bid = f"batch_{b:02d}"
        dump_json(batches_dir / f"{bid}.json", {
            "batch_id": bid,
            "episode": ep.name,
            "scene": scene,
            "instructions": "Translate focus_lines only. context_before/context_after are REFERENCE ONLY. "
                            "See prompts/01_translate_batch.md in the narration-localization skill.",
            "images": sorted({m["image_path"] for m in focus if m["image_path"]}),
            "context_before": [ref(m) for m in manifest[max(0, first - a.context):first]],
            "focus_lines": [{k: m[k] for k in ("shot_id", "line_id", "image_path", "speaker", "source_zh", "pause_count")}
                            for m in focus],
            "context_after": [ref(m) for m in manifest[last + 1:last + 1 + a.context]],
        })
        batch_index.append((bid, scene, shots[0], shots[-1], len(focus)))

    write_csv(manifest_path, manifest, MANIFEST_FIELDS)

    rep = [f"# Prepare report: {ep.name}", "",
           f"- Source: `{src_path.name}` ({len(manifest)} lines, {len(seen_order)} shots)",
           f"- Multi-line shots: {sum(1 for v in per_shot.values() if v > 1)}",
           f"- Lines with （停）: {sum(1 for m in manifest if m['pause_count'] != '0')}",
           f"- Empty (silent) lines: {sum(1 for m in manifest if not m['source_zh'].strip())}",
           f"- Glossary terms: {len(glossary)} (pending English: {', '.join(pending_terms) or 'none'})",
           f"- Batches: {len(batch_index)} (max {a.max_shots} shots, context ±{a.context} lines)", "",
           "## Problems (must fix before translating)", ""]
    rep += [f"- {p}" for p in problems] or ["- none"]
    rep += ["", "## Warnings", ""] + ([f"- {w}" for w in warnings] or ["- none"])
    rep += ["", "## Batches", "", "| batch | scene | shots | lines |", "|---|---|---|---|"]
    rep += [f"| {b} | {s} | {f}–{l} | {n} |" for b, s, f, l, n in batch_index]
    (out / "prepare_report.md").write_text("\n".join(rep) + "\n", encoding="utf-8")

    print("\n".join(rep[:12]))
    print(f"\nWrote {manifest_path.relative_to(ep)}, {len(batch_index)} batches, prepare_report.md")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
