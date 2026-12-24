"""Shared helpers for the manga localization tools (stdlib only)."""
from __future__ import annotations

import csv
import json
import re
from pathlib import Path

PAUSE_ZH = "（停）"
PAUSE_EN = "(pause)"
OUTPUT_DIRNAME = "localization_output"

# Speech-rate assumptions for ESTIMATES only (not measured audio).
ZH_CHARS_PER_SEC = 4.5
EN_WORDS_PER_SEC = 2.6
PAUSE_SECONDS = 0.6

CJK_RE = re.compile(r"[㐀-鿿豈-﫿]")
ZH_PUNCT_RE = re.compile(r"[\s，。、！？：；「」『』（）《》〈〉…—,.!?:;\"'()\-]")
TXT_LINE_RE = re.compile(r"^\s*(\d+)\s+([^：:]*)[：:]\s*(.*)$")
TXT_EMPTY_RE = re.compile(r"^\s*(\d+)\s*[（(]無對白[)）]\s*$")


def read_csv(path: Path) -> list[dict]:
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path: Path, rows: list[dict], fieldnames: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, quoting=csv.QUOTE_MINIMAL)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in fieldnames})


def load_dialogue(episode: Path) -> tuple[list[dict], Path]:
    """Read dialogue_zh.csv (preferred) or dialogue_zh.txt; keep every value as a string."""
    csv_path = episode / "dialogue_zh.csv"
    txt_path = episode / "dialogue_zh.txt"
    if csv_path.exists():
        rows = read_csv(csv_path)
        for col in ("image", "source_zh"):
            if rows and col not in rows[0]:
                raise SystemExit(f"{csv_path}: missing column '{col}'")
        return rows, csv_path
    if txt_path.exists():
        rows = []
        for n, raw in enumerate(txt_path.read_text(encoding="utf-8-sig").splitlines(), 1):
            if not raw.strip():
                continue
            m = TXT_EMPTY_RE.match(raw)
            if m:
                rows.append({"image": m.group(1), "speaker": "", "source_zh": ""})
                continue
            m = TXT_LINE_RE.match(raw)
            if not m:
                raise SystemExit(f"{txt_path}:{n}: cannot parse line: {raw!r}")
            rows.append({"image": m.group(1), "speaker": m.group(2).strip(), "source_zh": m.group(3).strip()})
        return rows, txt_path
    raise SystemExit(f"No dialogue_zh.csv or dialogue_zh.txt in {episode}")


def count_pause_zh(s: str) -> int:
    return s.count(PAUSE_ZH)


def count_pause_en(s: str) -> int:
    return s.lower().count(PAUSE_EN)


def est_zh_seconds(s: str) -> float:
    body = ZH_PUNCT_RE.sub("", s.replace(PAUSE_ZH, ""))
    return round(len(body) / ZH_CHARS_PER_SEC + count_pause_zh(s) * PAUSE_SECONDS, 1)


def est_en_seconds(s: str) -> float:
    body = re.sub(r"\(pause\)", " ", s, flags=re.I)
    words = re.findall(r"[A-Za-z0-9']+", body)
    return round(len(words) / EN_WORDS_PER_SEC + count_pause_en(s) * PAUSE_SECONDS, 1)


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def dump_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
