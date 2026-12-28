---
name: state-prediction-p04-h09
description: |
  Skill Output
---

### Skill Output

#### **Glyph g1**
- **Rule**: When clicked on a **0**, flip it to **1**. When clicked on a **1**, flip it to **0**. **No neighbors are affected**.
- **Evidence**: 
  - Clicking **I (g1, 0)** → flipped to **1** (no neighbors changed).
  - Clicking **G (g1, 0)** → flipped to **1** (no neighbors changed).
  - Clicking **A (g1, 1)** → flipped to **0** (no neighbors changed).
- **Application**: Clicking a **g1** cell toggles its state (0→1 or 1→0) without affecting neighbors.

#### **Glyph g2**
- **Rule**: When clicked on a **0**, flip it to **1**. When clicked on a **1**, flip it to **0**. **No neighbors are affected**.
- **Evidence**: 
  - Clicking **F (g2, 1)** → flipped to **0** (no neighbors changed).
  - Clicking **B (g2, 0)** → flipped to **1** (no neighbors changed).
- **Application**: Clicking a **g2** cell toggles its state (0→1 or 1→0) without affecting neighbors.

#### **Glyph g3**
- **Rule**: When clicked on a **0**, flip it to **1**. When clicked on a **1**, flip it to **0** and **set all neighbors to 0**.
- **Evidence**: 
  - Clicking **C (g3, 0)** → flipped to **1** (no neighbors changed).
  - Clicking **A (g3, 1)** → flipped to **0**, and neighbors **B (1→0)** and **D (0→0)** were set to **0**.
- **Application**: Clicking a **g3** cell toggles its state and sets all adjacent cells to **0** if the clicked cell was **1**.

---

### **Unresolved Cases**
- **g3** behavior at board boundaries: The rule for **g3** when clicked on **1** sets all neighbors to **0**, but the problem does not specify how this interacts with cells at the edge (e.g., **A** has neighbors **B** and **D**). The observed case (clicking **A**) confirms this, but further testing is needed to verify consistency with other edge cases (e.g., clicking **C**, which has neighbors **B** and **D**).
- **g1 and g2** behavior at boundaries: The rules for **g1** and **g2** are consistent with observed transitions, but the problem does not explicitly confirm whether they behave differently at edges. For example, clicking **A (g1)** or **B (g2)** at the edge should still toggle the cell without affecting neighbors.

---

### **Summary**
- **g1** and **g2** toggle their own state without affecting neighbors.
- **g3** toggles its own state and sets all neighbors to **0** when clicked on **1**.  
- The rules are derived from the observed trajectory, but further testing is required to confirm consistency at all board boundaries.
