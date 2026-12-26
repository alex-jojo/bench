---
name: p04-next-state
description: Predict the complete state after one action.
---
## Transition rules
### Glyph-specific rules
**g1**:
- Always flips the clicked cell (regardless of its value). 
- **Exception**: H12 step 5 shows clicking g1 (I) on 1 flipped right neighbor H (0→1), but this contradicts most observations (H04, H18) where g1 only flips self. This remains unresolved.

**g2**:
- When clicked as **0**: flips the clicked cell and its **right neighbor** (if exists). 
- When clicked as **1**: flips only the clicked cell. 
- **Conflict**: H09 step 5 shows clicking g2 (B) on 1 flipped B, A, and C, contradicting the rule. This is unresolved.

**g3**:
- When clicked as **0**: flips the clicked cell and its **left neighbor** (if exists). 
- When clicked as **1**: flips only the clicked cell. 
- **Conflict**: H12 step 3 shows clicking g3 (C) on 1 flipped B (left) and I (down-right), contradicting the rule. H19 step 1 shows clicking g3 (C) on 0 flipped B (left) and E (down), suggesting potential additional effects. These are unresolved.

### General rules
- All changes occur **simultaneously** using the **original** board state.
- **Boundaries**: Neighbors outside the grid are ignored (e.g., column 1 has no left neighbor).
- **No chained clicks**: Only the initial click is processed.
- **Unchanged elements**: Cells not affected by the rule remain in their original state.

### Example transitions
**Case 1**: Clicking g2 (B) as 1 (value=1)
- Flips B only (no neighbor changes). 
- **Support**: H04, H18, H14-3.

**Case 2**: Clicking g3 (C) as 0 (value=0)
- Flips C and B (left neighbor). 
- **Support**: H07 step 3, H10 step 3, H18 step 1.

**Case 3**: Clicking g1 (I) as 1 (value=1)
- Flips I only (right neighbor I is out of bounds). 
- **Support**: H04, H18 step 3, H19 step 4.

### Unresolved conflicts
- g1: H12 step 5 (flips right neighbor on 1) vs. H04, H18 (flips only self on 1). 
- g2: H09 step 5 (flips left and right on 1) vs. H04, H18 (flips only self on 1). 
- g3: H12 step 3 (flips left and down-right on 1) vs. H07, H10 (flips only self on 1). 
- g3: H19 step 1 (flips left and down on 0) vs. H07, H10 (flips only left on 0).