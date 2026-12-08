# Best AI Shorts Formula — Lock Hook, Caption & Retention

[![make.fun · u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![rank](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/rzqandi/ai-shorts-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![reward](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/rzqandi/ai-shorts-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)

Entry for make.fun's **Best AI Shorts Formula** bounty ($2, 3 paid places).
A compact, repeatable formula for AI Shorts of 60 seconds or under, applied
beat by beat to the example Short *"I Let My AI Farm a Testnet While I Slept"*.

## Entry (269 characters)

> 0-2s: alarm CU, 'AI earned while I slept', VO same, loop 'what broke at 05:00?' Caps: word-by-word, Anton, white, yellow $/nums, bottom. Beats: 0-2 hook, 2-8 bal, 8-18 agent 02:00/03:30/05:00, 18-24 fail, 24-30 bal+next Q. Tools: GPT, 11Labs 1.1x, CapCut, 1080x1920/30.

## How to run

```bash
python3 main.py            # writes the entry to /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py   # or a custom output directory
```

`main.py` is deterministic, has no dependencies and makes no network calls.

## What the formula locks

- **Hook (0–2s):** alarm close-up, the on-screen line "AI earned while I
  slept" spoken as voiceover too, and the open loop "what broke at 05:00?"
  planted before the viewer can swipe.
- **Captions:** word-by-word, Anton, white with dollar amounts and numbers
  highlighted yellow, bottom placement — readable at a glance, numbers pop.
- **Retention:** a 30-second beat map (hook → balance → agent log at
  02:00/03:30/05:00 → the failure → final balance + tomorrow's question),
  with the failure as the mid-video re-hook and the final question looping
  into the next Short in the series.
- **Tool chain:** GPT for the script, ElevenLabs voice at 1.1x, CapCut
  captions, 1080x1920 at 30fps — the same settings every day, so the
  formula reruns tomorrow and produces the same kind of Short.
