---
name: state-prediction-p04-h15
description: |
  Skill Output
---

### Skill Output

**Rules for Glyphs g1, g2, and g3:**

- **g1**:  
  - When clicked, the cell **flips** (0 → 1 or 1 → 0).  
  - **No neighbors** are affected.  

- **g2**:  
  - When clicked, the cell **flips** (0 → 1 or 1 → 0).  
  - **No neighbors** are affected.  

- **g3**:  
  - When clicked, the cell **flips** (0 → 1 or 1 → 0).  
  - The **left neighbor** is flipped (0 → 1 or 1 → 0).  
  - **Other neighbors** are unchanged.  

---

**Supporting Evidence:**

1. **g1 and g2**:  
   - Clicking g1 or g2 on any cell (0 or 1) always flips the cell **without affecting neighbors**.  
   - Example: Clicking G (g1) on 1 → 0 (no neighbor changes).  
   - Clicking F (g2) on 1 → 0 (no neighbor changes).  

2. **g3**:  
   - Clicking C (g3) on 1 → 0, and B (left neighbor) flips from 0 → 1.  
   - No other neighbors (e.g., E) are affected.  
   - This suggests the rule applies only to the **left neighbor** of the clicked cell.  

---

**Application Procedure:**

1. **For g1 or g2**:  
   - Click the cell.  
   - Flip its value (0 ↔ 1).  
   - **No neighbors** are modified.  

2. **For g3**:  
   - Click the cell.  
   - Flip its value (0 ↔ 1).  
   - Flip the **left neighbor** (0 ↔ 1).  
   - **Other neighbors** remain unchanged.  

---

**Unresolved Cases:**  
- The rule for g3 is based on a single observed transition (clicking C). No evidence confirms or denies its applicability to other cells or directions (e.g., down, right).  
- The stencil for g3 (left neighbor only) is inferred from the observed effect, but its generalizability to other cells or directions is untested.
