---
name: state-prediction-p10-h06
description: |
  Provisional Skill for Instance P10 with toggling delegation
---

# Provisional Skill for Instance P10

## Glyph g1
**Observations**:  
- Clicking g1 cells toggles their value (0 ↔ 1).  
  - Example: Step 2 (click B, value 0 → 1), Step 6 (click D, value 1 → 0), Step 7 (click B, value 0 → 1), Step 8 (click D, value 0 → 1).  

**Rule**:  
When a g1 cell is clicked, [reuse skill: toggle-cell-value | when: cell clicked | provides: toggle self value]. No other cells are affected.  

**Unresolved Cases**:  
- No evidence for chained effects or boundary behavior (e.g., clicking edge cells).  

---

## Glyph g2  
**Observations**:  
- Clicking g2 cells toggles their value (0 ↔ 1).  
  - Example: Step 1 (click F, value 1 → 0), Step 5 (click E, value 0 → 1).  

**Rule**:  
When a g2 cell is clicked, [reuse skill: toggle-cell-value | when: cell clicked | provides: toggle self value]. No other cells are affected.  

**Unresolved Cases**:  
- No evidence for neighbor effects or boundary interactions.  

---

## Glyph g3  
**Observations**:  
- Clicking a g3 cell with value **1** toggles itself and the cell to its **left** (if within bounds).  
  - Example: Step 3 (click A, value 1 → 0; no left neighbor).  
  - Example: Step 4 (click C, value 1 → 0; toggles B from 1 → 0).  

**Rule**:  
When a g3 cell is clicked:  
- If its value is **1**, [reuse skill: toggle-cell-value | when: cell clicked | provides: toggle self value] and toggle the cell **immediately to the left** (if within bounds).  
- If its value is **0**, no changes occur.  

**Unresolved Cases**:  
- No evidence for toggling other directions (e.g., right, down, up) or boundary behavior (e.g., clicking the rightmost column).  

---

## Application Procedure  
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell’s value** (0 or 1) **before** the click.  
3. **Apply the glyph-specific rule** (see above).  
4. **Clip changes at board boundaries** (e.g., no left neighbor for leftmost column).  
5. **Apply all changes simultaneously** using the original board state.  

**Note**: These rules are derived from the provided trajectory (H06). Unobserved scenarios (e.g., g3 toggling right, g1/g2 effects on neighbors) remain untested.
