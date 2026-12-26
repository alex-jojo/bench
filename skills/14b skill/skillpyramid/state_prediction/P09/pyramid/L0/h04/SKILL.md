---
name: state-prediction-p09-h04
description: |
  Skill for Instance P09
---

### Skill for Instance P09

#### Glyph g1
**Evidence:**  
- Clicked on E (g1) when its original value was 0. The clicked cell (E) flipped from 0→1, and the right neighbor (F) flipped from 1→0.  
- **Rule:** When a g1 cell is clicked and its original value is 0, it flips the clicked cell and its right neighbor.  
- **Uncertainty:** No observations for g1 clicked on 1. The rule for 1 is unresolved.  

#### Glyph g2
**Evidence:**  
- Clicked on C (g2) when its original value was 0. The clicked cell (C) flipped from 0→1, and the left neighbor (B) flipped from 0→1.  
- **Rule:** When a g2 cell is clicked and its original value is 0, it flips the clicked cell and its left neighbor.  
- **Uncertainty:** No observations for g2 clicked on 1. The rule for 1 is unresolved.  

#### Glyph g3
**Evidence:**  
- Clicked on B (g3) when its original value was 1. The clicked cell (B) flipped from 1→0.  
- Clicked on H (g3) when its original value was 0. The clicked cell (H) flipped from 0→1.  
- **Rule:** When a g3 cell is clicked, it always flips the clicked cell, regardless of its original value.  
- **Uncertainty:** No evidence of neighbors being affected. The rule applies only to the clicked cell.  

---

### Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Check the original value** (0 or 1) of the clicked cell.  
3. **Apply the rule** based on the glyph and original value:  
   - **g1 (0):** Flip the clicked cell and its right neighbor.  
   - **g2 (0):** Flip the clicked cell and its left neighbor.  
   - **g3 (any):** Flip the clicked cell only.  
4. **Clip changes at board boundaries** (e.g., no left neighbor for column 1, no right neighbor for column 3).  
5. **Update all cells simultaneously** using the original board state.  

**Note:** Rules for g1 and g2 when clicked on 1 are untested and unresolved.
