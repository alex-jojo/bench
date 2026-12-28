---
name: p01-next-state
description: Predict the complete state after one action.
---
# Transition Rules

## Glyph g1
- Clicking a cell flips its value (0→1 or 1→0). Neighbors remain unchanged. This is confirmed by traces H01, H02, H08, H10, H12, H16, H20 where all glyph clicks resulted in self-flips with no neighbor changes.

## Glyph g2
- Clicking a cell flips its value (0→1 or 1→0). Neighbors remain unchanged. This is supported by traces H01, H02, H08, H10, H12, H16, H20, and H18 (where g2(E) flips to 0 with no neighbor changes). Note: H18 shows g2(E) flipping to 0 with neighbors B/D/F unchanged, consistent with no neighbor effects.

## Glyph g3
- Clicking a cell flips its value (0→1 or 1→0). Neighbors remain unchanged. This is confirmed by traces H01, H02, H08, H10, H12, H16, H20, and H11 (where g3(C) flips to 0 with no neighbor changes). Note: H11 shows g3(C) flipping to 0 with no neighbor changes, consistent with no neighbor effects.

## Neighbor Table
- For all glyphs, the neighbor_table is [0,1,0,0] when clicked is 0 (00→0, 01→1, 10→0, 11→1) and [0,0,0,0] when clicked is 1 (00→0, 01→0, 10→0, 11→0). This is supported by traces H06, H08, H11, H18.

## Boundary and Edge Cases
- Clicking on edge cells (e.g., A, I, G, H) does not affect neighbors, as confirmed by traces H01, H02, H08, H10, H12, H16, H20.

## Unresolved Cases
- g3's rule when clicked is 1 remains unresolved due to conflicting observations in H11 and H17 (e.g., g3(C) flips to 0 with no neighbor changes vs. g3(B) flips to 1 but remains 0 in step 6). Further validation is needed.
---