# Subtitle validation

- Date: 2026-12-21
- Result: **PASS** — 0 errors, 2 warnings
- Timing: {'VERIFIED': 204} — PENDING means text drafts only; no SRT/VTT may be published.
- Reading-speed warnings use the ESTIMATED English dub length, not measured audio.
- Structure only: meaning, humor and native fluency come from the review pass (AI review is not native-speaker review).

| locale | lines | cues | est. cps over | review | translator(s) |
|---|---|---|---|---|---|
| ja-JP | 204 | 387 | 0 | NOT_REVIEWED 1, PASS 371, REVISE 15 | claude-subagent-ja-JP, claude-subagent-ja-JP-p2, claude-subagent-ja-JP-p3, claude-subagent-ja-JP-p4 |
| de-DE | 204 | 401 | 0 | NOT_REVIEWED 1, PASS 369, REVISE 31 | claude-subagent-de-DE, claude-subagent-de-DE-p2, claude-subagent-de-DE-p3, claude-subagent-de-DE-p4 |
| es-419 | 204 | 404 | 2 | PASS 387, REVISE 17 | claude-subagent-es-419, claude-subagent-es-419-p2, claude-subagent-es-419-p3, claude-subagent-es-419-part04 |

## Errors

- none

## Warnings

- es-419 135-01.1: est. 21.2 cps > 20 (ESTIMATED from dub length, not measured)
- es-419 144-01.1: est. 32.5 cps > 20 (ESTIMATED from dub length, not measured)
