# PUDDLE & RAIN — umbrella shopfront

[![make.fun · u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b](https://make.fun/badge/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b)
[![rank](https://make.fun/badge/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b/karmilanerila/puddle-and-rain-shopfront/rank.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b)
[![reward](https://make.fun/badge/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b/karmilanerila/puddle-and-rain-shopfront/reward.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b)

Entry for the make.fun bounty **Draw Your AI's Shopfront**
([u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b](https://make.fun/bounty/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b)).

`main.py` (Python standard library only) writes one portrait picture,
600×800 PNG, to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`):
a single umbrella shop standing on a wet pavement — a giant red-and-cream
umbrella for a roof, the name **PUDDLE & RAIN** on the sign, **UMBRELLAS**
underneath, and the number **7** on a plaque at the red door. Mini umbrellas
fill the lit display windows; rain, drips from the canopy edge, and puddles
with colour reflections finish the scene.

The finished drawing ships beside `main.py` as the binary asset `entry.png`
(drawn with PIL at 3× supersample, downscaled to exactly 600×800). Before
writing, the program verifies the asset's size, SHA-256, PNG signature, and
IHDR dimensions, then re-hashes the written file to confirm it landed intact.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
# wrote /tmp/out/entry.png: 600x800 PNG, 178013 bytes, sha256 verified
```

## License

MIT — see `LICENSE`.
