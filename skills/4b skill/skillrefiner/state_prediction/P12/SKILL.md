```markdown
---
name: p12-next-state
description: Predict the complete state after one action.
---

## Transition rules
For g1: Clicking toggles the cell and the cell directly below.\nFor g2: Clicking toggles the cell and adjacent cells in the same row (left and right).\nFor g3: Clicking toggles the cell and the cell directly to the right, with boundary clipping applied.\n\n**Note**: Transition rules are determined strictly by the glyph type and position, not the cell's pre-click value (0/1).\n```