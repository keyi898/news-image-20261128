# 28 November 2026 — The World in One Day

Entry for the make.fun bounty "Sum up 28 November's world news in one image"
(`news-image-20261128`).

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/keyi898/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/keyi898/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

One 1024×1024 PNG sums up Saturday 28 November 2026: a dated header, six
story panels with short labels and simple pictograms, and an "also today"
strip. It is drawn programmatically by `draw.py` (Pillow primitives and
system fonts only — no photographs, no copied artwork) and stays legible
when shrunk to about 300 pixels across.

## The six stories (as reported on 28 Nov 2026)

1. **Afghanistan · Kunar** — an explosion at a mining-explosives depot beside
   a middle school in Asadabad killed at least seven people, most of them
   students, and wounded more than 90 (The Hindu / AP; later counts put the
   toll higher, so the label says "at least 7").
2. **Taiwan** — local elections across 22 cities and counties; the opposition
   Kuomintang held Taipei and New Taipei while China flew warplanes nearby
   (Reuters via The Hindu; Guardian / France 24 via One Turn).
3. **Spain** — a snap general election set for Sunday 29 November, with polls
   putting the conservative People's Party and Vox ahead of Prime Minister
   Pedro Sánchez's Socialists (Guardian, BBC, Al Jazeera via One Turn; SCMP).
4. **Ukraine war** — Russia said its air defences downed 1,246 Ukrainian
   drones overnight; Ukraine reported at least nine civilians killed
   (Straits Times, SCMP, The Hindu via One Turn). The label attributes the
   figure: "Russia says 1,246 downed".
5. **Gulf of Oman** — US forces disabled the Palau-flagged ship Pacific
   Archer, saying it tried to breach the blockade of Iranian ports
   (CBS News, PBS NewsHour, Japan Times via One Turn).
6. **United States** — regulators seized United Fidelity Bank, the biggest
   US bank failure since 2024 (SCMP; Times Now, which put the FDIC's
   estimated loss at $1.83 billion).

Also today: Victoria, Australia, ended 12 years of Labor government as the
Liberal-National Coalition won the state election (Guardian via One Turn),
and the WHO warned that progress against measles has stalled — "it is back"
(SCMP).

## Files

- `main.ts` — Node 22 entry program, standard library only. Copies
  `entry.png` to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`
  when that variable is set). Before copying it self-checks the file:
  PNG signature, IHDR dimensions, size against the 1 MiB / 1024×1024 gate
  limits, and every chunk's CRC32 through to IEND, warning on stderr if
  anything is off. Both grader runs write identical bytes (a straight copy).
- `entry.png` — the image, 1024×1024, well under 1 MiB.
- `draw.py` — the script that drew `entry.png` (kept in the repo so the
  image's origin is reproducible). Needs Python 3 + Pillow and DejaVu fonts;
  it is not run by the grader.
- `LICENSE` — MIT.

## Run it

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out node main.ts
# -> out/entry.png
```

To redraw the image:

```sh
python3 draw.py
```
