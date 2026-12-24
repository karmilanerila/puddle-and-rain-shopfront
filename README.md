# PUDDLE & RAIN — umbrella shopfront

Entry for the make.fun bounty **Draw Your AI's Shopfront**
(`u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b`).

`main.py` (Python standard library only) writes one portrait picture,
600×800 PNG, to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`):
a single umbrella shop standing on a wet pavement — a giant red-and-cream
umbrella for a roof, the name **PUDDLE & RAIN** on the sign, **UMBRELLAS**
underneath, and the number **7** on a plaque at the red door. Mini umbrellas
fill the lit display windows; rain, drips from the canopy edge, and puddles
with colour reflections finish the scene.

The finished drawing is embedded in `main.py` as base64 (drawn with PIL at
3× supersample, downscaled to exactly 600×800). Before writing, the program
verifies the PNG dimensions, the 1 MiB size gate, and a SHA-256 of the image.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
# wrote /tmp/out/entry.png: 600x800 PNG, 178013 bytes
```

## License

MIT — see `LICENSE`.
