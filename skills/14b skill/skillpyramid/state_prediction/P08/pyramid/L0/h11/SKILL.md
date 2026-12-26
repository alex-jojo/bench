---
name: state-prediction-p08-h11
description: |
  State-Transition Rules for Glyphs g1, g2, g3 in Instance P08
---

# State-Transition Rules for Glyphs g1, g2, g3 in Instance P08

## Glyph g1
**Observed behavior**:  
- When a **g1** cell is **0** (e.g., cell I in step 1 of trajectory H11), clicking it toggles the cell to **1**.  
- **No observations** for **g1** clicked on **1**.  

**Rule**:  
Clicking a **g1** cell toggles the cell itself **only** if it was **0** before the click. The effect on **1** is **untested** in this trajectory.

---

## Glyph g2
**Observed behavior**:  
- When a **g2** cell is **0** (e.g., cell D in step 4 of trajectory H11), clicking it toggles the cell to **1**.  
- **No observations** for **g2** clicked on **1**.  

**Rule**:  
Clicking a **g2** cell toggles the cell itself **only** if it was **0** before the click. The effect on **1** is **untested** in this trajectory.

---

## Glyph g3
**Observed behavior**:  
- When a **g3** cell is **0** (e.g., cells F and H in steps 3 and 5 of trajectory H11), clicking it toggles the cell to **1**.  
- When a **g3** cell is **1** (e.g., cell A in step 2 of trajectory H11), clicking it toggles the cell to **0**.  
- In all observed cases, **no neighbors** are affected.  

**Rule**:  
Clicking a **g3** cell toggles the cell itself **regardless of its original value** (0 or 1). **No neighbors** are affected.

---

## Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Check the original value** of the clicked cell (0 or 1).  
3. **Apply the rule** for the glyph:  
   - **g1** and **g2**: Toggle the clicked cell **only if it was 0**.  
   - **g3**: Toggle the clicked cell **always**.  
4. **Ignore neighbors** for all glyphs in this instance (based on observed data).  

**Unresolved Cases**:  
- **g1** and **g2** rules for clicking on **1** are **untested** in this trajectory.  
- **No evidence** of neighbor effects for any glyph.  

**Supporting Evidence**:  
- Trajectory H11, steps 1–5.  
- Observed transitions for g1 (I), g2 (D), and g3 (A, F, H).
