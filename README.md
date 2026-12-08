# Milo Rain Lantern Formula v3

Scene-locked animation formula entry for the make.fun bounty
"Scene-Locked: The Milo Animation Formula". One reusable prompt formula
locks a single cat design (Milo) and one rainy 1950s set across four
timed scenes, with a locked sound bed and a concrete Midjourney /
Runway / DaVinci workflow. v3 evolves v2: every scene is image-to-video
from one hero frame (seed 77), and the lantern hum runs unbroken S2-S4.

Bounty: https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d

[![make.fun](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/haidildariell/milo-rain-lantern-formula-v3/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/haidildariell/milo-rain-lantern-formula-v3/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

## Run

```sh
OUTPUT_DIR=/tmp/milo-out python3 main.py
```

Writes `entry.txt` — the final entry text (978 bytes UTF-8).

## Entry text

```text
MILO FORMULA: LOCK-A + LOCK-B + HERO + ACTION + CAMERA + LIGHT + SOUND.
LOCK-A CAT (verbatim): 'Milo, plump orange tabby #E8823A, cream chest, green eyes, white socks, navy collar, brass bell, body:head 1.6:1.'
LOCK-B SET (verbatim): 'Wet 1950s cobbles, teal dusk #0E3A3A, one rain lantern, amber #FFB347.'
HERO: one frame, seed 77, image-to-video ref all scenes.
S1 0-8s: Milo hunched under awning, rain. Wide, static, motion 3.
S2 8-18s: Milo touches lantern, glow rises, rim-light. Close-up push-in, motion 4.
S3 18-30s: lantern floats, amber vs teal. Dolly-in, motion 4.
S4 30-45s: Milo walks under lantern, street glows. Crane back, motion 5.
SOUND (45s bed, no dialogue): rain -12dB; hum 120Hz sine -18dB S2-S4 unbroken; cello D minor, 72 BPM; purr S4.
TOOLS: Midjourney v6.1 --ar 16:9 --seed 77 --style raw; Runway Gen-4; DaVinci, LUT teal/amber, -14 LUFS, 24fps.
QC: check each scene vs hero - design, lantern amber, rain continuity. Drift? Re-roll first frame, seed 77.
```
