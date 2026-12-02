```markdown
---
name: p11-next-state
description: Predict the complete state after one action.
---

## Transition rules
When a cell is clicked:
- If the glyph is g1: Toggle the clicked cell and the cell directly below it (if it exists) only if the clicked cell was 0 before the click. Otherwise, toggle only the clicked cell.
- If the glyph is g2: Toggle the clicked cell itself regardless of its state or neighboring cells.
- If the glyph is g3: Toggle the clicked cell and the cell directly to the right (if it exists) only if the clicked cell was 0 before the click. Otherwise, toggle only the clicked cell.

Apply all changes simultaneously using the original board. Clip at board boundaries, keep every other cell unchanged, and do not trigger chained clicks.
```