```markdown
---
name: p07-next-state
description: Predict the complete state after one action.
---

## Transition rules
- Clicking a g1 or g2 button toggles its own cell
- Clicking a g3 button toggles the cell and the cell directly below it (e.g., B→E, D→G)
- All cells toggle their value (0→1 or 1→0) when clicked, regardless of glyph
- Transition rules apply simultaneously to all affected cells based on pre-click values
- Boundary effects are handled by clipping, with no additional state-dependent variations
- Only glyphs with confirmed transition rules (g1, g2, g3) can have their rules applied
```