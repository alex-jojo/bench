---
name: state-prediction-p05-h15
description: |
  Provisional Skill for Instance P05
---

# Provisional Skill for Instance P05

## Glyph g1
**Rule**: Clicking a **g1** cell flips the cell itself and the cell **directly below** it (if within board boundaries).  
**Evidence**:  
- **Trajectory H15, Step 1**: Clicked **B** (g1, value 1). Original state: `011100011` → After: `001110011`.  
  - **B** flipped from 1→0.  
  - **E** (directly below B) flipped from 0→1.  
- **Trajectory H15, Step 3**: Clicked **B** (g1, value 0). Original state: `001110001` → After: `011100001`.  
  - **B** flipped from 0→1.  
  - **E** (directly below B) flipped from 1→0.  

**Unresolved**: No data on g1 when clicked on a cell with no cell below (e.g., row 3). However, the observed rule applies to both row 1 and row 3 (H15, Step 2: clicking **H** (g1, value 1) only flipped **H** itself, as no cell below exists).

---

## Glyph g2
**Rule**: **No observed data**.  
**Evidence**: No clicks on **g2** cells (A, C, G) in the trajectory.  
**Unresolved**: Cannot infer any transition rule for g2. Further observations are required.

---

## Glyph g3
**Rule**: Clicking a **g3** cell flips the cell itself.  
**Evidence**:  
- **Trajectory H15, Step 4**: Clicked **I** (g3, value 1). Original state: `011100001` → After: `011100000`.  
  - **I** flipped from 1→0.  

**Unresolved**: Only one observation. No data on g3 when clicked on a 0 or when neighbors are affected. The rule may involve additional conditions (e.g., flipping neighbors), but this is untested.

---

## Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Apply the corresponding rule**:  
   - **g1**: Flip the clicked cell and the cell directly below (if in bounds).  
   - **g3**: Flip the clicked cell (current evidence).  
   - **g2**: No known rule; skip.  
3. **Update the board** using the original state before the click.  
4. **Clip changes** at board boundaries (no out-of-bound flips).  

**Note**: Rules apply independently of goals. Unobserved cases (e.g., g2, g3 with 0 value) remain unresolved.
