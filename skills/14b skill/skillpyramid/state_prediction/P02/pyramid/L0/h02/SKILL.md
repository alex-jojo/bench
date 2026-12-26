---
name: state-prediction-p02-h02
description: |
  Skill for Instance P02
---

# Skill for Instance P02

## Glyph g1
**Evidence**:  
- Clicked on F (value 0) in step 1: Only the clicked cell (F) flipped from 0 → 1.  
- Clicked on A (value 0) in step 2: Only the clicked cell (A) flipped from 0 → 1.  

**Rule**:  
When a `g1` cell is clicked **and its value is 0**, it flips itself (0 → 1).  
**Unresolved**: No observations for `g1` clicked on 1. The effect for this case is unknown.

---

## Glyph g2
**Evidence**:  
- Clicked on D (value 1) in step 4: Only the clicked cell (D) flipped from 1 → 0.  

**Rule**:  
When a `g2` cell is clicked **and its value is 1**, it flips itself (1 → 0).  
**Unresolved**: No observations for `g2` clicked on 0. The effect for this case is unknown.

---

## Glyph g3
**Evidence**:  
- Clicked on G (value 1) in step 3: The clicked cell (G) flipped from 1 → 0, and its **right neighbor (H)** flipped from 1 → 0.  

**Rule**:  
When a `g3` cell is clicked **and its value is 1**, it flips itself (1 → 0) and its **right neighbor** (if it exists).  
**Unresolved**: No observations for `g3` clicked on 0. The effect for this case is unknown.

---

## Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Check the clicked cell's original value** (0 or 1).  
3. **Apply the corresponding rule** for the glyph and value:  
   - **g1 (value 0)**: Flip the clicked cell.  
   - **g2 (value 1)**: Flip the clicked cell.  
   - **g3 (value 1)**: Flip the clicked cell and its right neighbor (if it exists).  
4. **Clip changes at board boundaries** (e.g., no effect for nonexistent neighbors).  
5. **Apply all changes simultaneously** using the original board state.  

**Limitations**:  
- Rules for `g1`, `g2`, and `g3` when clicked on 1, 0, or 0 respectively are untested.  
- This skill is based on the trajectory H02 and may require further validation.
