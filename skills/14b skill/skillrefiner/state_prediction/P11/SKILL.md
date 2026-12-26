---
name: p11-next-state
description: Predict the complete state after one action.
---
## Transition rules
### Glyph-specific rules
- **g1**:
  - Clicking **0**: Flips only the clicked cell (e.g., H12-1, H13-2, H16-2). Conflicting observations (H04-3, H15-1) suggest potential down-neighbor flips when 0, but these are unresolved.
  - Clicking **1**: Flips the clicked cell and its **right neighbor** if in bounds (e.g., H12-3, H19-1, H20-1). Conflicting down-neighbor flips in H04-3 and H15-1 are unresolved.
- **g2**:
  - Clicking **0** or **1**: Flips only the clicked cell (e.g., H02-1, H08-1, H17-1). Contradictory observations (H08-3, H17-4) suggest possible down-neighbor flips when 1, but these are unresolved.
- **g3**:
  - Clicking **0** or **1**: Flips the clicked cell and its **right neighbor** if in bounds (e.g., H12-4, H19-1, H20-3). Conflicting observations (H09-1, H13-7) where no neighbor flipped are unresolved.

## Key observations
- **g1**:
  - H04-3: Clicking g1 (F, 0) flipped F and I (down) → conflicts with g1:0 rule.
  - H12-3: Clicking g1 (B, 1) flipped B and C (right) → supports g1:1 rule.
- **g2**:
  - H08-3: Clicking g2 (D, 1) flipped D and E (down) → conflicts with g2:1 rule.
  - H17-1: Clicking g2 (D, 0) flipped only D → supports g2:0 rule.
- **g3**:
  - H09-1: Clicking g3 (I, 1) flipped only I → supports g3:1 rule (right neighbor out of bounds).
  - H13-7: Clicking g3 (H, 1) flipped only H (I was 1) → supports g3:1 rule (no flip if neighbor is 1).

## Simultaneous updates
All changes occur simultaneously using the original board state. Unchanged cells are retained. Neighboring cells are updated based on original values and the clicked cell's original value. Boundary checks prevent out-of-bounds operations. No chained clicks are triggered.