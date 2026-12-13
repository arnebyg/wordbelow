# Clear bonus by moves on today's board (13 December 2026)

The owner's rule, replacing the fixed clear bonus on today's board (and an earlier day's board from the archive):

    bonus = max(30, 50 + 10 × (ceil(tiles / 5) − moves))

given only when a word clears the board (the last tile into the pocket still gives nothing). A move is a word or a
tile into the pocket; a hint is not. Duels (+20) and all other solo games (+50) are unchanged.
Constants in `public/logic.js`: `CLEAR_PER` 5, `CLEAR_STEP` 10, `CLEAR_FLOOR` 30.

Example, 87 tiles: the limit is 18 moves. 14 moves give +90, 18 give +50, 21 or more give +30.

## Why these numbers

Simulated 13 December 2026 with four robot players on today's boards (40–50 days × 3 letter sets each; Norwegian,
English, Danish, French; 2,160 games, 21 % cleared). Robots: *kort* (best word of 2–3 letters), *middels* (best of
3–5, the player the daily boards were chosen with), *lang* (always the longest word), *fri* (best-scoring word).

Moves when clearing, against the limit tiles / 5:

| player | median | range |
|---|---|---|
| kort | 10–11 over | 6 to 15 over |
| middels | at the limit | 0 to 3 over |
| lang | 3 under | 8 under to 3 over |
| fri | 2–3 under | 8 under to 2 over |

So the limit gives a 3–5-letter player about the old 50; the floor is what a short-word player gets; the step is
what fast clearing is worth. With step 10, floor 30, limit tiles / 5: mean bonus when clearing 66 (was 50), median
65, highest 130; *kort* gets 30, *lang*/*fri* 80/75 in median.

Who wins a board hardly moves under any setting tried (step 5–20, floor 10–30, limit tiles / 4–5): *lang* and *fri*
win 93 % of boards today and 94–96 % with the rule. A move saved is now worth about 25 points when clearing (the
length bonus already gave 15), against about 42 points for a good player's average word.

A rule that only added to the fixed 50 (and one that gave 0 for a slow clear) was tried and set aside: with no floor
a slow clear is worth about the same as stopping one tile short, so clearing stops paying.

Robots don't plan; real players will spread more, in how often they clear and in how few moves.
