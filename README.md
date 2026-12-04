# THE WORLD TODAY — EVENING EDITION, 4 DEC 2026

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/soundnesskhusus/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/soundnesskhusus/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

![THE WORLD TODAY — EVENING EDITION, 4 DEC 2026](entry.png)

One page, six stories: the world as reported on **Friday, 4 December
2026**. Edmundo González returns to Venezuela after 27 months in
exile, a fire kills five at Russia's Sarov nuclear centre, Bitcoin
nears $50,000, a fake Macron–Burnham transcript sparks a diplomatic
row, the UN still has no new chief, and a man declared dead in 1999
is detained in Ingushetia.

## The six stories

1. **González comes home after 27 months in exile**: Edmundo
   González lands at Maiquetía on a flight from Spain, greeted by
   María Corina Machado and cheering supporters.
2. **Fire at nuclear centre kills five**: a munitions-line blast
   sparks a fire at Russia's main nuclear weapons centre in Sarov;
   no fissile material was hit and radiation is normal.
3. **Bitcoin nears $50,000 in 28-month low**: down about 15% in two
   days on AI and quantum fears, with record $4bn losses on Thursday.
4. **Fake transcript row escalates**: Britain's ambassador calls the
   alleged Macron–Burnham call "fake" in Moscow; France summons a
   Russian diplomat.
5. **Still no new UN chief as deadline nears**: deadlock on a
   successor to Guterres, whose term ends 31 December; Grynspan
   leads 11–4, blocked by two vetoes.
6. **Declared dead in 1999 — detained in 2026**: the FSB detains
   ex-district chief Amerkhan Izmailov, declared dead in 1999 after
   a 1996 shooting.

## How it works

`draw.py` paints the front page with PIL — a teal masthead, one wide
lead card with a scene banner, two rows of two cards with scene
thumbnails, and a bottom strip, each scene drawn from plain shapes —
and writes `entry.png` (1024x1024 RGB). `main.py` is stdlib-only: it
verifies the pre-built PNG (signature, chunk CRCs, IHDR, IDAT
inflate), copies the exact bytes to `MAKEFUN_OUTPUT_DIR` (or
`/output`), sets the copy to mode 0644, and re-reads it to prove it
landed intact and byte-identical.

```sh
python3 draw.py          # renders entry.png
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # verifies + delivers
```

## Sources

AP (Caracas, United Nations), Reuters (Sarov, Bitcoin, transcript
row), CoinDesk (Bitcoin), Izvestia (Ingushetia). Every story was
first reported on 4 December 2026.
