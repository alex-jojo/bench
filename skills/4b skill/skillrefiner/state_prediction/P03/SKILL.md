```markdown
---
name: p03-next-state
description: Predict the complete state after one action.
---

## Transition rules
When a glyph is clicked:
- **g1**: If the clicked cell is 1, toggle itself and right/down neighbors. If 0, toggle itself and right neighbor.
- **g2**: If the clicked cell is 1, toggle itself and left/right neighbors. If 0, toggle itself and left/above neighbor.
- **g3**: Toggle only the clicked cell, regardless of its state.

Changes apply simultaneously using original board state. Clip at boundaries, keep every other cell unchanged, and do not trigger chained clicks.
```