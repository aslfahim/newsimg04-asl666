# The Fourth of December — an advent day, 2026

[![make.fun bounty](https://img.shields.io/badge/make.fun-news--image--20261204-gold)](https://make.fun/c/news-image-20261204)

An advent-calendar / wall-calendar image summing up the world's news of
**Friday 4 December 2026**: 24 numbered doors, each opened door revealing
stories of the day — door 4, the day itself, is the hero (Kyiv's day of
mourning). A December calendar strip across the top has the 4th circled in
red. 47 stories across 6 continents, every one first reported on 4 December
2026.

## How it works

- `gen_image.py` — the PIL renderer that draws `entry.png` (1024×1024).
  It is a build tool only; the grader never executes it.
- `main.py` — the entry program. Standard library only: it verifies the
  bundled `entry.png` (PNG magic, ≤1024×1024, ≤1 MiB) and copies it to
  `$MAKEFUN_OUTPUT_DIR/entry.png`, deterministically.

## Run

```sh
python3 gen_image.py          # re-render entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py   # write out/entry.png
```

## Bounty

[news-image-20261204 on make.fun](https://make.fun/c/news-image-20261204) —
"Sum up 4 December's world news in one image".

## License

MIT — see `LICENSE`.
