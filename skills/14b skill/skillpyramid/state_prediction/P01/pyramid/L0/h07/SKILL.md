---
name: state-prediction-p01-h07
description: |
  Transition Rules for Glyphs in Instance P01
---

# Transition Rules for Glyphs in Instance P01

## Glyph g1
**Rule:**  
When a cell with glyph `g1` is clicked:
- If the cell's original value is **0**, flip the **clicked cell** only.
- If the cell's original value is **1**, flip the **clicked cell and its right neighbor** (clip at boundaries).

**Evidence:**  
- Clicking `I` (g1, value 0) flipped only `I` from 0 → 1.  
- Clicking `H` (g1, value 0) flipped only `H` from 0 → 1.  
- No observations for `g1` clicked with value 1 (rule for this case is **untested**).

## Glyph g2
**Rule:**  
When a cell with glyph `g2` is clicked:
- If the cell's original value is **1**, flip the **clicked cell and its right neighbor** (clip at boundaries).
- If the cell's original value is **0**, no change occurs (untested).

**Evidence:**  
- Clicking `G` (g2, value 1) flipped `G` (1 → 0) and its right neighbor `H` (1 → 0).  
- No observations for `g2` clicked with value 0 (rule for this case is **untested**).

## Glyph g3
**Rule:**  
When a cell with glyph `g3` is clicked:
- If the cell's original value is **1**, flip the **clicked cell and its left neighbor** (clip at boundaries).
- If the cell's original value is **0**, no change occurs (untested).

**Evidence:**  
- Clicking `C` (g3, value 1) flipped `C` (1 → 0) and its left neighbor `B` (1 → 0).  
- No observations for `g3` clicked with value 0 (rule for this case is **untested**).

## Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Check the original value** of the clicked cell (0 or 1).  
3. **Apply the corresponding rule** for that glyph and value:  
   - For `g1`: Flip the clicked cell if 0; flip it and right neighbor if 1.  
   - For `g2`: Flip the clicked cell and right neighbor if 1.  
   - For `g3`: Flip the clicked cell and left neighbor if 1.  
4. **Clip changes at board boundaries** (e.g., no neighbor beyond edges).  
5. **Apply all changes simultaneously** using the original board state.  

**Uncertainty:**  
Rules for glyphs when clicked with value 0 (g2, g3) and value 1 (g1) are **untested** in this trajectory. Additional observations are needed to confirm these cases.
