```markdown
---
name: p08-next-state
description: Predict the complete state after one action.
---

## Transition rules

Glyph g1: Clicking a 1 toggles itself and left neighbor; clicking a 0 toggles only itself.
Glyph g2: Clicking a 0 toggles itself and right neighbor; clicking a 1 toggles only itself.
Glyph g3: Clicking a 0 toggles itself and right neighbor; clicking a 1 toggles only itself.

All transitions apply simultaneously using the original board state before the click. Clip at board boundaries; keep every other cell unchanged. No chained clicks.
```