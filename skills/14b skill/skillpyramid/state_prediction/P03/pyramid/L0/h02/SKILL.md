---
name: state-prediction-p03-h02
description: |
  State-Transition Rules for Glyphs in Instance P03
---

# State-Transition Rules for Glyphs in Instance P03

## Glyph g1
**Evidence**:  
- Clicking **B** (g1) on 0 → flipped B from 0→1 (Trajectory H02, Step 2).  
- Clicking **I** (g1) on 0 → flipped I from 0→1 (Trajectory H02, Step 3).  
- Clicking **B** (g1) on 1 → flipped B from 1→0 (Trajectory H02, Step 6).  
- Clicking **I** (g1) on 1 → flipped I from 1→0 (Trajectory H02, Step 7).  

**Rule**:  
When a **g1** cell is clicked, it **flips its own value (0↔1)**. No neighbors are affected. This applies regardless of the original value (0 or 1).

---

## Glyph g2
**Evidence**:  
- Clicking **C** (g2) on 1 → flipped C from 1→0 and its **left neighbor B** from 1→0 (Trajectory H02, Step 4).  

**Rule**:  
When a **g2** cell is clicked **on a 1**, it **flips its own value (1→0)** and **flips its left neighbor**.  
- **Uncertainty**: No observations of g2 clicked on 0. The behavior for 0 is untested and could differ.

---

## Glyph g3
**Evidence**:  
- Clicking **G** (g3) on 0 → flipped G from 0→1 (Trajectory H02, Step 1).  
- Clicking **D** (g3) on 1 → flipped D from 1→0 (Trajectory H02, Step 5).  

**Rule**:  
When a **g3** cell is clicked, it **flips its own value (0↔1)**. No neighbors are affected. This applies regardless of the original value (0 or 1).

---

## Application Procedure
1. **Identify the clicked cell's glyph** (g1, g2, or g3) and its **original value (0 or 1)**.  
2. **Apply the rule for the glyph**:  
   - **g1**: Flip the clicked cell.  
   - **g2**: If clicked on 1, flip the clicked cell and its **left neighbor**.  
   - **g3**: Flip the clicked cell.  
3. **Update the board simultaneously** using the original state before any changes.  
4. **Clip updates at board boundaries** (e.g., no neighbor for leftmost column).  

**Note**: The rule for **g2** on 0 is **untested** in this trajectory. If observed elsewhere, it may differ.
