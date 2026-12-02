```markdown
---
name: p06-next-state
description: Predict the complete state after one action.
---

## Transition rules
Glyph g1: Toggles clicked cell and right neighbor when cell is 0; toggles only cell when 1.
Glyph g2: Toggles clicked cell and left neighbor when cell is 0; toggles only cell when 1.
Glyph g3: Toggles clicked cell regardless of initial value.

Apply changes simultaneously using original board state. Clip at boundaries; no chained clicks.
```