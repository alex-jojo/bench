---
name: state-prediction-p03-h10
description: |
  Skill for Instance P03
---

# Skill for Instance P03

## Glyph g1
**Rule**: Clicking a cell with glyph `g1` flips the clicked cell itself, regardless of its original value (0 or 1).  
**Evidence**:  
- **Trajectory H10, Step 1**: Clicking `I` (g1, value 0) flipped it to 1.  
- **Trajectory H10, Step 5**: Clicking `H` (g1, value 0) flipped it to 1.  
- **Trajectory H10, Step 6**: Clicking `B` (g1, value 0) flipped it to 1.  
- **Trajectory H10, Step 8**: Clicking `H` (g1, value 1) flipped it to 0.  
**Unresolved Cases**: No data on neighbor interactions for `g1`.  

---

## Glyph g2
**Rule**: When a cell with glyph `g2` is clicked **and its original value is 1**, it flips:  
1. The clicked cell itself.  
2. The left neighbor (if it exists).  
3. The cell directly above (if it exists).  
**Evidence**:  
- **Trajectory H10, Step 2**: Clicking `C` (g2, value 1) flipped `C` (to 0) and its left neighbor `B` (to 0).  
- **Trajectory H10, Step 7**: Clicking `F` (g2, value 1) flipped `F` (to 0), its left neighbor `E` (to 0), and the cell above it `C` (to 1).  
- **Trajectory H10, Step 4**: Clicking `A` (g2, value 1) flipped `A` (to 0) with no left or above neighbors to affect.  
**Unresolved Cases**: No data on `g2` clicked on 0.  

---

## Glyph g3
**Rule**: When a cell with glyph `g3` is clicked **and its original value is 0**, it flips itself.  
**Evidence**:  
- **Trajectory H10, Step 3**: Clicking `D` (g3, value 0) flipped it to 1.  
**Unresolved Cases**: No data on `g3` clicked on 1.  

---

## Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Check the original value** (0 or 1) of the clicked cell.  
3. **Apply the rule** for that glyph and value:  
   - **g1**: Flip the clicked cell only.  
   - **g2 (if original value is 1)**: Flip the clicked cell, left neighbor (if exists), and cell above (if exists).  
   - **g3 (if original value is 0)**: Flip the clicked cell only.  
4. **Clip changes at board boundaries** (no out-of-bounds updates).  
5. **Do not trigger chained clicks** (apply all changes simultaneously using the original board state).  

**Note**: Rules for `g2` (clicked on 0) and `g3` (clicked on 1) are **unresolved** and require further observations.
