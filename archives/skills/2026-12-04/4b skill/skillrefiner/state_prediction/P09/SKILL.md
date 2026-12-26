```markdown
---
name: p09-next-state
description: Predict the complete state after one action.
---

## Transition rules
- Clicking any cell toggles its own state (0↔1) regardless of glyph type
- g1: If clicked cell is 1, toggle itself and cell directly below; if 0, toggle only itself
- g2: If clicked cell is 1, toggle itself and cells to left/up; if 0, toggle only itself
- g3: If clicked cell is 0, toggle only itself; if 1, toggle itself and cell to the right

## Guardrails
- Do not infer rules for glyphs with zero recorded interactions
- Transition rules are determined solely by clicked cell's state (0/1) at time of click
```