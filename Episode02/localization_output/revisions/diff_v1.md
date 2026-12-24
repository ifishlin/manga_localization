# Change impact vs v1 (2026-12-22)

## 1. Chinese changes

| kind | old id | new id | old | new | possible callbacks |
|---|---|---|---|---|---|
| content | 016-01 | 016-01 | 其實呢，它是一顆小行星，叫做 Chicxulub，念作「希克蘇魯伯」。 | 其實呢，它是一顆小行星，叫做「希克蘇魯伯」，在馬雅語裡，有人說是「惡魔的尾巴」。 | 139-02 |
| content | 017-01 | 017-01 | 而它會斜斜地，從東北邊衝下來，撞在今天墨西哥的猶加敦半島。 | 而它會斜斜地，從東北邊衝下來，撞進一片淺海，就是今天墨西哥的猶加敦半島。 |  |
| added |  | 130-03 |  | 植物長不出來，吃植物的恐龍先餓死，吃肉的恐龍也跟著沒東西吃。 |  |

kinds: content = meaning may change (retranslate); pause = （停） count changed (retranslate, re-place break); punct = punctuation only (no retranslation, check delivery); added/removed = line inserted/deleted.

## 2. English dub

- Retranslate: 016-01, 017-01, 130-03
- Remove: none
- Punctuation-only (keep English, check): none
- English edited directly (Chinese unchanged): none

## 3. TTS clips to regenerate

- 016-01 [WAITING_FOR_TRANSLATION] 
- 017-01 [WAITING_FOR_TRANSLATION] 
- 130-03 [WAITING_FOR_TRANSLATION] 

Regenerate only these clips with the same voice and settings; listen to each with its neighbours.

## 4. Subtitles

- **de-DE**: retranslate 016-01.1, 017-01.1, 017-01.2; new lines 130-03; remove –; check against changed English –
- **es-419**: retranslate 016-01.1, 017-01.1, 017-01.2; new lines 130-03; remove –; check against changed English –
- **ja-JP**: retranslate 016-01.1, 017-01.1, 017-01.2; new lines 130-03; remove –; check against changed English –

## 5. Timing

- Every cue from 016-01 on needs new timing from the new audio (text unchanged); rebuild with build_subtitle_master.py --timing, then assemble_subtitles.py --fps.
