---
name: state-prediction-p08-h01
description: |
  Skill for Instance P08
---

### Skill for Instance P08

#### Glyph g1
**Observed Evidence:**
- Clicking **E (g1)** when it was `1` flipped it to `0` (H01 step 2).
- Clicking **E (g1)** when it was `0` flipped it to `1` (H01 step 5).
- Clicking **B (g1)** when it was `0` flipped it to `1` (H01 step 6).

**Rule:**
- **Clicking any g1 button flips the clicked cell only**, regardless of its current value (0 or 1). No neighbors are affected.  
- **Stencil:** Self (no neighbors).  
- **Clicked Update:** Flip (0 → 1, 1 → 0).  

**Application:**  
When a g1 button is clicked, the cell's value is inverted. No other cells are modified.

---

#### Glyph g2
**Observed Evidence:**
- Clicking **G (g2)** when it was `1` flipped it to `0` (H01 step 1).  
- Clicking **C (g2)** when it was `0` flipped it to `1` and its **left neighbor (B)** from `0` to `1` (H01 step 3).  
- Clicking **D (g2)** when it was `1` flipped it to `0` (H01 step 4).  

**Rule:**
- **If the clicked g2 cell is `1`:** Flip the cell only.  
- **If the clicked g2 cell is `0`:** Flip the cell **and its left neighbor**.  
- **Stencil for `0`:** Self + left neighbor.  
- **Stencil for `1`:** Self.  

**Application:**  
When a g2 button is clicked:  
- If the cell is `0`, flip it and its left neighbor.  
- If the cell is `1`, flip it only.  
- At board boundaries (e.g., leftmost column), left neighbor is ignored.

---

#### Glyph g3
**Observed Evidence:**  
- **No clicks on g3 buttons (A, F, H)** in the provided trajectory.  

**Rule:**  
- **No evidence** is available to determine the transition rules for g3 in this trajectory.  
- **Uncertainty:** The rules for g3 cannot be inferred from the given data.  

**Application:**  
- Requires further observations involving g3 buttons to determine their behavior.

---

### Summary
- **g1:** Flips only the clicked cell (regardless of value).  
- **g2:** Flips self only if `1`; flips self and left neighbor if `0`.  
- **g3:** No observed behavior in this trajectory.
