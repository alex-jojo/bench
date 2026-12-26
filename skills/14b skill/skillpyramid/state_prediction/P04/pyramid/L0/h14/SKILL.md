---
name: state-prediction-p04-h14
description: |
  Skill for Instance P04
---

# Skill for Instance P04

## Glyph g1
**Rule**: Clicking a g1 cell flips the cell itself only.  
**Evidence**:  
- Clicking **D** (g1, value 1) in step 4 flipped D from 1 to 0.  
- Clicking **I** (g1, value 1) in step 6 flipped I from 1 to 0.  
**Application**: When a g1 cell is clicked, regardless of its original value (0 or 1), it flips itself. However, **no data exists** for g1 cells with value 0, so this rule is uncertain for that case.

---

## Glyph g2
**Rule**:  
- If the clicked g2 cell is **0**, it flips itself and its **right neighbor** (if the neighbor exists).  
- If the clicked g2 cell is **1**, it flips itself only.  
**Evidence**:  
- **Step 1**: Clicking **F** (g2, value 0) flipped F from 0 to 1 (no right neighbor, so only F changed).  
- **Step 2**: Clicking **B** (g2, value 0) flipped B and its right neighbor **C** (from 0 to 1).  
- **Step 3**: Clicking **F** (g2, value 1) flipped F from 1 to 0 (no neighbor change).  
- **Step 8**: Clicking **H** (g2, value 0) flipped H and its right neighbor **I** (from 0 to 1).  
**Application**: For a g2 cell, check its original value before clicking. If 0, flip self and right neighbor (if in bounds); if 1, flip self only.

---

## Glyph g3
**Rule**: Clicking a g3 cell flips the cell itself only.  
**Evidence**:  
- **Step 5**: Clicking **E** (g3, value 1) flipped E from 1 to 0.  
**Application**: When a g3 cell is clicked, it flips itself. **No data exists** for g3 cells with value 0, so this rule is uncertain for that case.

---

## Unresolved Cases
- **g1 and g3**: The rules for these glyphs are inferred from cases where the clicked cell was **1**. No observations exist for when these glyphs are clicked while holding **0**, so their behavior in that scenario remains **untested**.  
- **g2**: The rule for g2 is fully supported by the trajectory, including boundary conditions (e.g., F has no right neighbor).  

**Note**: These rules apply to all boards with the same glyphs, but further testing is required to confirm behavior for unobserved cases (e.g., g1/g3 with value 0).
