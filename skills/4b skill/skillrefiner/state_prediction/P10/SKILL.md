---
name: p10-next-state
description: Predict the complete state after one action.
---

## Transition rules

### g1
- Clicking a g1 cell flips its value (0→1 or 1→0) without affecting any neighbors. This applies universally, as confirmed by traces H13, H17, and H19.

### g2
- Clicking a g2 cell flips its value. If the cell was 0 before the click, the right neighbor flips (0→1). If the cell was 1 before the click, the left neighbor flips (0→1). This is supported by H13, H14, and H18.

### g3
- Clicking a g3 cell flips its value. If the cell was 0 before the click, the left neighbor flips (0→1). If the cell was 1 before the click, the left neighbor flips (0→1) and the down neighbor flips (0→1). This is confirmed by H03, H13, and H18.

## Key observations
- Trace H18 confirms g2's rule for right neighbor flip when clicked is 0.
- Trace H13 confirms g3's rule for left neighbor flip when clicked is 1.
- Trace H17 shows all glyphs behave uniformly by flipping the clicked cell without neighbor changes.
- Conflicting traces like H10 (g1 affecting neighbors) are unresolved and may be exceptions or errors.

## Unresolved cases
- The behavior of g1 when clicked is 0 and the cell has a right neighbor (e.g., H10) is unclear and requires further evidence.
- The effect of g3 on down neighbors when clicked is 1 is not fully confirmed in all cases.