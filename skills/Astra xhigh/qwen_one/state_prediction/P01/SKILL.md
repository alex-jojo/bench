# P01 — Predict one click

Read the board in rows `ABC / DEF / GHI`. Flip the clicked bit (`0 ↔ 1`). Use its **original** value to decide whether to flip a second bit. Apply the flips simultaneously, skip any neighbor beyond that row's edge, and copy every other bit into the answer in `ABCDEFGHI` order.

## g1 — A, H, I

Flip only the clicked bit for either starting value. In H01, H changed `111100001 → 111100011` and A then changed `111100011 → 011100011`. H13 clicked I twice from opposite values, with a B click in between. Each I click affected I alone.

## g2 — E, F, G

If the clicked bit is 0, flip it alone. If it is 1, also flip the cell immediately to its right. In H08, two E clicks gave `000101001 → 000111001 → 000100001`: the second click flipped both E and F. In H04, G on 1 flipped H from 0 to 1. In H07, G on 1 flipped H from 1 to 0. F is at the right edge, so clicking F changes only F, as in H05.

## g3 — B, C, D

If the clicked bit is 0, flip it alone. If it is 1, also flip the cell immediately to its left. H08 clicked C twice on `000000000 → 001000000 → 010000000`. H12 clicked C on `011010000 → 000010000`, showing that the left neighbor can also turn off. B on 1 flips A (H01). D is at the left edge, so clicking D changes only D (H03).

These rules cover all nine buttons on this board. The terminal reward says whether the recorded goal was met. A missed goal, as in H03 or H04, still supplies click evidence.
