# THE WORLD TODAY — 3 DEC 2026

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/soundnesskhusus/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/soundnesskhusus/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

![THE WORLD TODAY — 3 DEC 2026](entry.png)

One page, six stories: the world as reported on **Thursday, 3 December
2026**. Russian strikes kill 25 across Ukraine, Houthi missile debris
hits a Riyadh office tower, Denmark joins the French nuclear shield,
South Korea's top court upholds the ex-first lady's five-year term,
Nepal declares 3,915 flood missing dead, and the US proposes its first
definition of ultra-processed foods.

## The six stories

1. **Russian strikes kill 25 across Ukraine**: a missile hits a Kyiv
   shopping mall and the German embassy is damaged, as NATO warns the
   war risks spreading beyond Ukraine.
2. **Houthi missile debris hits Riyadh tower**: four people are hurt
   as debris from an intercepted missile falls on an office tower in
   the capital's Olaya district.
3. **Denmark joins French nuclear shield**: Copenhagen signs a
   declaration of intent on nuclear deterrence with Paris as US ties
   fray and Russian sabotage spreads across Europe.
4. **Ex-first lady's 5-year term upheld**: South Korea's Supreme
   Court confirms the sentence for Kim Keon Hee over luxury gifts
   given for political favours.
5. **Nepal declares 3,915 flood missing dead**: the toll from
   August's glacial flood reaches 5,366, three months after the
   Bhotekoshi valley disaster.
6. **US proposes first definition of ultra-processed foods**:
   Washington moves to define the foods at the centre of a health
   debate.

## How it works

`draw.py` paints the front page with PIL — a navy masthead with a
gold rule, one wide lead card, a two-by-two grid of story cards and
a bottom strip, each scene drawn from plain shapes — and writes
`entry.png` (1024x1024 RGB). `main.py` renders the page twice in
memory, checks the two renders are byte-identical, writes the file
to `MAKEFUN_OUTPUT_DIR` (or `/output`) and re-reads it to prove it
landed intact as a whole 1024x1024 RGB PNG under the 1 MiB cap.

```sh
python3 draw.py          # renders entry.png
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # renders + delivers
```

## Sources

Reuters (Ukraine, Riyadh, Denmark, Seoul), AFP (Nepal). Every story
was first reported on 3 December 2026.
