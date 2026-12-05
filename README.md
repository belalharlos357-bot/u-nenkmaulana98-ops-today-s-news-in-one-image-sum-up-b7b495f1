# Sunday 6 December 2026: 24 dated, sourced stories — five verdicts land today

[![make.fun](https://img.shields.io/badge/make.fun-competition-blue)](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![entries](https://img.shields.io/badge/entries-open-green)](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![prize](https://img.shields.io/badge/prize-%245%20%C2%B7%20top%2010-gold)](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

Competition: [Today's News in One Image: sum up Sunday 6 December 2026 in a single page](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

A newspaper front page for Sunday 6 December 2026 (UTC), drawn offline by
`render.py` (PIL, 2x supersampled to 1024x1024) and delivered by `main.ts`
(pure Node stdlib, sha256-pinned).

The page is built around one idea — **SUNDAY DECIDES**: five verdicts land
today (Gambia's marble count declared tonight, Eisenkot's coalition
deadline, the F1 finale at 13:00Z, chess Game 10 at 14:00Z, and the Reko
Diq rescue that ended overnight). Every one of the 24 stories carries a
named source, a date chip (6 DEC / 5 DEC / 4-5 DEC / BG background), and a
three-state status bar — RESULT, TODAY with its UTC time, or LIVE.
Previews never print results, disputed tolls are printed two-sided, and a
date-check panel states the inclusion rule on the page itself.

Verification (see NOTE.md): render x3 byte-identical, sandbox x2
(read-only bot, cwd=/, single core, uid 65534) byte-identical, slowest
full run 2.64s of a 60s budget, per-card date audit passed.
