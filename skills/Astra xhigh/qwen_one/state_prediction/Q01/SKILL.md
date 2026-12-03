# Q01 — Rearrange six cards after one press

Read the queue front to back. Locate the two cards of the pressed key's color **before** the press. Positions 1–3 form the left half and 4–6 the right. “Earlier” and “later” refer to the two cards' positions. For a move, remove that one card and insert it at the indicated end, preserving the order of all others. For a swap, exchange the two full card IDs in place.

| Key and color | BOTH_LEFT | SPLIT | BOTH_RIGHT |
|---|---|---|---|
| K1, red | Swap reds | Move later red to front | Move earlier red to back* |
| K2, blue | Move later blue to back | Swap blues | Move earlier blue to front* |
| K3, green | Move earlier green to back* | Move later green to back | Swap greens |

- **K1.** In H02 step 1, reds at 1 and 3 exchanged across G72. In H11 step 2, R47 moved from 5 to 1 ahead of the earlier R43. H05 step 2 moved R29 from 4 to 6 while the other red shifted from 6 to 5.
- **K2.** H15 step 3 moved the second blue from 2 to 6. H07 step 1 did the same from 3. H01 step 1 exchanged B7 and B2 at 3 and 6. H02 step 3 brought B79 from 4 to 1 while B12 stayed later in the queue.
- **K3.** H03 step 1 sent G16 from 1 to 6 with both greens on the left. H14 step 1 and H02 step 2 sent the later split green to 6 from 4 and 5 respectively. H04 step 8 swapped greens at 4 and 6 across an intervening blue.

**Evidence limits.** In the starred cells the moved card always occupied the same absolute position: 4 for K1/K2 BOTH_RIGHT, 1 for K3 BOTH_LEFT. Moving the card at that fixed position also fits every observation in the corresponding cell. The color-relative and fixed-position rules differ for a right pair at (5,6) or a left green pair at (2,3). K3 SPLIT with its later green already at 6 was also unobserved; the table predicts an unchanged queue there. A press still costs one action. Both successful and missed goals supply valid before/after pairs.
