---
name: state-prediction-p03-h09
description: |
  Skill for Instance P03: State-Transition Rules for Glyphs
---

# Skill for Instance P03: State-Transition Rules for Glyphs

## Glyph g1 (Observed in Button H)
**Rule**: When clicked and the cell is `1`, flip the clicked cell and its **right neighbor**.  
**Evidence**:  
- Trajectory H09, Step 1: Clicking **H (g1)** (value `1`) flipped **H** (from `1` to `0`) and its **right neighbor I** (from `0` to `1`).  
**Unresolved Cases**:  
- No observations for g1 clicked when the cell is `0`. The rule does not apply to this scenario.

---

## Glyph g2 (Observed in Button C)
**Rule**: When clicked and the cell is `0`, flip the clicked cell.  
**Evidence**:  
- Trajectory H09, Step 3: Clicking **C (g2)** (value `0`) flipped **C** (from `0` to `1`).  
**Unresolved Cases**:  
- No observations for g2 clicked when the cell is `1`. The rule does not apply to this scenario.

---

## Glyph g3 (Observed in Buttons D, E, G)
**Rule**: When clicked, **always flip the clicked cell**, regardless of its original value.  
**Evidence**:  
- Trajectory H09, Steps 2, 4, and 5:  
  - Step 2: Clicking **D (g3)** (value `1`) flipped **D** (from `1` to `0`).  
  - Step 4: Clicking **G (g3)** (value `1`) flipped **G** (from `1` to `0`).  
  - Step 5: Clicking **D (g3)** (value `0`) flipped **D** (from `0` to `1`).  
**Unresolved Cases**:  
- No evidence of neighbor effects for g3. The rule explicitly excludes neighbor changes.

---

## Application Procedure
1. **Identify the glyph** of the clicked button.  
2. **Check the original value** of the clicked cell (before the click).  
3. **Apply the rule**:  
   - **g1**: If the cell was `1`, flip it and its right neighbor.  
   - **g2**: If the cell was `0`, flip it.  
   - **g3**: Always flip the cell.  
4. **Apply changes simultaneously** using the original board state.  
5. **Clip at board boundaries** (e.g., no neighbor exists beyond the grid).  

**Note**: Rules for g1 and g2 are based on single observations. Further testing is needed to confirm behavior for untested conditions (e.g., g1 clicked on `0`, g2 clicked on `1`).
