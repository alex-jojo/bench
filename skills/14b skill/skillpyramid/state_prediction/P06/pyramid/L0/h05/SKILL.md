---
name: state-prediction-p06-h05
description: |
  Skill for Instance P06
---

# Skill for Instance P06

## Glyph g1
**Rule**: Clicking a g1 cell toggles its value (0 ↔ 1).  
**Evidence**:  
- Step 2: Clicking I (g1, value 1) → I becomes 0.  
- Step 4: Clicking I (g1, value 0) → I becomes 1.  
**Application**: When a g1 cell is clicked, its value flips regardless of its previous state. No neighboring cells are affected.

---

## Glyph g2
**Rule**:  
- If the clicked g2 cell is **1**, it becomes **0**.  
- If the clicked g2 cell is **0**, it and its **left neighbor** (if within bounds) become **1**.  
**Evidence**:  
- Step 1: Clicking A (g2, value 1) → A becomes 0. No other changes.  
- Step 3: Clicking C (g2, value 0) → C and B (left neighbor) become 1.  
- Step 5: Clicking A (g2, value 0) → A becomes 1 (no left neighbor to flip).  
**Application**: When clicking a g2 cell:  
1. If the cell is 1, set it to 0.  
2. If the cell is 0, set the cell and its left neighbor (if exists) to 1.  

---

## Glyph g3
**Rule**: Clicking a g3 cell with value **1** sets it to **0**.  
**Evidence**:  
- Step 6: Clicking F (g3, value 1) → F becomes 0.  
**Uncertainty**: No observed case where a g3 cell with value 0 is clicked.  
**Application**: When a g3 cell is clicked:  
- If the cell is 1, set it to 0.  
- If the cell is 0 (untested), the effect is unknown.  

---

## Summary
- **g1**: Toggles the clicked cell (0 ↔ 1).  
- **g2**: Flips the clicked cell (1 → 0) or the cell and its left neighbor (0 → 1).  
- **g3**: Flips the clicked cell (1 → 0) when clicked; behavior for 0 is untested.  

**Unresolved**: The effect of clicking a g3 cell with value 0 remains untested.
