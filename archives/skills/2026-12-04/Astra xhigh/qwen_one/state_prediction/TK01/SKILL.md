# TK01 — Predict one valve opening

Compare the indicated pair in the **before** state, left tank first. HIGH means left > right, EQUAL means left = right, and LOW means left < right. Select one change vector from the table. In each tuple the order is **A, B, C, D**, including tanks outside the comparison pair.

| Valve and pair | HIGH | EQUAL | LOW |
|---|---|---|---|
| V1 (A, B) | (+1, 0, +1, 0) | (0, +1, 0, 0) | (−1, +1, −1, 0) |
| V2 (B, C) | (0, +1, 0, +1) | (0, 0, +1, 0) | (0, −1, +1, −1) |
| V3 (C, D) | (+1, 0, +1, 0) | (0, 0, 0, +1) | (−1, 0, −1, +1) |

Add all four entries simultaneously to the original levels. Return each resulting level floored at zero. There is no upper bound. If applying another valve later, compare again using the new levels.

- **V1.** H01 opened HIGH on (8,4,2,3) and reached (9,4,3,3). H09 opened V1 twice on (7,7,5,6), giving (7,8,5,6) under EQUAL and (6,9,4,6) under LOW.
- **V2.** H01 opened HIGH on (9,4,3,3) and reached (9,5,3,4). H05 opened V2 twice on (6,7,7,5), giving (6,7,8,5) under EQUAL and (6,6,9,4) under LOW.
- **V3.** H02 opened HIGH on (8,9,7,2) and reached (9,9,8,2). H04 opened V3 twice on (9,5,10,10), giving (9,5,10,11) under EQUAL and (8,5,9,12) under LOW.

These observations identify all nine vectors at positive starting levels, where clipping cannot hide a decrease. H04 and H09 missed their goals, but their before/after levels still identify the selected valve's effect.
