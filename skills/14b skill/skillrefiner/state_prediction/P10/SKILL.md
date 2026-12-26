---
name: p10-next-state
description: Predict the complete state after one action.
---
## Transition rules
### Glyph-specific behavior
- **g1** (all values):
  - Toggle only the clicked cell (0↔1). No neighbor effects.
- **g2** (value=1):
  - Toggle the clicked cell and its right neighbor (if within bounds).
- **g2** (value=0):
  - Toggle only the clicked cell. No neighbor effects.
- **g3** (all values):
  - Toggle the clicked cell and its left neighbor (if within bounds). No other effects.

### Example scenarios
- Clicking **g3** at (3,3) (I) with value 1: toggles I and H (left neighbor).
- Clicking **g2** at (2,2) (E) with value 1: toggles E and F (right neighbor).
- Clicking **g1** at (1,2) (B) with value 0: toggles only B.

### Unresolved conditions
- **g2** (value=1) when right neighbor is out of bounds (e.g., column 3) only toggles self.
- **g3** (value=1) when left neighbor is out of bounds (e.g., column 1) only toggles self.
