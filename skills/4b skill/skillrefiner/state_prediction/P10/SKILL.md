```markdown
---
name: p10-next-state
description: Predict the complete state after one action.
---

## Transition rules
When a cell is clicked:
1. Check its pre-click state (0/1)
2. Apply glyph-specific rules based on the glyph and pre-click state:
   - g1: Toggle cell and right neighbor if cell is 0; toggle cell only if 1
   - g2: Toggle cell and right neighbor regardless of state
   - g3: Toggle cell and left neighbor if cell is 0; toggle cell only if 1
3. If no observed transition exists for a glyph, do not apply any changes to the cell or its neighbors.
```