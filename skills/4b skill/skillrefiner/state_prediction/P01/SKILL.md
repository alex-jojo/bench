```markdown
---
name: p01-next-state
description: Predict the complete state after one action.
---

## Transition rules

1. **Self-toggling**: Clicking any button toggles its own cell's value (0→1 or 1→0) regardless of glyph.
2. **State-dependent toggle**: If the clicked cell is 0, toggle it to 1; if it is 1, leave it unchanged.
3. **Glyph-specific neighbor effects**: 
   - Glyph g1: When clicked cell is 1, toggle it and its down neighbor.
   - Glyph g2: When clicked cell is 1, toggle it and its right neighbor.
   - Glyph g3: When clicked cell is 1, toggle it and its left neighbor.

**Guardrails**: 
- Transition rules are determined solely by the clicked cell's pre-click state (0/1) and glyph type, not by other factors.
- Same-glyph buttons share identical rules across all instances.
```