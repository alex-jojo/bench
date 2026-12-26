```markdown
---
name: p04-next-state
description: Predict the complete state after one action.
---

## Transition rules
For each glyph and cell state:
- **g1**: Toggle itself regardless of state.
- **g2**: If cell is 0, toggle itself and the cell directly below; if cell is 1, toggle itself and the cell directly above.
- **g3**: If cell is 0, toggle itself and left neighbor; if cell is 1, toggle itself only.

Apply all changes using pre-click state. Clip at board boundaries, ensure no out-of-bounds neighbors, and do not trigger chained clicks.
```