---
name: state-prediction-p03-h15
description: |
  Provisional Skill for Instance P03
---

# Provisional Skill for Instance P03

## Glyph g1 (Buttons B, H, I)
**Observed Rule:**  
Clicking a g1 cell that is **1** toggles the cell itself, its **right neighbor**, and its **down neighbor** (if they exist).  
**Evidence:**  
- In trajectory H15, clicking **B** (g1) when it was **1** changed B (1→0), C (1→0), and E (0→1).  
- No other g1 clicks were recorded in this trajectory.  
**Unresolved Cases:**  
- Clicking a g1 cell that is **0** is untested. The rule may differ for 0s, but this is not confirmed.

---

## Glyph g2 (Buttons A, C, F)
**Observed Rule:**  
Clicking a g2 cell toggles its value (0→1 or 1→0) **without affecting neighbors**.  
**Evidence:**  
- Clicking **A** (g2) when it was **1** changed A to **0** (no other changes).  
- Clicking **F** (g2) when it was **0** changed F to **1** (no other changes).  
- Clicking **C** (g2) when it was **0** changed C to **1** (no other changes).  
**Unresolved Cases:**  
- No evidence of neighbor effects for g2, but the problem allows for potential differences between 0 and 1 clicks. This case is not tested here.

---

## Glyph g3 (Buttons D, E, G)
**Observed Rule:**  
Clicking a g3 cell that is **1** toggles it to **0** without affecting neighbors.  
**Evidence:**  
- Clicking **E** (g3) when it was **1** changed E to **0** (no other changes).  
**Unresolved Cases:**  
- Clicking a g3 cell that is **0** is untested. The rule may differ for 0s, but this is not confirmed.

---

## Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's value** (0 or 1) before the click.  
3. **Apply the rule** for that glyph:  
   - **g1**: If the cell is **1**, toggle itself, its right neighbor, and its down neighbor.  
   - **g2**: Toggle the cell's value only.  
   - **g3**: If the cell is **1**, toggle it to **0**.  
4. **Clip changes at board boundaries** (e.g., no right neighbor for column 3, no down neighbor for row 3).  
5. **Apply all changes simultaneously** using the original board state.  

**Note:** This skill is based on the trajectory H15. Unresolved cases (e.g., g1/g3 on 0s) require further testing.
