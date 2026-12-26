---
name: p07-next-state
description: Predict the complete state after one action.
---
## Transition rules

### Glyph-specific rules

**g1**: Clicking toggles the clicked cell only (0↔1). No neighbor changes.

**g2**: Clicking toggles the clicked cell only (0↔1). No neighbor changes. (Note: H17 step 5 shows F (g2, 1) flipping F and I, conflicting with this rule. This exception remains unresolved.)

**g3**: 
- When clicked on **0**, flip the clicked cell and its **right neighbor** (if in bounds). 
- When clicked on **1**, flip the clicked cell and its **left neighbor** (if in bounds). 

### Key Observations

- **g3 conflicts**: 
  - H19 step 4: D (g3, 0) flips D and E (right neighbor). 
  - H19 step 5: B (g3, 0) flips B and A (left neighbor). 
  - H01: B (g3, 1) flips B and A (left neighbor). 
  - H08: E (g3, 0) flips E and D (left neighbor). 
  - H17 step 5: F (g2, 1) flips F and I (down neighbor), conflicting with g2 rules.

- **g2 consistency**: H08, H11, H19 steps 1-3 show g2 toggling only the clicked cell. H17 step 5 is an unresolved exception.

- **g1 consistency**: All positive traces (H08, H11, H19) show g1 toggling only the clicked cell.

### Simultaneous Updates

- All changes occur simultaneously using the original board state. 
- Neighbors are clipped at board boundaries (no out-of-bounds updates). 
- No chained clicks are triggered by this action.

### Unresolved Effects

- **g3 direction ambiguity**: Some traces (e.g., H19 step 5) show left neighbor flips for g3 on 0, conflicting with the right-neighbor rule. This may indicate position-dependent behavior (e.g., column 1 flips right, column 2 flips left, etc.), but no explicit rule is provided.
- **g2 down neighbor effect**: H17 step 5 shows F (g2, 1) flipping I (down neighbor), which is not explained by the current rule.
