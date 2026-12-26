---
name: state-prediction-p01-h03
description: |
  Skill for Instance P01
---

# Skill for Instance P01

## Glyph g1
**Rule**: When a g1 button is clicked and its value is **0**, it flips to **1**. No other cells are affected.  
**Evidence**:  
- Trajectory H03, Step 2: Clicking A (g1, value 0) flipped A to 1, with no changes to neighbors.  
**Unresolved**: Behavior when g1 is clicked and its value is **1** is not observed in this trajectory.

---

## Glyph g2
**Rule**: When a g2 button is clicked and its value is **0**, it flips to **1**. No other cells are affected.  
**Evidence**:  
- Trajectory H03, Step 4: Clicking E (g2, value 0) flipped E to 1, with no changes to neighbors.  
**Unresolved**: Behavior when g2 is clicked and its value is **1** is not observed in this trajectory.

---

## Glyph g3
**Rule**: When a g3 button is clicked and its value is **1**, it flips to **0**. The **left neighbor** (if it exists) is also flipped.  
**Evidence**:  
- Trajectory H03, Step 1: Clicking D (g3, value 1) flipped D to 0 (no left neighbor, so no further changes).  
- Trajectory H03, Step 3: Clicking C (g3, value 1) flipped C to 0 and its left neighbor B (value 1) to 0.  
**Unresolved**: Behavior when g3 is clicked and its value is **0** is not observed in this trajectory.

---

## Application Procedure
1. **Identify the glyph** of the clicked cell from the layout.  
2. **Check the clicked cell's original value** (0 or 1).  
3. **Apply the rule** for that glyph and value:  
   - For **g1 or g2**, if the clicked cell was 0, flip it to 1 and leave all other cells unchanged.  
   - For **g3**, if the clicked cell was 1, flip it to 0 and also flip its **left neighbor** (if it exists).  
4. **Clip changes at board boundaries** (e.g., no left neighbor for leftmost column).  
5. **Apply all changes simultaneously** using the original board state.  

**Note**: Rules for g1, g2, and g3 when clicked cells are 1 (for g1/g2) or 0 (for g3) are not confirmed by this trajectory.
